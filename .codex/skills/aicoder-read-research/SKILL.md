---
name: aicoder-read-research
description: Read-only AICoder context gathering stage. Use after aicoder-start-spec when a task needs existing AI document context, code locations, or similar implementation patterns before design or planning. Never creates or updates research documents.
---

# AICoder Read Research

Use this skill to consume existing context. It is not a knowledge-production
skill.

## Core Rule

Read and compress existing context for the current task:

```text
existing AI docs + code locations + similar patterns -> task-local context
```

Do not call `research-codebase`. Do not create or update research documents.

## Allowed Context Sources

Use the smallest useful set:

- `ai-doc-locator` to find existing AI documents.
- `ai-doc-analyzer` to extract useful points from existing AI documents.
- `codebase-locator` to find relevant files and directories.
- `codebase-pattern-finder` to find similar implementations.
- Direct file reads for relevant source, docs, plans, handoffs, and decisions.

## Not Allowed

- Do not invoke `research-codebase`.
- Do not write `ai/.doc/research/`.
- Do not write `ai/.doc/decisions/`.
- Do not create encyclopedia, terminology, or long-lived knowledge docs.
- Do not expand the task beyond the current `Spec Context`.

## Output Contract

Return a compact `Research Context` summary:

```markdown
## Research Context

- AI docs checked:
  - ...
- Code locations:
  - ...
- Similar patterns:
  - ...
- Relevant constraints:
  - ...
- Remaining unknowns:
  - ...
```

If reusable research should be created or updated, record that as a finishing
question for `aicoder-finishing-spec`; do not do it in this stage.
