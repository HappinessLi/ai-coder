# AICoder Agent Guide

## Purpose

This repository is the source of truth for personal AI coding skills and
workflow conventions. Prefer improving reusable skills and workflows here
instead of scattering one-off instructions across projects.

## Skill Usage Model

Use the existing workflow skills for execution:

- `codebase-locator`: find relevant files and directories.
- `codebase-pattern-finder`: find similar implementations and usage patterns.
- `research-codebase`: document how the codebase works today.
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

- Research before changing code unless the change is trivial.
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
