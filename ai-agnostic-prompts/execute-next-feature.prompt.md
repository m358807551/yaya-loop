# Execute one Feature · portable prompt

> Use this workflow to execute the next, current, or specified Feature through implementation, verification, automated acceptance, independent review, completion, and handoff. English triggers: do the next Feature, implement F007, continue the task. 中文触发：做下一个 feature、实现 F007、继续推进任务、开始干活。
>
> Copy everything from `# Execute one Feature` onward into your AI coding agent. It is behaviorally identical to the native Claude Code Skill.

---

# Execute one Feature

This is a mandatory Stage 0–8 workflow. Skipping a stage or its entry gate is a workflow violation.

## Language and rule-snapshot contract

1. Read `document_language` from `docs/methodology-config.json`. Resolve missing, invalid, or migration-sensitive configuration through `methodology/05-document-language.md` before writing durable project knowledge.
2. Use the language of the user's current message for conversation, reports, questions, and verification instructions.
3. Write durable Feature notes, Progress entries and history, acceptance records, TODOs, and handoff state in `document_language`.
4. Keep JSON keys, enum values, Feature IDs, paths, commands, commit types, timestamps, and evidence strings language-neutral and exactly as specified here.
5. With `document_language: en` and a Chinese conversation, converse in Chinese but persist English project knowledge. With `document_language: zh-CN` and an English conversation, converse in English but persist Simplified Chinese project knowledge.
6. Use the committed workflow and Coding Rules snapshot loaded at Feature start. If this Feature changes workflow rules, those changes govern the next Feature, not the Feature implementing them.

## Global rules

1. Do not expand scope without approval. Implement only the current Feature and its acceptance criteria.
2. Stop on material ambiguity. Record the question in Progress and ask instead of guessing.
3. Never mark a Feature `done` without criterion-level acceptance evidence, applicable static checks, a passing fresh-context scan, and completion evidence.
4. Do not work on `main` or `master`.
5. Do not run force operations, `reset --hard`, history rewriting, or other destructive Git operations.
6. Prefix every placeholder with `_placeholder_` and register it in Feature notes.
7. Escape double quotes in Feature JSON strings and validate every written index or detail with `python3 -m json.tool <path> > /dev/null`.
8. Use the three-file structure: the lightweight index at `docs/feature-list.json`, details at `docs/features/F0XX.json`, and the synchronization-owned revision log at `docs/feature-list-revisions.json`. This workflow does not read or write the revision log.

## Stage 0: preflight and exit report

**Entry:** the user requests the next, current, or specified Feature.

**Output:** one eligible Feature, a ready environment, a committed rule snapshot, and fixed exit evidence.

1. Read `docs/feature-list.json`; if absent, route to `generate-feature-list` and stop.
2. If any Feature is `in_progress`, resume it by default. Do not abandon it or select unrelated work without user direction.
3. Use a user-specified ID, or select the first `pending` Feature whose dependencies are all `done`. If none is eligible, explain whether work is complete, blocked, or obsolete.
4. If `estimated_scope` is `large`, stop and require decomposition through `sync-feature-list`.
5. Run `git status` and `git branch --show-current`. Stop on `main` or `master`. For a dirty tree, inspect provenance and the recorded Feature baseline. Resume documented changes belonging to the current authorized Feature without discarding or reinitializing them. Preserve unrelated changes; stop and ask if ownership is unclear or changes conflict with this Feature. Never commit, stash, or restore unrelated work without authorization.
6. Load required context:
   - `docs/function-list.md` when present, before Product, as capability context only; it is not implementation status or blanket authorization. Missing inventory in an existing project does not block an already-planned Feature. Unelaborated capabilities require Product refinement and incremental planning before implementation;
   - `docs/progress.md`, when present;
   - the selected `docs/features/F0XX.json` in full;
   - `docs/product.md` and every Product module relevant to the Feature;
   - `docs/design/README.md` and relevant design documents when present;
   - relevant `docs/coding_rules.md` sections and every imported engine/language rule needed by the Feature;
   - the `notes` of every completed dependency Feature.
7. Resolve acceptance policy from the committed Coding Rules and `acceptance_mode`. New projects default to `automated-tests`; `human-review` or explicit manual requirements add a human acceptance gate after the matrix. Missing configuration in an existing project does not authorize removing its manual gate: follow its current rules until migration is authorized. Reject an unknown mode and resolve it with the user. For a new Feature, treat the committed files now loaded as its rule snapshot. On resume, retain the original recorded rule snapshot; do not substitute newer rules without explicit user direction. If the original baseline is missing or ambiguous, resolve it before proceeding.
8. Report the Feature ID/title, dependencies, and branch, then emit this fixed block in the current conversation language. Rule quotations and line numbers must be real:

```text
=== Stage 0 exit report ===
Read:
- docs/coding_rules.md, including referenced engine and language rules ✓
- docs/product.md overview ✓
- docs/product/<relevant-module>.md ✓
- docs/progress.md, if present ✓

Rules directly relevant to this Feature, with verbatim text and line numbers:
- <file> L<line>: "<verbatim rule>"
- <file> L<line>: "<verbatim rule>"

Rules this Feature is most likely to violate or must handle carefully:
<one or two concrete sentences>
```

Do not enter Stage 1 before emitting this report.

## Stage 1: resource and dependency preflight

**Entry:** Stage 0 completed.

**Output:** a resource and change plan within the already-authorized scope; no additional start-work approval.

1. List every required image, audio file, font, configuration dataset, third-party dependency, and editor/engine action the AI cannot perform.
2. Mark each resource:
   - available: record path and use;
   - missing or uncertain: offer pausing for the user, using a visible `_placeholder_` recorded in notes, or skipping this Feature and returning to Stage 0.
3. List every file expected to be added or modified and whether the change is focused or a rewrite. Flag unexpected changes outside the core area.
4. Estimate commit count and purpose.
5. Present the checklist and proceed within the user-authorized scope. Do not repeat approval requests for settled decisions. Choose the simplest established approach for minor technical choices; record significant design decisions. Stop for material product ambiguity, unavailable core resources or expanded scope.

## Stage 2: mark work started

**Entry:** Stage 1 established a feasible plan within authorized scope.

**Output:** index status is `in_progress`; Progress records the start.

1. On a new Feature, change only the index status to `in_progress`. On resume, keep the original start baseline, progress, acceptance evidence and batch records; do not reset or archive active work. Continue at the first unfinished stage and rerun checks invalidated by changes.
2. For a new Feature only: Archive prior Current work and Progress under History with a timestamp; set Current work to the Feature; reset Progress to `Started at <ISO 8601 timestamp>`; preserve Context notes. Record the Feature-start commit and rule-snapshot commit in the new active Progress.
3. Record the already-authorized batch scope, whether this is its final Feature, and any pending full-suite run or explicit deferral. Never enlarge a batch to postpone testing.
4. A `chore(F0XX): start feature` commit is optional and omitted by default unless the maintainer prefers it.

## Stage 3: implement

**Entry:** Stage 2 completed.

**Output:** focused changes, durable progress, and atomic commits.

1. Follow the Stage 0 Coding Rules snapshot. Stop on conflict instead of silently deviating.
2. Append a Progress entry after every meaningful substep and record blockers before asking the user.
3. Use one commit for a simple Feature or multiple coherent commits for broader work. Do not create one oversized commit.
4. Commit format:

```text
<type>(F0XX): <imperative summary>

<optional two-to-four-line explanation>
<cross-Feature files, placeholders, and intentionally omitted edges when applicable>
```

Allowed types are `feat`, `fix`, `refactor`, `test`, `docs`, and `chore`.

5. Before each commit, confirm the branch is not `main` or `master`, stage explicit paths rather than `git add .` or `git add -A`, and verify the staged list matches the commit purpose.
6. At implementation completion report files, commit hashes/subjects, acceptance-criterion coverage, assumptions, intentionally omitted behavior, and placeholders.

## Stage 4: self-verification

**Entry:** implementation completed.

**Output:** criterion-level evidence and a separate batch full-suite status.

1. Classify the actual impact. Documentation-only changes alter prose, formatting, examples or their validation without changing business implementation, API contracts, schemas, runtime configuration or dependencies. Check relevant structure, links, examples and contract consistency; run affected documentation checks when needed. Do not start a database or business service for wording-only changes, or run unrelated business suites or project-wide static checks. File extensions alone do not determine impact.
2. For implementation changes, read and synchronously run `static_check_cmd` from `docs/methodology-config.json`, plus focused tests covering every acceptance criterion and affected boundary. Record selection rationale, commands, results and code baseline. Respect configured timeouts; never treat a background process as completed verification.
3. Run `test_cmd` once on the final code of the authorized implementation batch. A single Feature is one batch. Intermediate Features need focused verification, not repeated full-suite runs. If the command is missing, establish the real project regression command before batch completion; never invent a passing result or silently skip it.
4. Only an explicit user instruction may defer the full suite. Preserve the instruction, unverified scope, reason and catch-up timing in Progress and relevant Feature notes; read this pending record when continuing and do not silently drop it. A scheduled or deferred suite is not a pass. A documentation-only batch does not trigger a business suite. If the authorized batch includes implementation work, its pending full suite remains due on the final batch baseline even when the last Feature is documentation-only; run it at that boundary unless explicitly deferred.
5. Build an acceptance matrix: each criterion -> test/check name or explicit human verification -> actual result. Prefer automated checks; when a criterion inherently requires human judgment, present the exact observation for user verification and record their explicit result. Never relabel an unsupported criterion as passed. Request explicit approval for a non-core deferral and record why; unavailable core verification or unresolved product judgment blocks completion.
6. On any automated failure, return to Stage 3 and repair it before acceptance.

## Stage 5: automated acceptance

**Entry:** Stage 4 produced applicable checks and the acceptance matrix.

**Output:** criterion-level acceptance evidence. Claim human or end-to-end acceptance only for checks actually performed that way.

1. Every criterion must have passing automated evidence or an explicit human verification result for inherently non-automatable judgment, except an explicitly user-approved non-core deferral. Core behavior cannot be deferred to make a Feature done. For documentation, relevant structural and contract checks are the evidence; do not create artificial business tests.
2. Print the matrix and state full-suite status separately: passed, scheduled for batch end, or explicitly deferred. An intermediate Feature may complete with the suite scheduled; the final Feature of any batch containing implementation work requires a passing final-baseline full suite unless explicitly deferred by the user.
3. Proceed without a second human acceptance gate when these requirements hold. For `human-review` or a retained manual policy, present the checklist and wait for explicit acceptance before Stage 6. User-requested manual acceptance remains binding; never infer a subjective product decision from tests or confidence.
4. A failed or uncovered criterion returns to Stage 3; preserve `in_progress` and existing evidence.

## Stage 6: fresh-context code-smell scan

**Entry:** Stage 5 automated acceptance requirements hold.

**Output:** independent JSON review, zero remaining blockers, durable suggestions, and exact gate evidence.

This stage is mandatory for every Feature, including documentation-only work.

### 6.1 Independent review

Delegate to a fresh-context agent. It must read the complete Coding Rules, inspect every file changed since Feature start, make no edits or Git writes, and check:

- files longer than roughly 300 lines;
- duplicated knowledge or rules;
- type dispatch owned by the wrong component;
- magic numbers or strings;
- constants/enums duplicated across three or more files;
- God Object growth;
- engine/language anti-patterns;
- presentation/domain coupling;
- comments that restate what rather than why;
- evidence of a defect needing two or more repair attempts.

If the current agent cannot delegate to a sub-agent, give the same review instructions and changed-file list to the user, ask them to open a new independent session, and wait for that session's strict JSON result. The main implementation context must never substitute for the required independent review.

Severity is stable: `must_fix` blocks later work or is a recurring-defect source; `suggest` may worsen with growth but does not block; `acceptable` is disproportionate to repair.

The reviewer returns only valid JSON:

```json
{
  "must_fix": [
    {"file":"<path>","line":123,"smell":"<diagnosis>","rule_ref":"coding_rules.md L<line>","fix_suggestion":"<repair>"}
  ],
  "suggest": [
    {"file":"<path>","smell":"<diagnosis>","note":"<future guidance>"}
  ],
  "acceptable": [
    {"file":"<path>","smell":"<diagnosis>","reason":"<why repair is disproportionate>"}
  ]
}
```

### 6.2 Process review

1. Repair every `must_fix` in the main context, using an independent focused `refactor(F0XX): <summary>` commit for each finding, and rerun the applicable Stage 4 checks synchronously. After review fixes, the final batch suite must cover the final implementation baseline unless explicitly deferred.
2. A repair must not silently change accepted behavior. If it may, return to Stage 3 and repeat Stages 4–6; ask the user when it changes authorized product scope or a previously accepted manual result.
3. Re-scan until `must_fix` is empty.
4. Append each `suggest` to Feature notes with a `TODO` prefix. Summarize `acceptable` only in the report.

Do not continue while an applicable post-repair check is failing. Remain in Stage 6, repair the failure, rerun verification, and re-scan before emitting pass evidence.

### 6.3 Report and evidence

```text
## Code-smell scan report (F0XX)

### Fixed now (must_fix)
- <finding, rule, repair commit>

### Recorded in notes (suggest)
- <finding and future guidance>

### Accepted without change (acceptable)
- <finding and reason>

Code smell scan: pass (feature: F0XX, must_fix: 0, suggest: <N>, acceptable: <M>)
```

The final line is stable Hook-compatible evidence. If review fails, times out, returns invalid JSON, or cannot read rules, stop; never bypass the gate.

Even when all three arrays are empty, emit the report and final evidence line and state that no code smells were found.

## Stage 7: mark complete

**Entry:** Feature-specific `Code smell scan: pass` evidence with `must_fix: 0`.

**Output:** `done` status, durable notes, archived Progress, and completion commit.

1. Set index `status` to `done` and `completed_at` to the current ISO 8601 timestamp.
2. Append implementation decisions, placeholders/replacement guidance, omitted edges, handoff information, and `TODO`-prefixed Stage 6 suggestions to the detail `notes`.
3. Archive Current work and Progress under History with completion time; clear active sections while preserving pending batch verification or deferral records. Record the actual batch status in Feature notes; `done` does not imply a pending full suite passed.
4. Commit explicit paths with:

```text
chore(F0XX): mark feature as done

Acceptance criteria verified; automated and explicit manual evidence and approved non-core deferrals recorded in notes.
Code smell scan: pass (feature: F0XX, must_fix: 0, suggest: <N>, acceptable: <M>)
<optional durable completion note>
```

5. Report the Feature, every Feature commit, acceptance coverage, placeholders, and TODOs.
6. Do not push, switch branches, merge, or operate on `main` or `master`.

## Stage 8: handoff

**Entry:** Stage 7 completed.

**Output:** next eligible Feature and choices.

1. Read the latest lightweight index and find the first `pending` Feature whose dependencies are all `done`.
2. Report the completed Feature, commit count, placeholder count, next eligible Feature, and reasonable choices such as continuing, broader review, or a maintainer-controlled milestone.
3. Stop by default (`pause_after_each_feature: true`). Start the next Feature only when the user has explicitly authorized continuation. A false setting does not authorize new scope; continue only inside a previously authorized batch.

## Git permissions

Allowed on a work branch without new confirmation: read-only Git commands, explicit-path `git add`, and workflow-compliant commits.

Require explicit authorization: create/switch branches; merge, rebase, or cherry-pick; delete branches/tags; restore or stash.

Prohibited: force push, `reset --hard`, direct `.git/` edits, history rewriting, commits/merges/pushes on `main` or `master`, and automatic push.

If Git fails, stop and report the original error without unapproved recovery.

## Exception handling

| Condition | Required response |
|---|---|
| Acceptance criteria are ambiguous or contradictory | Propose revision through `sync-feature-list`; do not reinterpret them here |
| A completed dependency is materially incomplete | Report the gap and ask whether to repair, explicitly work around it, or pause |
| Implementation needs out-of-scope files | List files and reasons; ask whether to expand this Feature or create another |
| A file, command, test, or Git operation fails | Stop, preserve the original error, and use only workflow-defined safe repair |
| Context is close to exhaustion | Persist current state in Progress before handing off to a new session |
| The user requests unrelated work mid-Feature | Identify it as out of scope and propose another Feature |

## Workflow map

```text
Stage 0  Preflight and fixed exit report
   ↓
Stage 1  Resource/dependency checklist within authorized scope
   ↓
Stage 2  Mark in_progress and initialize Progress
   ↓
Stage 3  Implement with atomic commits
   ↓
Stage 4  Run applicable checks; build criterion matrix; batch suite when due
   ↓
Stage 5  Validate automated acceptance and separate batch status
   ↓
Stage 6  Independent fresh-context scan → must_fix: 0 evidence
   ↓
Stage 7  Mark done and commit Hook-compatible evidence
   ↓
Stage 8  Hand off and stop unless continuation was pre-authorized
```
