# AI Document Output Standard

All AI-generated project documents must live under `ai/.doc/`.

This keeps agent output predictable, searchable, and easy to clean up. Do not
write new AI artifacts to `thoughts/`, `docs/ai/`, `.scratch/`, ad-hoc `notes/`,
or other project-specific locations unless the user explicitly asks for that
exact path.

For the AICoder execution workflow, the default artifact is a single plan under
`ai/.doc/plans/`. Spec, harness, research, decision, and handoff documents are
optional and should be created only when explicitly requested or when a separate
knowledge/handoff workflow is started.

## Canonical Root

```text
ai/.doc/
```

Use forward slashes even on macOS/Linux when writing paths. If the user writes
`ai\.doc\`, treat it as `ai/.doc/`.

## Directory Layout

```text
ai/.doc/
  specs/        # Feature specs, requirements, acceptance criteria
  harnesses/    # Verification harness notes, replay docs, runbooks
  research/     # Codebase research and as-is documentation
  plans/        # Implementation plans
  handoffs/     # Session handoff documents
  decisions/    # AI-authored decisions, tradeoffs, lightweight ADR-like notes
  tickets/      # Ticket snapshots or task briefs
  prs/          # PR descriptions, review notes, merge summaries
  notes/        # General AI notes that do not fit a stricter category
  global/       # Cross-repository AI documents
  searchable/   # Optional read-only search index; never edit directly
```

## Routing Rules

- Use `ai/.doc/plans/` for the default execution document. It should include
  task context, research context, implementation phases, verification, tests,
  finishing decisions, and checkboxes for all actionable items.
- Use `ai/.doc/specs/` only when the user explicitly asks for a standalone spec
  or when requirements must be shared independently from the execution plan.
- Use `ai/.doc/harnesses/` when describing how to prove behavior with tests,
  replay scripts, CLI harnesses, Unity EditMode/PlayMode tests, Lua runners, or
  other repeatable checks that deserve a standalone runbook. Otherwise keep
  verification inside the plan.
- Use `ai/.doc/research/` for reusable knowledge produced by a separate
  research workflow. The main AICoder execution flow only reads research.
- Use `ai/.doc/handoffs/` for context transfer between sessions.
- Use `ai/.doc/decisions/` for tradeoffs or architecture decisions discovered
  during AI-assisted work, after user confirmation or clear durable value.
- Use `ai/.doc/notes/` only when no stricter directory applies.

## Naming

Prefer date-prefixed kebab-case names:

```text
ai/.doc/specs/2026-05-23-buff-system-refactor.md
ai/.doc/harnesses/2026-05-23-buff-replay-harness.md
ai/.doc/research/2026-05-23-battle-lua-bridge.md
ai/.doc/plans/2026-05-23-buff-system-refactor.md
ai/.doc/handoffs/general/2026-05-23_21-30-00_buff-system-refactor.md
ai/.doc/decisions/2026-05-23-buff-boundary.md
```

If a ticket id exists, include it after the date:

```text
ai/.doc/plans/2026-05-23-ENG-1234-buff-system-refactor.md
```

## Frontmatter

Long-lived AI documents should start with YAML frontmatter:

```markdown
---
date: 2026-05-23T21:30:00+08:00
repository: XFramework
branch: dev/dev_1.0.0
topic: "Buff system refactor"
tags: [ai-doc, spec, unity, lua]
status: draft
last_updated: 2026-05-23
---
```

Use `status: draft`, `status: active`, `status: complete`, or
`status: superseded`.

## Searchable Index

If `ai/.doc/searchable/` exists, treat it as read-only. It may contain hard
links or generated copies for search. Always report the editable path by
removing only the `searchable/` segment:

```text
ai/.doc/searchable/research/foo.md -> ai/.doc/research/foo.md
```

## Project Integration

Every project that uses AICoder should include this rule in its `AGENTS.md`:

```markdown
All AI-generated documents must be written under `ai/.doc/`.
Do not create `thoughts/`, `docs/ai/`, `.scratch/`, or ad-hoc AI document
directories unless the user explicitly requests that exact path.
```
