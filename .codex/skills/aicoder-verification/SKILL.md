---
name: aicoder-verification
description: Final AICoder verification stage. Use after plan implementation to review, debug, test, validate outputs, and confirm acceptance criteria. This replaces default standalone harness documents; evidence is recorded in the plan unless the user explicitly asks otherwise.
---

# AICoder Verification

Use this skill after implementation and before finishing.

This is the integrated harness stage. It does not create a standalone harness
document by default.

## Core Rule

Verify against the plan:

```text
review + debug + tests + output checks + acceptance criteria -> final evidence
```

## Required Checks

Use the checks that apply to the task:

- Review changed files for correctness, scope, and accidental edits.
- Run planned automated checks: tests, build, lint, typecheck, scripts, or
  command-line smoke checks.
- Debug any failing check before claiming completion.
- Validate output artifacts when the task creates files, UI, generated content,
  or documentation.
- Compare the result against every acceptance criterion in the plan.
- Record skipped checks and residual risk.

## Evidence Location

Update the `Final Verification` section in the same plan:

- Mark passed checks with `[x]`.
- Leave failed or skipped checks unchecked.
- Add brief evidence next to the checkbox when useful: command, exit status, or
  result summary.

Do not create `ai/.doc/harnesses/` unless the user explicitly asks for a
standalone verification runbook.

## Completion Gate

Do not move to `aicoder-finishing-spec` until:

- Required automated checks pass, or skipped checks are documented.
- Acceptance criteria are checked.
- Residual risks are explicit.
