---
name: aicoder-grillme
description: AICoder design and plan challenge gate. Use before plan creation to confirm the design direction, and after plan creation to check whether the plan satisfies the task before implementation. Delegates questioning style to grill-me.
---

# AICoder Grill Me

Use this skill as a gate, not a document-producing stage.

It appears twice in the AICoder flow:

```text
before plan: validate design direction
after plan: validate executable plan
```

## Before Plan

Challenge the `Spec Context` and `Research Context`:

- Is the goal precise enough?
- Is scope small enough?
- Is non-scope explicit?
- Are acceptance criteria testable?
- Are risks and constraints handled?
- Is a plan needed, or is the task small enough to do directly?

Ask one question at a time. Provide a recommended answer with each question.
If code can answer the question, read code instead of asking the user.

## After Plan

Challenge the plan before implementation:

- Does every acceptance criterion map to steps and verification?
- Does every phase have checkboxes?
- Does every phase have an explicit gate before the next phase?
- Are automated and manual checks separated where relevant?
- Are there open questions, placeholders, or vague tasks?

If the plan does not pass, invoke `iterate-plan` through
`aicoder-create-plan`/`aicoder-grillme` rather than implementing.

## Output Contract

Return either:

```markdown
Grill gate passed: [brief reason]
```

or:

```markdown
Grill gate failed:
- Issue: ...
- Required change: ...
- Next stage: iterate-plan
```
