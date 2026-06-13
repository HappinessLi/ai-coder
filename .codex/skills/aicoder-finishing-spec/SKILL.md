---
name: aicoder-finishing-spec
description: AICoder finishing stage. Use after final verification to ask the user about commit, PR, handoff, research updates, and final result recording. Does not prove completion; verification must happen first.
---

# AICoder Finishing Spec

Use this skill only after `aicoder-verification`.

Finishing records decisions. It does not replace verification.

## Required User Decisions

Ask the user which finishing actions they want:

- Commit changes or leave uncommitted.
- Open a PR or skip PR creation.
- Create a handoff or skip handoff.
- Update related research or knowledge docs.
- Record any follow-up task.

## Research Update Boundary

Research updates are optional and separate from the execution workflow.

Ask:

```text
Should this work update any related research / knowledge document?
```

Record one decision:

- No research update.
- Update existing research.
- Create new research.
- Start a separate knowledge workflow later.

If the user chooses a research update, start the independent knowledge workflow.
Do not silently create research documents during finishing.

## Plan Update

Update the `Finishing` section in the plan:

- [ ] Commit/PR/handoff options reviewed with user
- [ ] Research update option reviewed with user
- [ ] User decision recorded: ...
- [ ] Follow-up workflow started if user requested research update
- [ ] Final status recorded
