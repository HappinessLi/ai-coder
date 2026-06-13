---
date: 2026-06-06T00:00:00+08:00
repository: AICoder
branch: master
topic: "AICoder workflow implementation"
tags: [ai-doc, plan, aicoder, workflow]
status: draft
last_updated: 2026-06-06
---

# AICoder Workflow Implementation Plan

## Overview

Implement the first executable AICoder workflow slice described by
`ai/.doc/specs/2026-05-30-aicoder-workflow-protocol.md`.

The goal is to move from a documented protocol to a usable local workflow:
requests are routed through the right skills, behavior-changing work produces
specs, harnesses, plans, implementation evidence, and reusable learnings, and
the repository clearly defines which parts are global protocol versus
project-owned implementation.

## Current State Analysis

The protocol is designed but only partially executable.

Key discoveries:

- `AGENTS.md` defines this repository as the source of truth for reusable AI
  coding skills and workflow conventions, and requires research before changes
  plus AI documents under `ai/.doc/` (`AGENTS.md:5`, `AGENTS.md:33`,
  `AGENTS.md:34`).
- `README.md` still describes `skills/` as the copied skill directory
  (`README.md:12`), but the working tree currently has local skills under
  `.codex/skills/`. This must be resolved before publishing the workflow.
- `docs/skill-workflow.md` defines the older default flow as locator/research,
  quality skill selection, create-plan, implement-plan, verification, and
  handoff or commit (`docs/skill-workflow.md:16`).
- The protocol spec defines the newer full loop as `using-aicoder`,
  `start-brainstorming`, research, `create-spec`, `create-harness`,
  `create-plan`, implementation, `verify-harness`, `capture-learnings`, and
  handoff or close
  (`ai/.doc/specs/2026-05-30-aicoder-workflow-protocol.md:52`).
- The protocol has explicit iron rules, including no plan without a harness and
  no completion claim without harness evidence
  (`ai/.doc/specs/2026-05-30-aicoder-workflow-protocol.md:116`).
- `using-aicoder` exists and already contains a reduced routing table and a
  missing-skill fallback (`.codex/skills/using-aicoder/SKILL.md:28`,
  `.codex/skills/using-aicoder/SKILL.md:54`).
- Required first-slice skills are missing from `.codex/skills/`:
  `start-brainstorming`, `create-spec`, `create-harness`, `verify-harness`,
  `capture-learnings`, and `project-onboarding`.
- `create-plan` exists, but its current workflow does not yet enforce the
  protocol requirement that plans reference a linked harness before proceeding.

## Desired End State

After this plan is complete:

- `.codex/skills/` is the canonical local skill directory for this repository.
- The first-slice workflow skills exist and are versioned:
  `using-aicoder`, `start-brainstorming`, `create-spec`, `create-harness`,
  `create-plan`, `verify-harness`, `capture-learnings`, and
  `project-onboarding`.
- `create-plan` refuses to produce implementation plans without a linked
  harness, and creates or updates a harness first when needed.
- Documentation consistently describes the executable workflow and the
  `ai/.doc/` artifact chain.
- Verification evidence is recorded before claiming the workflow is complete.

## What We're NOT Doing

- We are not rewriting project-owned quality skills such as `clean-code`,
  `refactoring-patterns`, `domain-driven-design`, or `clean-architecture`.
- We are not building a separate CLI, daemon, or web UI.
- We are not changing the global `~/.codex/skills` installation from this plan
  unless a later implementation step explicitly requests sync.
- We are not designing project-specific implementation conventions for Unity,
  Lua, frontend apps, or backend services beyond onboarding guidance.
- We are not deleting user work outside the workflow skill migration scope.

## Implementation Approach

Use the existing protocol as the source of truth and implement the smallest
closed loop. Keep skills as plain Markdown instructions under `.codex/skills/`.
Prefer explicit artifact contracts over automation that hides steps. This keeps
the workflow inspectable, easy to revise, and usable by Codex sessions without
new runtime dependencies.

The implementation should first stabilize the repository layout, then add the
missing skills, then enforce the harness gate in `create-plan`, then update
docs and run the harness checks.

## Phase 1: Stabilize Skill Layout

### Overview

Resolve the mismatch between the documented `skills/` directory and the current
`.codex/skills/` working tree. The protocol already references project-local
`.codex/skills/`, so make that the canonical editable skill source for this
repository.

### Changes Required

#### 1. Repository documentation

**Files**:

- `README.md`
- `AGENTS.md`
- `docs/skill-workflow.md`

**Changes**:

- Replace stale references that imply `skills/` is the current canonical
  directory.
- Document `.codex/skills/` as the project-local executable skill directory.
- Keep `ai/.doc/` as the only AI document output root.

#### 2. Skill inventory

**Files**:

- `.codex/skills/**/SKILL.md`
- removed or migrated `skills/**` paths, depending on current git state

**Changes**:

- Confirm every intended skill has exactly one canonical location.
- Restore or migrate any workflow skill that exists only in deleted `skills/`
  paths and still belongs in the first slice.
- Preserve the skill sync tool if it is still needed for publishing AICoder
  skills.

### Success Criteria

#### Automated Verification

- [ ] Skill directory exists: `test -d .codex/skills`
- [ ] Workflow skills are discoverable: `find .codex/skills -maxdepth 2 -type f -name 'SKILL.md' | sort`
- [ ] Docs do not present stale `skills/` as canonical: `rg -n "skills/" README.md AGENTS.md docs`
- [ ] Git status contains only intentional layout changes: `git status --short`

#### Manual Verification

- [ ] The layout decision is clear to a future session without reading git
  history.
- [ ] No user-created unrelated files are reverted or removed.

## Phase 2: Add Missing Workflow Skills

### Overview

Create the missing cross-project AICoder workflow skills required by the
protocol. Each skill should be focused, with clear inputs, outputs, routing
rules, and artifact paths.

### Changes Required

#### 1. `start-brainstorming`

**File**: `.codex/skills/start-brainstorming/SKILL.md`

**Changes**:

- Ask one question at a time.
- Clarify goal, scope, non-scope, users, constraints, and success criteria.
- Route code-answerable questions to research instead of asking the user.
- Produce a shared-understanding summary suitable for `create-spec`.

#### 2. `create-spec`

**File**: `.codex/skills/create-spec/SKILL.md`

**Changes**:

- Require research when existing code is involved.
- Write specs to `ai/.doc/specs/YYYY-MM-DD-topic.md`.
- Include purpose, scope, non-scope, desired behavior, acceptance criteria,
  constraints, and risks.
- Prohibit detailed implementation steps unless they are explicit constraints.

#### 3. `create-harness`

**File**: `.codex/skills/create-harness/SKILL.md`

**Changes**:

- Write harnesses to `ai/.doc/harnesses/YYYY-MM-DD-topic.md`.
- Map each spec acceptance criterion to automated and manual proof.
- Define fixtures, commands, evidence location, failure signals, and residual
  risk reporting.

#### 4. `verify-harness`

**File**: `.codex/skills/verify-harness/SKILL.md`

**Changes**:

- Read a harness completely.
- Run or record every automated check.
- Ask for or record manual checks when needed.
- Write evidence before any completion claim.
- Report skipped checks and residual risk.

#### 5. `capture-learnings`

**File**: `.codex/skills/capture-learnings/SKILL.md`

**Changes**:

- Capture recurring workflow lessons under `ai/.doc/decisions/`,
  `ai/.doc/research/`, or `ai/.doc/handoffs/`.
- Distinguish reusable protocol lessons from project-specific conventions.
- Avoid creating learning artifacts for one-off noise.

#### 6. `project-onboarding`

**File**: `.codex/skills/project-onboarding/SKILL.md`

**Changes**:

- Explain how a project adopts AICoder.
- Define what AICoder owns versus what the project owns.
- Provide the expected project additions: `AGENTS.md` rules, `.codex/skills/`,
  `ai/.doc/`, verification commands, and project-owned quality skills.

### Success Criteria

#### Automated Verification

- [ ] Brainstorming skill exists: `test -f .codex/skills/start-brainstorming/SKILL.md`
- [ ] Spec skill exists: `test -f .codex/skills/create-spec/SKILL.md`
- [ ] Harness skill exists: `test -f .codex/skills/create-harness/SKILL.md`
- [ ] Verify skill exists: `test -f .codex/skills/verify-harness/SKILL.md`
- [ ] Learning skill exists: `test -f .codex/skills/capture-learnings/SKILL.md`
- [ ] Onboarding skill exists: `test -f .codex/skills/project-onboarding/SKILL.md`
- [ ] Skills contain required artifact paths: `rg -n "ai/.doc/specs|ai/.doc/harnesses|ai/.doc/plans|ai/.doc/decisions" .codex/skills`

#### Manual Verification

- [ ] Each skill has one clear responsibility.
- [ ] Each skill has explicit stop conditions.
- [ ] Each skill can be followed without hidden knowledge from this session.

## Phase 3: Enforce Harness Gate in `create-plan`

### Overview

Update `create-plan` so it implements the protocol's "no plan without a
harness" rule.

### Changes Required

#### 1. Plan preflight

**File**: `.codex/skills/create-plan/SKILL.md`

**Changes**:

- Add a preflight step that identifies the source spec or task artifact.
- Search for a matching linked harness in `ai/.doc/harnesses/`.
- If no harness exists, create or update it through `create-harness` before
  writing the plan.
- If a harness exists but does not cover current acceptance criteria, update it
  first.

#### 2. Plan template references

**File**: `.codex/skills/create-plan/SKILL.md`

**Changes**:

- Require `References` to include both source spec and harness.
- Require each phase to map success criteria to harness checks.
- Remove or adapt generic template commands that do not fit the repository.

### Success Criteria

#### Automated Verification

- [ ] Harness gate is documented: `rg -n "No plan without a harness|linked harness|create-harness" .codex/skills/create-plan/SKILL.md`
- [ ] Plan template references harness: `rg -n "Related harness|ai/.doc/harnesses|harness checks" .codex/skills/create-plan/SKILL.md`
- [ ] This plan references its harness:
  `rg -n "2026-06-06-aicoder-workflow" ai/.doc/plans/2026-06-06-aicoder-workflow.md`

#### Manual Verification

- [ ] Creating a plan from a spec with no harness causes the harness step to run
  before the plan is written.
- [ ] The final plan has no unresolved questions.

## Phase 4: Update Workflow Documentation

### Overview

Align the public repository docs with the implemented protocol.

### Changes Required

#### 1. README workflow

**File**: `README.md`

**Changes**:

- Update the repository layout.
- Replace the older generic workflow with the AICoder artifact chain.
- State that behavior-changing work uses spec, harness, plan, evidence, and
  learning.

#### 2. Skill workflow guide

**File**: `docs/skill-workflow.md`

**Changes**:

- Merge the older flow with the new protocol loop.
- Describe the clarification, artifact, implementation, verification, and
  learning phases.
- Keep quality skills as guardrails, not required protocol-owned
  implementation skills.

#### 3. AI document standard

**File**: `docs/ai-doc-output-standard.md`

**Changes**:

- Confirm that specs, harnesses, plans, decisions, handoffs, and PR notes match
  the workflow skills.
- Add any missing guidance needed by the new skills.

### Success Criteria

#### Automated Verification

- [ ] README references `.codex/skills/`: `rg -n "\\.codex/skills" README.md`
- [ ] Docs reference the full artifact chain: `rg -n "spec.*harness.*plan|harness.*evidence" README.md docs/skill-workflow.md`
- [ ] AI document paths remain under `ai/.doc/`: `rg -n "ai/.doc" README.md AGENTS.md docs .codex/skills`

#### Manual Verification

- [ ] A new session can read README and AGENTS and understand how to start.
- [ ] The docs do not contradict the protocol spec.

## Phase 5: Run Harness Verification

### Overview

Use `ai/.doc/harnesses/2026-06-06-aicoder-workflow.md` to prove the workflow
implementation before claiming completion.

### Changes Required

#### 1. Automated checks

**File**: `ai/.doc/harnesses/2026-06-06-aicoder-workflow.md`

**Changes**:

- Run each listed command after implementation.
- Record command, exit status, and important output summary.

#### 2. Manual smoke tests

**Files**:

- `.codex/skills/using-aicoder/SKILL.md`
- `.codex/skills/start-brainstorming/SKILL.md`
- `.codex/skills/create-spec/SKILL.md`
- `.codex/skills/create-harness/SKILL.md`
- `.codex/skills/create-plan/SKILL.md`
- `.codex/skills/verify-harness/SKILL.md`

**Changes**:

- Simulate the expected routes in a short manual review:
  - read-only question
  - vague behavior-changing request
  - plan from existing spec with no harness
  - completion claim requiring evidence

### Success Criteria

#### Automated Verification

- [ ] All commands in the harness pass or have documented exceptions.
- [ ] No required first-slice skill is missing.
- [ ] `git status --short` is reviewed and all changes are intentional.

#### Manual Verification

- [ ] The workflow can be followed end to end by reading the skills and docs.
- [ ] Completion evidence is recorded before the final implementation response.

## Testing Strategy

### Static Tests

- Use `test -f` and `test -d` for required skill and document paths.
- Use `rg` to confirm required protocol phrases and artifact paths exist.
- Use `find` to list skill inventory and AI document inventory.
- Use `git status --short` to confirm the migration is intentional.

### Manual Tests

1. Read `using-aicoder` and classify a read-only request.
2. Read `using-aicoder` and classify a behavior-changing request.
3. Follow `start-brainstorming` until it produces shared understanding.
4. Follow `create-spec` to confirm it can produce acceptance criteria.
5. Follow `create-harness` to confirm every acceptance criterion gets proof.
6. Follow `create-plan` from a spec with no harness and confirm it gates plan
   writing.
7. Follow `verify-harness` and confirm completion claims require evidence.

## Performance Considerations

This work is documentation and local skill orchestration only. Runtime
performance is not relevant. The main performance concern is agent efficiency:
skills should avoid unnecessary artifact creation for read-only questions and
should keep routing decisions short.

## Migration Notes

The working tree currently shows a migration from `skills/` to `.codex/skills/`.
Implementation must treat that as user or prior-session work and resolve it
intentionally. Do not restore or remove paths blindly.

The preferred end state for this repository is:

```text
.codex/skills/      # executable project-local skills
ai/.doc/            # AI-generated workflow documents
docs/               # human-facing repository docs
AGENTS.md           # agent rules for this repository
```

If a publishing or sync workflow still needs a separate `skills/` tree, that
tree should be documented as generated or distribution output, not as the
primary editable source.

## References

- Source spec:
  `ai/.doc/specs/2026-05-30-aicoder-workflow-protocol.md`
- Related harness:
  `ai/.doc/harnesses/2026-06-06-aicoder-workflow.md`
- Repository rules: `AGENTS.md`
- Workflow guide: `docs/skill-workflow.md`
- AI document standard: `docs/ai-doc-output-standard.md`
- Existing entry skill: `.codex/skills/using-aicoder/SKILL.md`
- Existing plan skill: `.codex/skills/create-plan/SKILL.md`
