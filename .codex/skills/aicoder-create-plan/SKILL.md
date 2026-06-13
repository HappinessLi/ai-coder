---
name: aicoder-create-plan
description: Create the single AICoder execution plan for non-trivial work. Use after aicoder-start-spec, aicoder-read-research, and the pre-plan grill gate. Wraps create-plan with Superpowers-style task granularity, file mapping, no-placeholder self-review, phase verification gates, and the rule that the plan is the only default artifact.
---

# AICoder Create Plan

Use this skill to create the only default AICoder execution document:

```text
ai/.doc/plans/YYYY-MM-DD-topic.md
```

Spec, research, harness, verification, and finishing are plan sections or
process stages, not default standalone documents.

This skill adapts the useful parts of Superpowers `writing-plans`:

- Write for a future agent with little local context.
- Map files before decomposing tasks.
- Break work into bite-sized checkbox steps.
- Include exact commands and expected results.
- Self-review for missing coverage and placeholders.

## Core Rules

- Create at most one document for the task: the plan.
- Put task context, steps, checks, tests, verification, and finishing into that
  plan.
- Every actionable item must use a checkbox.
- Every phase must have a verification gate.
- Do not create `ai/.doc/specs/`, `ai/.doc/harnesses/`,
  `ai/.doc/research/`, or `ai/.doc/decisions/` unless the user explicitly asks.
- For small tasks, skip the file and keep the plan in the conversation.
- Do not add commit steps inside implementation phases unless the user
  explicitly asks. Commit/PR decisions belong to `aicoder-finishing-spec`.

## Planning Process

1. Confirm inputs:
   - `Spec Context` exists or can be summarized from the conversation.
   - `Research Context` is present when existing code or prior AI context
     matters.
   - Pre-plan `aicoder-grillme` passed or the remaining questions are resolved.
2. Scope-check the task:
   - If it spans independent subsystems, split it into separate plans.
   - If it is small and low risk, keep the plan in conversation.
   - If implementation needs multiple phases, write the plan file.
3. Build a file map before writing phases:
   - List files to create, modify, read, or test.
   - State what each file is responsible for.
   - Follow existing project structure and patterns.
4. Decompose into tasks:
   - Prefer steps that take roughly 2-5 minutes.
   - Each step should be one concrete action.
   - For code changes, include enough code shape, function names, or exact
     edit intent that another agent can execute without guessing.
5. Attach verification:
   - Every phase gets automated checks when available.
   - Every phase gets manual checks when automation cannot prove the behavior.
   - Every phase has a gate checkbox that blocks the next phase.
6. Run self-review before presenting the plan.

## Required Plan Sections

Use this structure for plan files:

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

# [Task Name] Implementation Plan

> **For agentic workers:** REQUIRED FLOW: use `aicoder-implement-plan` to
> execute this plan phase by phase. Steps use checkbox (`- [ ]`) syntax for
> context recovery. Do not proceed past a phase gate until verification passes.

**Goal:** [One sentence describing the outcome]

**Approach:** [2-3 sentences describing the implementation strategy]

**Primary Verification:** [Main command or check that proves the work]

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

## File Map

- [ ] Create: `path/to/new-file.ext` - [responsibility]
- [ ] Modify: `path/to/existing-file.ext` - [responsibility/change]
- [ ] Test: `path/to/test-file.ext` - [coverage]
- [ ] Read/reference: `path/to/context-file.ext` - [why it matters]

## Implementation Phases

### Phase 1: [Name]

**Files:**

- Modify: `exact/path.ext`
- Test: `exact/test/path.ext`

#### Steps

- [ ] Step 1: [specific action]

  Details: [specific edit, code shape, or command]

- [ ] Step 2: [specific action]

  Run: `[command]`

  Expected: [expected result]

#### Verification

- [ ] Automated check: `...`
- [ ] Manual check: ...
- [ ] Output/result reviewed
- [ ] Phase acceptance criteria met

#### Gate

- [ ] Phase 1 verified; proceed to next phase

### Phase 2: [Name]

**Files:**

- Modify: `exact/path.ext`
- Test: `exact/test/path.ext`

#### Steps

- [ ] Step 1: [specific action]

  Details: [specific edit, code shape, or command]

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

## No Placeholders

Treat these as plan failures:

- `TBD`, `TODO`, `later`, `fill in`.
- "Add proper error handling" without specifying the error path.
- "Write tests" without naming the test file, test case, command, and expected
  result.
- "Similar to Phase N" without repeating enough detail to execute the phase in
  isolation.
- Steps that require code changes but do not identify the target file or symbol.
- Verification commands without expected pass/fail meaning.

## Self-Review

Before presenting the plan, check and fix it inline:

- [ ] Every acceptance criterion maps to at least one phase or verification item.
- [ ] Every phase has files, steps, verification, and a gate.
- [ ] Every actionable line uses checkbox syntax.
- [ ] No placeholders or vague implementation instructions remain.
- [ ] Commands have expected results.
- [ ] Manual checks say who must confirm them.
- [ ] Finishing asks about commit/PR/handoff and research updates.

## Review Gate

After writing the plan:

1. Report the plan path.
2. Invoke `aicoder-grillme` for the post-plan gate.
3. If the gate fails, update the same plan through `iterate-plan`.
4. Do not create a second plan.
5. Proceed to `aicoder-implement-plan` only after the post-plan gate passes.
