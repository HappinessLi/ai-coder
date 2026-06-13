---
name: using-aicoder
description: Use when starting AICoder-assisted project work, handling behavior-changing requests, creating or implementing plans, verifying completion, or finishing work. Routes work through the single-plan AICoder workflow.
---

# Using AICoder

AICoder is the workflow protocol for repeatable AI-assisted engineering. It owns
the loop; projects own implementation details.

## Core Rule

Before acting, classify the request and route it through the smallest required
AICoder path. For behavior-changing work, start with `aicoder-start-spec` and
use one plan as the default execution artifact:

```text
aicoder-start-spec
-> aicoder-read-research
-> aicoder-grillme
-> aicoder-create-plan
-> aicoder-grillme
-> aicoder-implement-plan
-> aicoder-verification
-> aicoder-finishing-spec
```

Small tasks may stay in conversation without a plan file. Non-trivial tasks use
one plan document under `ai/.doc/plans/`.

## Iron Rules

- No behavior-changing work without clarified intent and acceptance criteria.
- No new research document in the main execution flow.
- No default spec or harness documents; use the plan as the single state
  carrier.
- No implementation of non-trivial work without a checked plan.
- No phase transition until the phase verification gate passes.
- No completion claim without final verification evidence.
- No finishing step without asking whether related research should be updated.

## Request Routing

| User intent | Route |
| --- | --- |
| Find files or components | `codebase-locator` |
| Understand current behavior | read files directly, or use `ai-doc-locator` / `codebase-locator` as needed |
| Find similar implementation | `codebase-pattern-finder` |
| Build or change behavior | `aicoder-start-spec` -> `aicoder-read-research` if needed -> `aicoder-grillme` -> `aicoder-create-plan` |
| Plan from existing context | `aicoder-start-spec` -> `aicoder-create-plan` |
| Implement existing plan | `aicoder-implement-plan` |
| Prove or test behavior | `aicoder-verification` |
| Claim completion | `aicoder-verification` first |
| Pause or transfer context | `create-handoff` |
| Preserve reusable lesson | ask during `aicoder-finishing-spec`; run a separate knowledge workflow only if requested |

## Artifact Boundaries

- `ai/.doc/plans/`: the only default execution document. It contains task
  context, research context, design confirmation, implementation steps,
  verification, and finishing decisions.
- `ai/.doc/research/`: reusable knowledge produced by an independent knowledge
  workflow, not by the main execution flow.
- `ai/.doc/decisions/`: durable tradeoffs only when explicitly requested or
  clearly worth preserving after user confirmation.
- `ai/.doc/handoffs/`: resumable session context when the user wants to pause or
  transfer work.

Spec is a process stage. Verification is a process stage. Plan is the default
state carrier.

## Missing Skill Fallback

Some protocol skills may not exist yet. If a required downstream skill is
missing, do not skip the gate. Follow the relevant contract manually in the
conversation or in the existing plan, state that the dedicated skill is missing,
and keep the workflow moving.

## Operating Notes

- Keep plan files checkbox-driven so future sessions can resume from the first
  unchecked item.
- Use `aicoder-read-research` only to consume existing context. It must not
  invoke `research-codebase`.
- Keep project-specific architecture, code style, test commands, and release
  rules in the project's own `AGENTS.md` and local skills.
- For trivial read-only questions, route directly to the locator or analyzer
  skill and do not create unnecessary artifacts.
- When the user explicitly asks to skip planning or documentation, explain which
  gate would be skipped and ask for confirmation before narrowing scope.
