# AICoder

A personal AI coding skill repository.

This repository collects local Codex skills, code-quality skills, and workflow
rules into one versioned place. The goal is to make AI-assisted development
repeatable: research first, plan carefully, implement with quality gates, verify
before claiming completion, and preserve handoff context.

## Repository Layout

- `.codex/skills/`: project-local executable Codex skills.
- `docs/skill-workflow.md`: how the skills are intended to work together.
- `docs/ai-doc-output-standard.md`: canonical `ai/.doc/` output rules.
- `AGENTS.md`: rules for AI agents working in this repository.

## Core Workflow

1. Start behavior-changing work with `aicoder-start-spec` to clarify intent,
   scope, non-scope, constraints, and acceptance criteria.
2. Use `aicoder-read-research` only to consume existing context and locate code;
   it does not create research documents.
3. For non-trivial work, create one checkbox-driven plan under `ai/.doc/plans/`
   with context, steps, verification, tests, and finishing decisions.
4. Implement the plan phase by phase; each phase must pass its verification gate
   before the next phase starts.
5. Run `aicoder-verification` before completion and `aicoder-finishing-spec`
   before commit, PR, handoff, or optional research updates.

## AI Document Output

The default execution artifact is a single plan document under
`ai/.doc/plans/`. Other AI document types are optional and should only be
created when explicitly requested or when a separate knowledge workflow is
started.

## Branches

- `master`: stable base.
- `rel/rel_1.0.0`: release branch for version 1.0.0.
- `dev/dev_1.0.0`: active development branch for version 1.0.0.
