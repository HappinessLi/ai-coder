# AICoder

A personal AI coding skill repository.

This repository collects local Codex skills, code-quality skills, and workflow
rules into one versioned place. The goal is to make AI-assisted development
repeatable: research first, plan carefully, implement with quality gates, verify
before claiming completion, and preserve handoff context.

## Repository Layout

- `skills/`: copied Codex skills from `~/.codex/skills`.
- `docs/skill-workflow.md`: how the skills are intended to work together.
- `AGENTS.md`: rules for AI agents working in this repository.

## Core Workflow

1. Locate and research the codebase before changing it.
2. Create or update an implementation plan when the work is non-trivial.
3. During implementation, apply clean-code, refactoring, design, DDD, and
   architecture quality gates.
4. Verify each phase with tests, builds, or explicit success criteria.
5. Capture handoff notes when work needs to continue in another session.

## Branches

- `master`: stable base.
- `rel/rel_1.0.0`: release branch for version 1.0.0.
- `dev/dev_1.0.0`: active development branch for version 1.0.0.

