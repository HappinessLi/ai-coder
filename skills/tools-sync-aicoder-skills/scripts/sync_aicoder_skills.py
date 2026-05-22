#!/usr/bin/env python3
"""Safely sync AICoder skills into a global or project-local skills directory."""

from __future__ import annotations

import argparse
import filecmp
import hashlib
import os
import shutil
import sys
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path


IGNORED_NAMES = {".DS_Store"}


@dataclass
class SkillPlan:
    add: list[str]
    update: list[str]
    unchanged: list[str]
    skipped: list[str]
    target_only: list[str]
    delete: list[str]


def expand(path: str) -> Path:
    return Path(path).expanduser().resolve()


def find_repo_root(start: Path) -> Path | None:
    current = start.resolve()
    for candidate in [current, *current.parents]:
        if (candidate / "skills").is_dir() and (candidate / "README.md").exists():
            return candidate
    return None


def default_aicoder_source() -> Path:
    env_source = os.environ.get("AICODER_HOME")
    if env_source:
        return normalize_source(expand(env_source))

    repo = find_repo_root(Path.cwd())
    if repo and repo.name == "AICoder":
        return normalize_source(repo)

    known = Path.home() / "App" / "Work" / "AICoder"
    if known.exists():
        return normalize_source(known)

    raise SystemExit(
        "Could not discover AICoder. Pass --source /path/to/AICoder or set AICODER_HOME."
    )


def normalize_source(source: Path) -> Path:
    if source.name == "skills" and source.is_dir():
        skills_dir = source
    else:
        skills_dir = source / "skills"

    if not skills_dir.is_dir():
        raise SystemExit(f"Source does not contain a skills directory: {source}")

    if not any(is_valid_skill_dir(p) for p in skills_dir.iterdir() if p.is_dir()):
        raise SystemExit(f"No valid skills found under source: {skills_dir}")

    return skills_dir.resolve()


def resolve_target(target: str, project: str | None) -> Path:
    if target == "global":
        return (Path.home() / ".codex" / "skills").resolve()

    if target == "project":
        project_root = expand(project) if project else Path.cwd().resolve()
        return (project_root / ".codex" / "skills").resolve()

    return expand(target)


def is_valid_skill_dir(path: Path) -> bool:
    return path.is_dir() and (path / "SKILL.md").is_file()


def skill_names(root: Path, include_system: bool) -> list[str]:
    names: list[str] = []
    for child in sorted(root.iterdir()):
        if child.name in IGNORED_NAMES:
            continue
        if child.name.startswith(".") and child.name != ".system":
            continue
        if child.name == ".system" and not include_system:
            continue
        if is_valid_skill_dir(child):
            names.append(child.name)
    return names


def digest_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def digest_dir(path: Path) -> dict[str, str]:
    result: dict[str, str] = {}
    for item in sorted(path.rglob("*")):
        if item.is_dir():
            continue
        if item.name in IGNORED_NAMES:
            continue
        rel = str(item.relative_to(path))
        result[rel] = digest_file(item)
    return result


def dirs_equal(left: Path, right: Path) -> bool:
    if not left.exists() or not right.exists():
        return False
    return digest_dir(left) == digest_dir(right)


def validate_target(target: Path) -> None:
    suspicious = {Path("/").resolve(), Path.home().resolve()}
    if target in suspicious:
        raise SystemExit(f"Refusing suspicious target: {target}")
    if target.name not in {"skills"}:
        raise SystemExit(
            f"Target must be a skills directory, usually ~/.codex/skills or <project>/.codex/skills: {target}"
        )
    if target.parent == target:
        raise SystemExit(f"Refusing suspicious target: {target}")


def build_plan(
    source: Path,
    target: Path,
    include_system: bool,
    only: set[str] | None,
    exclude: set[str],
    delete_extra: bool,
) -> SkillPlan:
    source_names = skill_names(source, include_system)
    if only:
        source_names = [name for name in source_names if name in only]
    source_names = [name for name in source_names if name not in exclude]

    add: list[str] = []
    update: list[str] = []
    unchanged: list[str] = []
    skipped: list[str] = []

    for name in source_names:
        src = source / name
        dst = target / name
        if not is_valid_skill_dir(src):
            skipped.append(f"{name} (missing SKILL.md)")
        elif not dst.exists():
            add.append(name)
        elif not dst.is_dir():
            skipped.append(f"{name} (target exists but is not a directory)")
        elif dirs_equal(src, dst):
            unchanged.append(name)
        else:
            update.append(name)

    target_names: list[str] = []
    if target.exists():
        target_names = skill_names(target, include_system=True)

    source_set = set(source_names)
    target_only = [name for name in target_names if name not in source_set]
    delete = target_only if delete_extra else []

    return SkillPlan(add, update, unchanged, skipped, target_only, delete)


def backup_skill(target: Path, backup_root: Path, name: str) -> None:
    src = target / name
    if not src.exists():
        return
    dst = backup_root / name
    shutil.copytree(src, dst, symlinks=False)


def copy_skill(source: Path, target: Path, name: str) -> None:
    src = source / name
    dst = target / name
    if dst.exists():
        shutil.rmtree(dst)
    shutil.copytree(src, dst, symlinks=False, ignore=shutil.ignore_patterns(*IGNORED_NAMES))


def remove_skill(target: Path, name: str) -> None:
    dst = target / name
    if dst.exists() and dst.is_dir():
        shutil.rmtree(dst)


def print_list(title: str, values: list[str]) -> None:
    print(f"\n{title}:")
    if values:
        for value in values:
            print(f"- {value}")
    else:
        print("- None")


def print_summary(source: Path, target: Path, plan: SkillPlan, apply: bool, backup_root: Path | None) -> None:
    print("Skill Sync " + ("Complete" if apply else "Preview"))
    print()
    print(f"Source: {source}")
    print(f"Target: {target}")
    print(f"Mode: {'apply' if apply else 'dry-run'}")
    if backup_root:
        print(f"Backup: {backup_root}")

    print_list("Will add" if not apply else "Added", plan.add)
    print_list("Will update" if not apply else "Updated", plan.update)
    print_list("Unchanged", plan.unchanged)
    print_list("Skipped", plan.skipped)
    print_list("Target-only, left untouched", plan.target_only if not plan.delete else [])
    print_list("Will delete" if not apply else "Deleted", plan.delete)

    print()
    print(
        f"Totals: add={len(plan.add)} update={len(plan.update)} unchanged={len(plan.unchanged)} "
        f"skipped={len(plan.skipped)} target_only={len(plan.target_only)} delete={len(plan.delete)}"
    )

    if not apply:
        print("\nDry run only. Re-run with --apply to sync.")
    else:
        print("\nRestart Codex to pick up changed skills.")


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", help="AICoder repo root or skills directory. Defaults to AICODER_HOME, current AICoder repo, or ~/App/Work/AICoder.")
    parser.add_argument("--target", default="global", help="'global', 'project', or explicit skills directory path. Default: global.")
    parser.add_argument("--project", help="Project root used with --target project. Defaults to current directory.")
    parser.add_argument("--apply", action="store_true", help="Actually write changes. Omit for dry-run.")
    parser.add_argument("--delete-extra", action="store_true", help="Delete target skills not present in source. Off by default.")
    parser.add_argument("--include-system", action="store_true", help="Include .system skills. Off by default.")
    parser.add_argument("--only", nargs="*", help="Only sync these skill names.")
    parser.add_argument("--exclude", nargs="*", default=[], help="Exclude these skill names.")
    parser.add_argument("--no-backup", action="store_true", help="Do not back up updated/deleted skills.")
    return parser.parse_args(argv)


def main(argv: list[str]) -> int:
    args = parse_args(argv)
    source = normalize_source(expand(args.source)) if args.source else default_aicoder_source()
    target = resolve_target(args.target, args.project)

    validate_target(target)

    only = set(args.only) if args.only else None
    exclude = set(args.exclude or [])
    plan = build_plan(
        source=source,
        target=target,
        include_system=args.include_system,
        only=only,
        exclude=exclude,
        delete_extra=args.delete_extra,
    )

    backup_root: Path | None = None
    if args.apply:
        target.mkdir(parents=True, exist_ok=True)
        if not args.no_backup and (plan.update or plan.delete):
            stamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
            backup_root = target / ".backup" / stamp
            backup_root.mkdir(parents=True, exist_ok=True)
            for name in [*plan.update, *plan.delete]:
                backup_skill(target, backup_root, name)

        for name in plan.add:
            copy_skill(source, target, name)
        for name in plan.update:
            copy_skill(source, target, name)
        for name in plan.delete:
            remove_skill(target, name)

    print_summary(source, target, plan, args.apply, backup_root)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))

