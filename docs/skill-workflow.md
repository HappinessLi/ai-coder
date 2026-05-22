# Skill Workflow

## Mental Model

The personal skills and the code-quality skills serve different layers:

- Workflow skills move the work forward: locate, research, plan, implement,
  iterate, hand off, and commit.
- Quality skills improve the shape of the work: readability, refactoring,
  module design, domain modeling, dependency direction, and SOLID.

Use them together rather than choosing one family over the other.

## Default Development Flow

```text
codebase-locator / codebase-pattern-finder
-> research-codebase
-> quality skill selection
-> create-plan
-> implement-plan
-> verification
-> create-handoff or commit
```

All document artifacts produced by this flow belong under `ai/.doc/`. The
canonical layout is defined in `docs/ai-doc-output-standard.md`.

## Quality Skill Selection

- Use `clean-code` for local readability: names, function length, comments,
  error handling, and unit test quality.
- Use `refactoring-patterns` when changing structure without changing behavior.
- Use `software-design-philosophy` for module boundaries, API shape, managers,
  information hiding, and shallow-module detection.
- Use `pragmatic-programmer` for DRY, orthogonality, technical debt, tracer
  bullets, and reversible decisions.
- Use `domain-driven-design` for domain vocabulary, entities, value objects,
  aggregates, bounded contexts, and anti-corruption layers.
- Use `clean-architecture` for dependency direction, ports/adapters, framework
  independence, Unity/C# and Lua boundaries, and SOLID checks.

## Unity C# / Lua Emphasis

When applying these skills to Unity projects:

- Treat gameplay rules as core logic that should be testable outside Unity
  where possible.
- Keep Unity framework concerns, view logic, networking, persistence, and Lua
  bridge details from leaking into core domain logic.
- Use domain language consistently for concepts such as Unit, Actor, Skill,
  Buff, Item, Quest, Scene, Panel, and Module.
- Prefer explicit seams around Lua hotfix entry points, C# services, config
  loading, network callbacks, and UI bindings.
- Avoid god managers and pass-through wrappers; prefer deep modules with small
  interfaces and meaningful behavior.

## Plan Implementation Quality Gate

Before marking a plan phase complete:

1. Confirm names are clear and domain-aligned.
2. Confirm functions/classes are cohesive and understandable.
3. Confirm abstractions protect real variation or testability.
4. Confirm dependency direction is intentional.
5. Confirm behavior is protected by tests or verification.
6. Confirm refactors are behavior-preserving and done in safe steps.
7. Remove dead code, temporary debug code, and stale compatibility shims.
