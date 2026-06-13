---
name: aicoder-start-spec
description: Mandatory AICoder entry skill for behavior-changing work. Use to organize user intent into task context before research, planning, implementation, verification, or finishing. This is a process stage, not a default document artifact.
---

# AICoder Start Spec

Start every AICoder behavior-changing task here.

This skill owns task control context. It does not create a spec document by
default.

## Core Rule

Clarify the task before planning or implementing:

```text
intent -> scope -> non-scope -> constraints -> acceptance criteria -> next stage
```

## Process

1. Classify the request:
   - Read-only question
   - Bug fix
   - Feature/change
   - Refactor
   - Documentation-only change
   - Plan/implementation/resume/finish request
2. Build a concise `Spec Context` in the conversation:
   - Goal
   - Scope
   - Non-scope
   - Constraints
   - Acceptance criteria
   - Known risks
   - Unknowns that require code or AI-doc context
3. Ask only for human judgment that cannot be answered from the repository.
4. Decide the next stage:
   - Trivial/read-only: answer directly after necessary reads.
   - Needs context: invoke `aicoder-read-research`.
   - Needs design challenge: invoke `aicoder-grillme`.
   - Needs a plan: invoke `aicoder-create-plan`.
   - Existing plan: invoke `aicoder-implement-plan`.

## Output Contract

Produce a short `Spec Context` summary before moving on:

```markdown
## Spec Context

- Goal: ...
- Scope: ...
- Non-scope: ...
- Constraints: ...
- Acceptance criteria:
  - ...
- Context needed:
  - ...
- Next stage: ...
```

Do not write `ai/.doc/specs/` unless the user explicitly asks for a standalone
spec document.

## Stop Conditions

Stop and ask the user when:

- Acceptance criteria cannot be inferred.
- Scope and non-scope conflict.
- The requested change would be risky without explicit approval.
- The user asks to skip a required plan or verification gate.
