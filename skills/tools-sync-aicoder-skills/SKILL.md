---
name: tools-sync-aicoder-skills
description: Sync skills from an AICoder repository into a global or project-local Codex skills directory. Use when the user wants to publish, install, update, dry-run, or copy AICoder skills to ~/.codex/skills, the current project's .codex/skills, or a specified target directory. Supports dry-run previews, backups, subset sync, and project-local skill publishing.
---

# Tools: Sync AICoder Skills

Synchronize skills from AICoder into a target skills directory.

Use the bundled script for the actual sync:

```bash
python skills/tools-sync-aicoder-skills/scripts/sync_aicoder_skills.py --help
```

## Core Rule

AICoder is the skill source. The target directory is where skills are installed.
Generated project documents still belong to the current project under `ai/.doc/`;
never write project artifacts into AICoder just because skills came from there.

## Common Modes

Preview sync from the current AICoder repo to global Codex skills:

```bash
python skills/tools-sync-aicoder-skills/scripts/sync_aicoder_skills.py --target global
```

Apply sync to global Codex skills:

```bash
python skills/tools-sync-aicoder-skills/scripts/sync_aicoder_skills.py --target global --apply
```

Preview sync to the current project:

```bash
python /path/to/AICoder/skills/tools-sync-aicoder-skills/scripts/sync_aicoder_skills.py \
  --source /path/to/AICoder \
  --target project \
  --project /path/to/Project
```

Apply sync to a specific project-local skills directory:

```bash
python /path/to/AICoder/skills/tools-sync-aicoder-skills/scripts/sync_aicoder_skills.py \
  --source /path/to/AICoder \
  --target /path/to/Project/.codex/skills \
  --apply
```

Sync only selected skills:

```bash
python skills/tools-sync-aicoder-skills/scripts/sync_aicoder_skills.py \
  --target global \
  --only clean-code implement-plan tools-sync-aicoder-skills \
  --apply
```

## Defaults

- Dry-run by default. No files are written unless `--apply` is passed.
- Target-only skills are left untouched unless `--delete-extra` is passed.
- `.system` is skipped unless `--include-system` is passed.
- Existing changed skills are backed up before overwrite unless `--no-backup` is passed.
- Source may be the AICoder repo root or its `skills/` directory.
- `--target global` means `~/.codex/skills`.
- `--target project` means `<project>/.codex/skills`.

## Safety Rules

- Do not delete target-only skills by default.
- Do not overwrite without a backup unless explicitly requested.
- Refuse suspicious targets such as `/`, the home directory, or a repo root.
- Refuse sources that do not contain valid skill directories.
- Show a clear summary of add/update/unchanged/skipped/target-only/deleted items.
- Remind the user to restart Codex after applying changes.

## Recommended Workflow

1. Run a dry-run preview.
2. Review add/update/target-only/skipped lists.
3. Apply with `--apply` if the preview looks right.
4. Restart Codex to pick up changed skills.

