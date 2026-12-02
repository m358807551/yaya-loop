# AI-assisted development · Coding Rules

> This file governs the code and collaboration behavior of an AI working in this project. The AI must read it at the beginning of each session and actively follow it when proposing or implementing changes.
>
> **Structure:** The rules have four layers. Layer 1 is the stack-independent collaboration contract and has the highest priority. Layer 2 contains general design and architecture principles. Layer 3 imports engine or platform practices. Layer 4 imports programming-language practices. A higher layer wins when rules conflict unless a lower layer represents a mandatory platform or engine constraint.

---

# Part 1 · Collaboration contract

> This part defines how the AI and human work together. It is independent of the technology stack and has the highest priority.

## 1.1 Collaboration discipline

1. **Avoid over-design.** Use the smallest complexity that satisfies current requirements. Do not add unused interfaces, unneeded patterns, or speculative extension points unless the user explicitly requests extensibility.
2. **Resolve material ambiguity.** Ask when an unresolved choice changes business scope. Within authorized scope, use the simplest established technical approach and state significant assumptions; do not repeatedly confirm settled decisions or invent speculative mechanisms.
3. **Work in small steps.** Keep one change focused on one objective. Do not mix opportunistic refactoring into a bug fix or add behavior during a refactor.
4. **Prefer consistency over personal improvement.** Existing naming, directory structure, and established patterns are the project standard. Do not replace them merely because another approach appears more elegant.
5. **Disclose uncertainty honestly.** Mark uncertain APIs, version differences, and platform behavior as needing verification. Never invent an answer.
6. **A rejected decision stays rejected.** Do not reintroduce a design or code approach the user rejected in a slightly different form.
7. **Do not expand scope without approval.** Change only what the user and current Feature require. Report unrelated problems and let the user decide whether to address them.

## 1.2 Workflow constraints

- Every Feature implementation must use the complete `execute-next-feature` workflow. Do not skip preflight, automated verification, automated acceptance, fresh-context review, or completion evidence.
- An AI must not mark a Feature `done` without criterion-level passing automated evidence (or explicit user verification of inherently non-automatable judgment), applicable static checks and independent review. Only explicitly approved non-core criteria may be deferred; unverified core behavior blocks completion.
- A Feature that changes Yaya Loop workflow rules follows the committed rules that existed when it started. Newly committed rules govern the next Feature and do not retroactively alter the current Feature's gates.
- The AI may make workflow-compliant commits on a branch other than `main` or `master`. Push, merge, reset, history rewriting, and other high-risk operations require explicit human authorization or remain prohibited by the workflow.
- Every placeholder must use the `_placeholder_` prefix and be recorded in the Feature notes.
- Do not start another Feature while the worktree contains unresolved changes.

The Stage 0 exit report—with verbatim relevant rules and line-number citations—and the Stage 6 independent fresh-context code-smell scan are mandatory gates. The completion commit must contain the current Feature ID and this complete evidence format with `must_fix: 0`, or the Hook must block completion:

```text
Code smell scan: pass (feature: F0XX, must_fix: 0, suggest: <N>, acceptable: <M>)
```

## 1.3 Reporting requirements

Every implementation delivery must include:

1. **Change summary:** what changed and why, in one clear sentence.
2. **Impact:** affected files and modules, with behavioral changes called out explicitly.
3. **Intentionally omitted work:** anything the user might reasonably expect but that is outside the approved scope.
4. **Verification guidance:** automated commands and concrete manual checks.

## 1.4 Deviating from these rules

A deviation is allowed only when:

- the user explicitly requests a different approach
- established project style conflicts with a rule and migration cost is disproportionate
- a mandatory platform or engine convention conflicts with a general preference

The AI must identify the rule and reason, for example: `This implementation deviates from Coding Rules section X because Y.`

---


## 1.5 Documentation-only verification

Documentation-only changes alter prose, formatting, examples or their checks without changing implementation, API contracts, database schema, runtime configuration or dependencies. Check affected structure, links, examples and contract consistency. Run relevant documentation checks when needed; do not run unrelated business suites, project-wide static checks or services for wording-only work. Classify by impact, not extension. Independent review still applies.

## 1.6 Authorized batches and verification

A batch is the scope the user already authorized for continuous delivery; a single Feature is one batch. Do not expand it to delay tests. Each implementation Feature needs focused criterion and affected-boundary tests, applicable static checks, and independent review. Run the configured `test_cmd` once on the final implementation baseline at batch end, including review fixes. Record baseline, commands and actual results separately from per-Feature acceptance. Only explicit user direction can defer the full suite; preserve its scope, instruction and catch-up timing in Progress and Feature notes across handoffs. Never describe scheduled or deferred verification as passed. Documentation-only batches use section 1.5. A mixed batch still owes its final implementation regression even if its last Feature changes only documentation; preserve and execute that pending run unless explicitly deferred.

## 1.7 Document responsibilities and update boundaries

| Document | Responsibility | Update trigger |
| --- | --- | --- |
| `docs/function-list.md` | Upstream target business capabilities; not implementation status or blanket authorization | Authorized capability additions, removals or scope changes |
| Product overview and modules | Roles, behavior, business rules and observable acceptance | Authorized business meaning changes |
| `docs/design/README.md` and topic documents | Current significant mechanisms, boundaries, constraints and tradeoffs | A meaningful design changes |
| Coding Rules | Stable collaboration, architecture and coding principles | A lasting rule changes |
| Existing API and database documentation | Complete contracts and schema definitions | Contract or schema changes |
| Decision records, when present | Significant choices, rationale and supersession | A decision merits long-term traceability |
| Feature and Progress | Implementation plan, evidence and pending work | Planning or execution changes |

Product data models describe business objects and relationships, not SQL tables, routes or classes. Keep observable constraints such as precision, ordering and duplicate-operation outcomes in Product; put their implementation mechanisms in design. Organize design by stable topic, not by commit; do not duplicate full API contracts or explain every function. Routine local choices need no design document. Read existing design when present; create it only when significant mechanisms need documentation.

Capability-scope changes update docs/function-list.md before Product; changes only to existing interactions, rules or boundaries update Product directly before synchronizing Features. Authorized technical tasks may source design or rules and use technical acceptance criteria without inventing Product behavior. Moving existing technical text out of Product with unchanged meaning is editorial: preserve references and Feature history, create no business Feature, and do not regenerate the plan merely because the diff is large. Existing plans always use incremental synchronization unless the user explicitly requests replacement. Do not infer new product scope from current code or technical design.

---

## Capability inventory before Product

The workflow is **capability inventory -> Product elaboration -> incremental Feature planning -> implementation and acceptance**.

- `docs/function-list.md` groups target business capabilities. It is upstream input, not detailed acceptance, technical design, implementation status or blanket authorization.
- Product remains the detailed business contract for implementation and acceptance. Feature and Progress remain the only execution-status records.
- Read the inventory before the Product overview when it exists. Load only relevant Product modules and Feature details. Elaborate and plan only the currently authorized scope.
- Add, remove or change capability scope in the inventory before updating Product; changes only to existing interactions, rules or boundaries update Product directly. Do not infer new scope from implementation.
- Resolve conflicts between the inventory and accepted Product explicitly; never silently let a broad item override detailed behavior. Reference the relevant inventory group in newly elaborated Product; business Feature sources still point to concrete Product clauses.
- For a new project, render `methodology/templates/function-list.md.tmpl` in `document_language` from confirmed intent before Product. Elicitors return drafts; the standardizer owns durable writes.
- For an existing project without an inventory, preserve Product and completed history. During authorized adoption or a capability-scope change, create a scoped inventory from confirmed intent; mark it as partial when appropriate. Its absence does not block already-planned execution or authorize whole-plan regeneration.


# Part 2 · General design and architecture

> These principles are independent of language and engine.

## 2.1 Preferred pattern: Command

> **Prefer a command object for logic that represents doing one thing.** This is one of the methodology's primary organization rules.

### 2.1.1 Core idea

An action often moves from inputs through several intermediate results to one output. A command object makes that process explicit and inspectable.

### 2.1.2 Standard shape

- Use an executor-noun class name such as `RocketMaker`, `DamageCalculator`, or `RenderJobSubmitter`, rather than a verb-first name such as `SubmitRenderJob`. Keep one business-command class per file.
- Accept inputs in the constructor and store them as instance state.
- Declare intermediate values in the constructor with empty or default values so the complete process state is visible in one place.
- Give each intermediate step a small method that computes one value or performs one focused action.
- Expose `do()` as the public entry point for new business commands, consistently across frontend and backend. Preserve a justified existing convention rather than mixing names or renaming without migration authorization. It should read as the table of contents for the operation.
- Other methods generally need no parameters because their inputs are constructor state or earlier intermediate results.

### 2.1.3 Stack-independent example

```text
class RocketMaker:
    def __init__(self, blueprint, materials):
        # Inputs
        self.blueprint = blueprint
        self.materials = materials

        # Intermediate results
        self.validated_materials = None
        self.assembled_parts = None
        self.fuel_loaded = None

        # Output
        self.rocket = None

    def do(self):
        self._validate_materials()
        self._assemble_parts()
        self._load_fuel()
        self._finalize()
        return self.rocket

    def _validate_materials(self): ...
    def _assemble_parts(self): ...
    def _load_fuel(self): ...
    def _finalize(self): ...
```

### 2.1.4 Why this pattern is preferred

- The class name documents the action.
- The public method exposes the complete sequence without forcing readers to search through the file.
- Small steps remain readable, testable, and replaceable.
- Constructor state makes all intermediate values visible.
- A command naturally supports undo, replay, recording, and AI-controlled execution when those behaviors are actually required.

### 2.1.5 When not to use it

- a trivial pure calculation such as `max(a, b)`
- a stateless utility with no intermediate values
- a codebase with a different established convention whose replacement cost is disproportionate

## 2.2 Core architecture principles

- **Separate data from presentation.** Use observers or an event bus so the data layer does not know the presentation layer. Presentation subscribes to state and acts as a projection; core data should run without the UI.
- **Use an explicit state machine for meaningful state transitions.** An object with three or more states and transition rules should not represent them as scattered booleans or unrelated conditionals.
- **Keep three logical layers.** Data and rules sit below orchestration and control, which sit below presentation and input. Higher layers call lower layers; lower layers report through events rather than reverse dependencies.
- **Prefer composition over inheritance.** Build behavior from focused components instead of a large all-purpose base-class hierarchy.
- **Drive adjustable behavior from data.** Levels, skill values, and entity parameters belong in configuration or data when changing them should not require code changes.
- **Keep core rules pure.** Decisions, calculations, scoring, and similar domain rules should be callable and testable without an engine or UI.
- **Pass dependencies explicitly.** Constructor or function parameters make dependencies visible and replaceable in tests.
- **Keep runtime state serializable.** Core state should be representable as plain data for saves, replay, or remote debugging.

## 2.3 Pattern guide

The AI should recognize these situations and proactively apply the preferred pattern without asking for confirmation each time, unless project conventions or current requirements indicate otherwise.

| Situation | Preferred pattern |
| --- | --- |
| An action transforms inputs into an output | Command |
| Several systems react to one event | Observer or event bus |
| A character or UI flow has multiple transitions | State machine |
| User actions need undo, replay, recording, or AI control | Command |
| Objects are created and destroyed at high frequency | Object pool |
| Several systems need one global service | Service locator rather than an unstructured singleton |
| An entity combines independent capabilities | Components; use ECS only when its added complexity is justified |
| Presentation mirrors data | Observer plus immutable snapshots |
| Cross-module communication chains become too long | Event bus, used sparingly because pervasive events weaken type visibility |

## 2.4 Anti-patterns

- **God Object:** one manager accumulates unrelated systems and responsibilities.
- **Business logic in UI callbacks:** button handlers directly mutate domain rules that cannot be tested without the UI.
- **Raw singletons everywhere:** global access hides dependencies and makes tests difficult.
- **Scattered state:** many booleans replace an explicit state model.
- **Premature abstraction:** an interface or extension point exists only for an imagined future implementation.
- **Magic values in logic:** thresholds and tunable values are embedded instead of named or configured.
- **Long procedural action functions:** a large `process_xxx` function obscures an operation that should be represented as a command.

## 2.5 General code organization

1. Organize frontend and domain code by feature. Backend services default to top-level `views/`, `logic/`, and `models/` responsibility boundaries, with domain submodules as needed. This platform-specific layout is compatible with the general layered design; preserve a justified existing architecture rather than forcing a directory-only migration.
2. Keep one core concept per file. Consider splitting a file that grows beyond roughly 300 lines.
3. Keep entry points limited to assembly, dependency injection, and startup.
4. Centralize adjustable configuration under a focused config or data area.
5. Do not create miscellaneous dumping grounds such as `utils.py` or `helpers.ts`; name utilities by domain or responsibility.

## 2.6 Error handling

- Distinguish expected failures from exceptional failures. A temporarily unavailable user action may be ignored or explained; corrupted persistent data should produce an explicit error and diagnostic record.
- Never swallow an exception silently. Log it and explain why continuation is safe when it is intentionally tolerated.
- Provide a recognizable fallback resource or an actionable error when an image, audio file, or configuration fails to load.
- Use assertions during development to protect invariants that should never be violated.

## 2.7 Performance defaults

- Measure before optimizing. Do not optimize from intuition alone.
- Use object pools only for genuinely high-frequency allocation and destruction.
- Do not sacrifice readability unless measurement identifies the code as a meaningful hotspot.
- Follow Layer 3 for engine-specific performance behavior.

---

# Part 3 · Engine or platform practices

> Engines and platforms have different lifecycles, scene or node systems, resource behavior, and debugging tools. This layer imports project-specific guidance.

## 3.1 Current engine or platform

web-frontend (Vite + React 18 + TypeScript)

Follow: @docs/coding-rules/engine-rules.md

## 3.2 Cross-engine considerations

Prefer a suitable engine capability over reimplementing it. For example, use an engine's supported pathfinding before writing another A* implementation unless Product or measured constraints require otherwise.

### Real-time loops and frames, when applicable

- Update deterministic physics and simulation at a fixed timestep; use interpolation for smooth variable-rate rendering. Turn-based projects may ignore this rule.
- Pass delta time explicitly to `update(dt)` rather than reading global time inside domain logic.
- Pause simulation logic without unnecessarily freezing UI transitions or presentation feedback.
- Keep disk I/O, network work, and heavy allocation out of update-loop hot paths.

### Saves and reproducibility

- Include a save-data `version` from the first format so later migrations are possible.
- Inject a random-number generator where randomness is needed instead of calling global randomness directly. This enables deterministic tests, replay, and recording.

---

# Part 4 · Programming-language practices

> One engine may support several languages. This layer imports language-specific rules.

## 4.1 Current language

TypeScript 5.x

Follow: @docs/coding-rules/language-rules.md

## 4.2 Cross-language naming and readability

- Name by intent rather than type: `enemies`, not `enemyList`; `isAlive`, not `aliveFlag`.
- Use one term for one concept. Do not alternate among `tile`, `cell`, and `block` unless each has a distinct domain meaning.
- Prefix booleans consistently with `is_`, `has_`, `can_`, or `should_` as appropriate to the language.
- Use verb phrases for functions, such as `spawn_enemy` and `apply_damage`.
- Use executor-noun command class names such as `RocketMaker`, `DamageCalculator`, and `RenderJobSubmitter`; use verb phrases for ordinary functions.
- Avoid abbreviations except established domain terms such as `pos`, `vel`, `hp`, and `fps`.
- Comments should explain why, not restate what the code says.

## 4.3 Cross-language testability

- Keep core rules pure so they can be called and asserted without an engine or UI.
- Pass dependencies as parameters rather than hiding replaceable dependencies behind module-level access.
- Add at least a focused test set for core rules, even if the first set contains only a few cases.
- After modifying a core rule, proactively run or recommend the relevant tests.
