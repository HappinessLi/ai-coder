---
date: 2026-06-06T00:00:00+08:00
repository: AICoder
branch: master
topic: "AICoder workflow implementation harness"
tags: [ai-doc, harness, aicoder, workflow]
status: draft
last_updated: 2026-06-06
---

# AICoder Workflow Implementation Harness

## Purpose

This harness defines how to prove the first executable AICoder workflow slice is
complete. It is tied to
`ai/.doc/specs/2026-05-30-aicoder-workflow-protocol.md`.

The proof target is not application behavior. The proof target is that the
repository contains a usable, versioned workflow protocol with skills,
documents, routing rules, and verification evidence that an implementation agent
can follow without guessing.

## Acceptance Criteria Coverage

### AC1: Entry routing exists

Source criterion:
`ai/.doc/specs/2026-05-30-aicoder-workflow-protocol.md:342`

Proof:

- `using-aicoder` exists under the canonical skill directory.
- The skill classifies common request types.
- Behavior-changing requests route through research, spec, harness, plan,
  implementation, evidence, and learning.

Automated checks:

```sh
test -f .codex/skills/using-aicoder/SKILL.md
rg -n "research -> spec -> harness -> plan" .codex/skills/using-aicoder/SKILL.md
rg -n "Build or change behavior|Plan from existing spec|Claim completion" .codex/skills/using-aicoder/SKILL.md
```

Manual checks:

- Ask for a read-only codebase question and confirm `using-aicoder` routes to a
  locator or research path without creating unnecessary artifacts.
- Ask for behavior-changing work and confirm it refuses to skip required
  artifacts.

### AC2: Brainstorming skill exists

Source criterion:
`ai/.doc/specs/2026-05-30-aicoder-workflow-protocol.md:343`

Proof:

- `start-brainstorming` exists.
- It asks one question at a time.
- It records enough shared understanding for `create-spec`.
- It routes code-answerable questions to research instead of asking the user.

Automated checks:

```sh
test -f .codex/skills/start-brainstorming/SKILL.md
rg -n "one question at a time|shared understanding|create-spec|research" .codex/skills/start-brainstorming/SKILL.md
```

Manual checks:

- Start with a vague change request and confirm the skill clarifies goal, scope,
  non-scope, constraints, and success criteria before spec creation.

### AC3: Spec skill exists

Source criterion:
`ai/.doc/specs/2026-05-30-aicoder-workflow-protocol.md:345`

Proof:

- `create-spec` exists.
- It writes specs under `ai/.doc/specs/`.
- It includes purpose, scope, non-scope, behavior, acceptance criteria,
  constraints, and risks.
- It requires research when existing code is involved.

Automated checks:

```sh
test -f .codex/skills/create-spec/SKILL.md
rg -n "ai/.doc/specs|acceptance criteria|out of scope|research" .codex/skills/create-spec/SKILL.md
```

Manual checks:

- Create a spec from a small workflow change and confirm there are no unresolved
  questions, placeholder sections, or implementation-phase details.

### AC4: Harness skill exists

Source criterion:
`ai/.doc/specs/2026-05-30-aicoder-workflow-protocol.md:347`

Proof:

- `create-harness` exists.
- It writes harnesses under `ai/.doc/harnesses/`.
- It maps each spec acceptance criterion to automated and manual checks.
- It records where evidence should be written.

Automated checks:

```sh
test -f .codex/skills/create-harness/SKILL.md
rg -n "ai/.doc/harnesses|automated|manual|evidence|acceptance" .codex/skills/create-harness/SKILL.md
```

Manual checks:

- Generate a harness for a spec and confirm every acceptance criterion has a
  proof method.

### AC5: Plan skill enforces harness

Source criterion:
`ai/.doc/specs/2026-05-30-aicoder-workflow-protocol.md:349`

Proof:

- `create-plan` checks for a linked harness before writing a plan.
- If the harness is missing or stale, it stops and creates or updates a harness
  first.
- Plans reference both the source spec and harness.

Automated checks:

```sh
test -f .codex/skills/create-plan/SKILL.md
rg -n "No plan without a harness|linked harness|create-harness|ai/.doc/harnesses" .codex/skills/create-plan/SKILL.md
```

Manual checks:

- Invoke plan creation from a spec with no harness and confirm the workflow
  creates or updates the harness before writing the plan.

### AC6: Verification skill records evidence

Source criterion:
`ai/.doc/specs/2026-05-30-aicoder-workflow-protocol.md:350`

Proof:

- `verify-harness` exists.
- It runs or records all harness checks.
- It writes evidence before any completion claim.
- It reports residual risk and unverified items.

Automated checks:

```sh
test -f .codex/skills/verify-harness/SKILL.md
rg -n "evidence|exit status|manual verification|residual risk|completion claim" .codex/skills/verify-harness/SKILL.md
```

Manual checks:

- Run verification against this harness after implementation and confirm the
  final response cites evidence rather than merely stating success.

### AC7: Project onboarding exists

Source criterion:
`ai/.doc/specs/2026-05-30-aicoder-workflow-protocol.md:351`

Proof:

- Project onboarding guidance exists either as a dedicated skill or a documented
  workflow section.
- It explains what AICoder owns and what the target project owns.
- It explains how to install or copy workflow skills into a project.

Automated checks:

```sh
test -f .codex/skills/project-onboarding/SKILL.md
rg -n "AICoder owns|Projects provide|install|copy|\\.codex/skills" .codex/skills/project-onboarding/SKILL.md docs README.md
```

Manual checks:

- Use the onboarding instructions on a small sample repository and confirm the
  resulting `AGENTS.md`, `.codex/skills/`, and `ai/.doc/` rules are coherent.

## Repository Consistency Checks

The implementation must leave the repository in a consistent, reviewable state.

Automated checks:

```sh
git status --short
find .codex/skills -maxdepth 2 -type f -name 'SKILL.md' | sort
find ai/.doc -maxdepth 2 -type f | sort
rg -n "thoughts/|docs/ai/|\\.scratch/" AGENTS.md docs README.md .codex/skills
```

Expected results:

- `git status --short` shows only intentional additions, modifications, and
  deletions.
- Required AICoder workflow skills exist under `.codex/skills/`.
- AI-generated documents live under `ai/.doc/`.
- No workflow instruction tells agents to create `thoughts/`, `docs/ai/`, or
  `.scratch/`.

## Evidence Recording

Verification evidence should be recorded in one of these places:

- `ai/.doc/harnesses/2026-06-06-aicoder-workflow.md`, if evidence is brief.
- `ai/.doc/handoffs/`, if verification happens during a handoff.
- `ai/.doc/prs/`, if verification is attached to a pull request.

Evidence must include:

- Commands run.
- Exit status.
- Important output summary.
- Manual verification notes.
- Any checks that were skipped and why.
