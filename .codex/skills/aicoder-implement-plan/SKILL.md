---
name: aicoder-implement-plan
description: Execute an AICoder plan strictly phase by phase. Use for implementation from ai/.doc/plans where every phase has checkboxes and verification gates. Stops when verification fails or the plan no longer matches reality.
---

# AICoder Implement Plan

Use this skill after an AICoder plan passes the post-plan grill gate.

## Core Rule

Follow the plan phase by phase:

```text
phase steps -> phase verification -> phase gate -> next phase
```

Do not enter the next phase until the current phase gate passes.

## Process

1. Read the plan completely.
2. Find the first unchecked phase or step.
3. Read all files referenced by that phase before editing.
4. Implement only the current phase scope.
5. Run the phase verification checks.
6. Fix failures before proceeding.
7. Update checkboxes in the plan after work and verification actually complete.
8. Move to the next phase only after the phase gate checkbox is justified.

## Failure Rules

Stop and report when:

- A verification check fails and cannot be fixed within the current phase.
- The repository reality conflicts with the plan.
- The phase requires scope expansion.
- A manual verification checkbox requires user confirmation.

Use `iterate-plan` when the plan must change. Update the existing plan; do not
create a replacement plan.

## Plan Checkbox Discipline

- Mark implementation checkboxes only after the work is done.
- Mark automated verification checkboxes only after the command passes.
- Mark manual verification checkboxes only after the user confirms them.
- Leave unchecked items visible for future context recovery.
