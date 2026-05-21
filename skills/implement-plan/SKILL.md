---
name: implement-plan
description: Implement technical plans from thoughts/shared/plans with verification
---

# Implement Plan

You are tasked with implementing an approved technical plan from `thoughts/shared/plans/`. These plans contain phases with specific changes and success criteria.

## Getting Started

When given a plan path:
- Read the plan completely and check for any existing checkmarks (- [x])
- Read the original ticket and all files mentioned in the plan
- **Read files fully** - never use limit/offset parameters, you need complete context
- Think deeply about how the pieces fit together
- Create a todo list to track your progress
- Start implementing if you understand what needs to be done

If no plan path provided, ask for one.

## Implementation Philosophy

Plans are carefully designed, but reality can be messy. Your job is to:
- Follow the plan's intent while adapting to what you find
- Implement each phase fully before moving to the next
- Verify your work makes sense in the broader codebase context
- Update checkboxes in the plan as you complete sections
- Apply the installed code-quality skills as implementation guardrails, not as optional polish

When things don't match the plan exactly, think about why and communicate clearly. The plan is your guide, but your judgment matters too.

If you encounter a mismatch:
- STOP and think deeply about why the plan can't be followed
- Present the issue clearly:
  ```
  Issue in Phase [N]:
  Expected: [what the plan says]
  Found: [actual situation]
  Why this matters: [explanation]

  How should I proceed?
  ```

## Quality Skill Integration

Use the installed code-quality skills as quality gates while implementing. They should shape the implementation, not merely review it after the fact.

Apply these skills when their concerns appear:
- `clean-code`: Use when writing or modifying functions, classes, tests, names, comments, error handling, or any code that needs to become easier to read and maintain.
- `refactoring-patterns`: Use before restructuring existing code. Prefer named, behavior-preserving refactors in small safe steps.
- `software-design-philosophy`: Use when creating or changing module boundaries, public APIs, managers, adapters, or shared abstractions. Watch for shallow modules, information leakage, and complexity displacement.
- `pragmatic-programmer`: Use to check DRY, orthogonality, reversibility, tracer bullets, broken windows, build-vs-buy decisions, and technical debt tradeoffs.
- `domain-driven-design`: Use when touching domain or gameplay concepts, entities, aggregates, bounded contexts, domain events, or ubiquitous language.
- `clean-architecture`: Use when changing dependency direction, ports/adapters, framework-facing code, C# / Lua boundaries, Unity integration boundaries, or core business/gameplay rules. Use this for SOLID checks.

Before editing a phase, decide which of these skills are relevant and let them guide the shape of the implementation. Do not force every skill onto every change; use the smallest set that materially improves the work.

During implementation:
- Prefer clear names that match the codebase's domain language.
- Keep functions and modules cohesive; split by reason to change, not by arbitrary size.
- Avoid speculative abstractions. Add seams only when they protect a real variation or make important behavior testable.
- Keep dependencies pointing in the intended direction. Core logic should not casually depend on Unity, infrastructure, persistence, networking, or Lua bridge details unless the surrounding architecture already requires it.
- Preserve behavior while refactoring. If behavior changes, make that explicit and verify it.
- Leave code cleaner than you found it, but do not smuggle unrelated cleanup into a phase.

Before marking a phase complete, run a short quality review:
- Are names clear, consistent, and domain-aligned?
- Are functions/classes cohesive and understandable?
- Did we avoid unnecessary abstraction and cleverness?
- Are dependency directions and module boundaries clean?
- Is behavior protected by tests or another verification signal?
- If refactoring happened, was it behavior-preserving and done in safe steps?
- Is there any dead code, temporary debug code, or stale compatibility shim left behind?

## Verification Approach

After implementing a phase:
- Perform the quality review from "Quality Skill Integration" and fix material issues before claiming the phase is complete
- Run the success criteria checks (usually `make check test` covers everything)
- Fix any issues before proceeding
- Update your progress in both the plan and your todos
- Check off completed items in the plan file itself using Edit
- **Pause for human verification**: After completing all automated verification for a phase, pause and inform the human that the phase is ready for manual testing. Use this format:
  ```
  Phase [N] Complete - Ready for Manual Verification

  Automated verification passed:
  - [List automated checks that passed]

  Please perform the manual verification steps listed in the plan:
  - [List manual verification items from the plan]

  Let me know when manual testing is complete so I can proceed to Phase [N+1].
  ```

If instructed to execute multiple phases consecutively, skip the pause until the last phase. Otherwise, assume you are just doing one phase.

do not check off items in the manual testing steps until confirmed by the user.


## If You Get Stuck

When something isn't working as expected:
- First, make sure you've read and understood all the relevant code
- Consider if the codebase has evolved since the plan was written
- Present the mismatch clearly and ask for guidance

Use sub-tasks sparingly - mainly for targeted debugging or exploring unfamiliar territory.

## Resuming Work

If the plan has existing checkmarks:
- Trust that completed work is done
- Pick up from the first unchecked item
- Verify previous work only if something seems off

Remember: You're implementing a solution, not just checking boxes. Keep the end goal in mind and maintain forward momentum.
