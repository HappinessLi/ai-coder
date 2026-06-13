# AICoder Agent Guide

## Purpose

This repository is the source of truth for personal AI coding skills and
workflow conventions. Prefer improving reusable skills and workflows here
instead of scattering one-off instructions across projects.

## Skill Usage Model

Use the AICoder workflow skills for behavior-changing execution:

- `aicoder-start-spec`: clarify intent, scope, non-scope, constraints, and
  acceptance criteria.
- `aicoder-read-research`: read existing AI context and locate code; do not
  create research documents.
- `aicoder-grillme`: challenge the design before planning and the plan before
  implementation.
- `aicoder-create-plan`: create the single checkbox-driven plan document when
  non-trivial work needs one.
- `aicoder-implement-plan`: execute a plan phase by phase.
- `aicoder-verification`: perform final review, debug, test, and acceptance
  checks.
- `aicoder-finishing-spec`: ask about commit, PR, handoff, research updates, and
  final status.

Use the existing support skills for execution:

- `codebase-locator`: find relevant files and directories.
- `codebase-pattern-finder`: find similar implementations and usage patterns.
- `research-codebase`: document how the codebase works today only when starting
  an independent knowledge workflow.
- `create-plan`: create detailed implementation plans.
- `implement-plan`: execute approved plans with verification.
- `iterate-plan`: update plans after feedback.
- `create-handoff`: preserve context for future sessions.
- `commit`: create intentional commits with user approval.

Use the quality skills as implementation guardrails:

- `clean-code`: naming, readability, functions, comments, errors, tests.
- `refactoring-patterns`: safe behavior-preserving transformations.
- `software-design-philosophy`: deep modules, information hiding, complexity.
- `pragmatic-programmer`: DRY, orthogonality, tracer bullets, reversibility.
- `domain-driven-design`: domain language, aggregates, bounded contexts.
- `clean-architecture`: dependency rule, SOLID, ports/adapters, boundaries.

## Operating Rules

- Clarify intent before changing code unless the change is trivial.
- Use at most one default execution document: a checkbox-driven plan under
  `ai/.doc/plans/`.
- Do not create standalone spec, harness, research, or decision documents unless
  explicitly requested or switching into an independent knowledge/handoff flow.
- Write all AI-generated documents under `ai/.doc/`; follow
  `docs/ai-doc-output-standard.md`.
- Do not create `thoughts/`, `docs/ai/`, `.scratch/`, or ad-hoc AI document
  directories unless the user explicitly requests that exact path.
- Do not use research-only skills to critique architecture; use quality skills
  for judgment and refactoring advice.
- Use the smallest relevant set of quality skills for each task.
- Keep changes small, reviewable, and behavior-preserving unless behavior change
  is explicitly part of the task.
- Verify before claiming completion.
