---
date: 2026-05-30T01:43:08+08:00
repository: AICoder
branch: master
topic: "AICoder workflow protocol"
tags: [ai-doc, spec, aicoder, workflow, spec, harness]
status: draft
last_updated: 2026-05-30
---

# AICoder Workflow Protocol

## Purpose

AICoder is the protocol layer for repeatable AI-assisted engineering work across
projects. It owns the workflow loop, document contracts, and verification
discipline. Individual projects own their implementation skills, architecture
rules, test commands, and coding conventions.

The operating principle:

```text
AICoder owns the loop. Projects own the implementation.
```

## Positioning

AICoder should not be a shared implementation skill bundle used unchanged by
every project. Projects need local customization. AICoder should provide the
common workflow structure that each project can adopt, copy, and adapt.

AICoder provides:

- `ai/.doc/` document layout and routing rules.
- A forced workflow from brainstorming to learning capture.
- General context discovery and AI document analysis skills.
- Spec, harness, plan, evidence, and learning artifact contracts.
- Project onboarding guidance for installing the protocol into a project.

Projects provide:

- Project-specific `.codex/skills/`.
- Project `AGENTS.md` rules.
- Implementation and quality skills.
- Build, test, release, and verification commands.
- Architecture, domain, and team conventions.

## Core Loop

The full AICoder loop is:

```text
using-aicoder
-> start-brainstorming
-> optional grill-me
-> research
-> create-spec
-> create-harness
-> create-plan
-> project-local implementation
-> verify-harness
-> capture-learnings
-> handoff or close
```

This loop is strict for behavior-changing work. Small read-only questions may
route directly to locator, research, or analyzer skills.

## Clarification Layer

Before a spec exists, the workflow is primarily a brainstorming workflow.
`start-brainstorming` is the default clarification entry point. Its job is to
turn a vague request into shared understanding that is ready to become a spec.

`grill-me` belongs in the same clarification layer, but it is a pressure-test
tool rather than the default starting point.

Use the two together like this:

```text
vague request
-> start-brainstorming
-> optional grill-me
-> create-spec
```

When the user already has a proposal, design, plan, or draft spec:

```text
existing idea
-> grill-me
-> revise understanding
-> create-spec or update-spec
```

### start-brainstorming

`start-brainstorming` owns discovery. It should:

- Ask one question at a time.
- Clarify goal, scope, non-scope, users, constraints, and success criteria.
- Decide which questions require human judgment.
- Route code-answerable questions to research instead of asking the user.
- Produce a concise shared-understanding summary for `create-spec`.

### grill-me

`grill-me` owns stress testing. It should:

- Challenge an existing idea, design, spec, or plan.
- Walk unresolved decision branches one at a time.
- Recommend answers while still forcing explicit decisions.
- Identify contradictions, missing constraints, and untested assumptions before
  `create-spec` freezes the intent.

## Iron Rules

```text
No spec without research when existing code is involved.
No spec from an unclear request without brainstorming first.
No plan without a harness.
No implementation without an approved plan.
No completion claim without harness evidence.
No repeated lesson without capture.
```

## Artifact Boundaries

### Spec

Spec owns intent.

Path:

```text
ai/.doc/specs/YYYY-MM-DD-topic.md
```

Spec answers:

- What are we trying to achieve?
- Why does it matter?
- What is in scope?
- What is explicitly out of scope?
- What behavior must exist after the work?
- What acceptance criteria decide completion?
- What constraints or risks shape the solution?

Spec should not contain detailed implementation steps. It may include
implementation constraints when they are part of the requirement.

### Harness

Harness owns proof.

Path:

```text
ai/.doc/harnesses/YYYY-MM-DD-topic.md
```

Harness answers:

- How will we prove each acceptance criterion?
- Which checks are automated?
- Which checks are manual?
- What fixtures, replay data, screenshots, logs, or metrics are needed?
- What failure signals should stop progress?
- Where should verification evidence be written?

`create-harness` should be automatically triggered by `using-aicoder` or
`create-plan` when a behavior-changing request has a spec but no harness.
However, harness remains an independent artifact, not a section hidden inside
the plan.

### Plan

Plan owns execution.

Path:

```text
ai/.doc/plans/YYYY-MM-DD-topic.md
```

Plan answers:

- What implementation phases are needed?
- Which files or modules are likely to change?
- What does each phase deliver?
- Which spec criteria does each phase satisfy?
- Which harness checks prove each phase?

`create-plan` must reference both the spec and the harness. If the harness is
missing or stale, `create-plan` must stop and create or update the harness first.

### Evidence

Evidence owns completion claims.

Evidence may live in:

```text
ai/.doc/harnesses/
ai/.doc/prs/
ai/.doc/handoffs/
```

Evidence records:

- Commands run.
- Exit status.
- Important output summaries.
- Manual verification notes.
- Screenshots, logs, replay files, or artifact paths.
- Unverified items and residual risk.

### Learnings

Learnings own cross-session and cross-project improvement.

Path:

```text
ai/.doc/decisions/
ai/.doc/research/
ai/.doc/handoffs/
```

Capture learnings when a project-specific lesson appears likely to recur, when
a workflow failed, when a harness gap caused rework, or when a local convention
should inform future specs.

## Skill Orchestration

### Entry Skill

Add a new entry skill:

```text
using-aicoder
```

Responsibilities:

- Classify the user request.
- Select the workflow path.
- Enforce the iron rules.
- Refuse to skip required artifacts for behavior-changing work.
- Delegate implementation to project-local skills.

### General AICoder Skills

These are cross-project skills and belong in AICoder:

```text
using-aicoder
project-onboarding
start-brainstorming
ai-doc-locator
ai-doc-analyzer
codebase-locator
codebase-pattern-finder
research-codebase
create-spec
create-harness
create-plan
iterate-plan
verify-harness
capture-learnings
create-handoff
grill-me
web-search-researcher
```

### Project-Owned Skills

These are better owned by individual projects, or provided by AICoder only as
starter templates:

```text
implement-plan
clean-code
refactoring-patterns
software-design-philosophy
pragmatic-programmer
domain-driven-design
clean-architecture
commit
project-test
project-release
```

The reason is practical: these skills depend heavily on project language,
architecture, build system, test framework, domain model, and team preferences.

## Routing Rules

| User Intent | Required Route |
| --- | --- |
| "Where is X?" | `codebase-locator` |
| "How does X work?" | `ai-doc-locator` -> `research-codebase` |
| "Find similar implementation" | `codebase-pattern-finder` |
| "I have a vague idea" | `start-brainstorming` -> research if needed -> `create-spec` |
| "Stress-test this idea/spec/plan" | `grill-me` -> revise understanding |
| "I want to build/change behavior" | `start-brainstorming` -> research -> `create-spec` -> `create-harness` -> `create-plan` |
| "We already have a spec" | Check research freshness -> ensure harness -> `create-plan` |
| "We already have a plan" | Ensure linked spec and harness exist -> project-local implementation |
| "How do we test/prove this?" | `create-harness` or `verify-harness` |
| "Work is done" | `verify-harness` before any completion claim |
| "Pause/resume later" | `create-handoff` |
| "This lesson should apply elsewhere" | `capture-learnings` |

## Harness Trigger Policy

`create-harness` should usually be AI-triggered, not manually invoked by the
user.

The user should be able to say:

```text
Create a plan for this spec.
```

If no harness exists, the workflow should do:

```text
create-plan
-> detect missing harness
-> create-harness
-> resume create-plan
```

Harness generation is automatic, but the harness artifact is independent. This
keeps proof reusable for implementation, review, CI, PR evidence, and future
regression work.

## Acceptance Criteria

This protocol is ready for implementation when:

- A `using-aicoder` skill can route common request types into the right path.
- A `start-brainstorming` skill can clarify vague requests into shared
  understanding before specs are written.
- A `create-spec` skill can produce `ai/.doc/specs/` artifacts with acceptance
  criteria and explicit non-scope.
- A `create-harness` skill can produce `ai/.doc/harnesses/` artifacts tied to
  spec criteria.
- `create-plan` refuses to proceed without a linked harness.
- `verify-harness` records evidence before completion claims.
- Project onboarding explains how projects should copy and customize AICoder
  workflow skills.

## First Implementation Slice

Keep the first implementation small:

1. Add `using-aicoder`.
2. Add `start-brainstorming`.
3. Add `create-spec`.
4. Add `create-harness`.
5. Add `verify-harness`.
6. Update `create-plan` so it requires linked spec and harness artifacts.
7. Update repository docs after the workflow works.

Do not rewrite project-owned quality skills in the first slice.

## Public Workflow Inspirations

- GitHub Spec Kit: artifact chain from spec to plan to tasks to implementation.
- Kiro specs: requirements, design, and tasks as separate artifacts.
- OpenAI harness engineering: engineer the agent environment, feedback loop, and
  verification path, not just the prompt.
- Evaluation harness practice: repeatable scenarios and stable scoring or
  evidence make AI work comparable across attempts.
