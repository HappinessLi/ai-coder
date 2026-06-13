---
name: create-plan
description: Create detailed implementation plans under ai/.doc/plans. In AICoder workflows this is the only default document artifact and must include task context, research context, implementation phases, verification gates, finishing decisions, and checkboxes for all actionable items.
---

# Create Plan

Create one executable plan document for non-trivial work.

For AICoder tasks, this skill is used by `aicoder-create-plan`. Do not create
separate spec, harness, research, or decision documents unless the user
explicitly asks for them.

## Core Rules

- Use one plan file as the state carrier:
  `ai/.doc/plans/YYYY-MM-DD-topic.md`.
- Put clarified intent, context, steps, verification, tests, and finishing into
  the plan.
- Every actionable item must use a checkbox.
- Every implementation phase must include a verification section and a gate.
- If the task is small enough to complete safely in conversation, do not create
  a plan file.
- If the plan is wrong after review, update the same plan through
  `iterate-plan`; do not create a second plan.

## Inputs

Before writing a plan, collect:

- `Spec Context` from `aicoder-start-spec` or the conversation.
- `Research Context` from `aicoder-read-research` when needed.
- Design decisions from the pre-plan `aicoder-grillme` gate.
- Relevant file paths, commands, and constraints.

Stop and clarify if acceptance criteria, scope, or verification are unclear.

## Plan Template

Use this structure:

```markdown
---
date: YYYY-MM-DDTHH:MM:SS+08:00
repository: [repo]
branch: [branch]
topic: "[topic]"
tags: [ai-doc, plan]
status: active
last_updated: YYYY-MM-DD
---

# [Task Name] Plan

## Task Context

- [ ] Goal is clear: ...
- [ ] Scope is clear: ...
- [ ] Non-scope is clear: ...
- [ ] Constraints are recorded: ...
- [ ] Acceptance criteria are listed:
  - [ ] ...

## Research Context

- [ ] Existing AI docs checked: ...
- [ ] Relevant code locations identified: ...
- [ ] Necessary source files read: ...
- [ ] Similar patterns checked: ...
- [ ] No extra research document is required

## Design Confirmation

- [ ] Pre-plan grill gate passed
- [ ] Key boundaries confirmed
- [ ] Risks handled or accepted
- [ ] No blocking open questions remain

## Implementation Phases

### Phase 1: [Name]

#### Steps

- [ ] ...

#### Verification

- [ ] Automated check: `...`
- [ ] Manual check: ...
- [ ] Output/result reviewed
- [ ] Phase acceptance criteria met

#### Gate

- [ ] Phase 1 verified; proceed to next phase

### Phase 2: [Name]

#### Steps

- [ ] ...

#### Verification

- [ ] Automated check: `...`
- [ ] Manual check: ...
- [ ] Output/result reviewed
- [ ] Phase acceptance criteria met

#### Gate

- [ ] Phase 2 verified; proceed to next phase

## Final Verification

- [ ] Code review completed
- [ ] Debug checks completed
- [ ] Tests/build/lint/typecheck completed
- [ ] Acceptance criteria checked
- [ ] Residual risks documented
- [ ] Final output verified

## Finishing

- [ ] Commit/PR/handoff options reviewed with user
- [ ] Research update option reviewed with user
- [ ] User decision recorded: [pending]
- [ ] Follow-up workflow started if user requested research update
- [ ] Final status recorded

## References

- ...
```

## Quality Requirements

- Keep phases small enough to verify independently.
- Include exact commands where automated checks are known.
- Separate automated checks from manual checks when both exist.
- Make residual risk explicit instead of hiding skipped checks.
- Keep the plan free of placeholders, unresolved questions, and vague steps.

## Review

After writing the plan:

1. Run the post-plan `aicoder-grillme` gate.
2. Fix issues in the same plan with `iterate-plan`.
3. Proceed to `aicoder-implement-plan` only after the plan passes review.
