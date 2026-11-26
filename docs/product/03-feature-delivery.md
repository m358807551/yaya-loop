# Feature delivery and quality gates

## Module positioning

This module executes one eligible Feature through bounded implementation, automated verification, automated acceptance, independent code-smell review, completion evidence, and handoff.

## Core flows

1. Select an eligible pending or in-progress Feature and load only the context it requires.
2. Report relevant Coding Rules and inspect resources, dependencies, branch state, and planned changes.
3. Mark the Feature in progress, implement in small commits, and maintain progress notes.
4. Run applicable static checks and focused tests covering every acceptance criterion; run the full suite once at the end of the authorized batch.
5. After explicit automated acceptance, run a fresh-context code-smell scan.
6. Resolve all `must_fix` findings, record non-blocking findings, and commit completion evidence.
7. Hand off the next eligible Feature without starting it automatically.

## State model

```text
pending -> in_progress -> done
   |             |
   |             +-> blocked
   +-> obsolete
done -> obsolete_done
```

An AI cannot move a Feature to `done` without explicit automated acceptance and passing code-smell evidence.

## Acceptance criteria

1. Implementation does not begin on `main` or `master` and does not silently include unrelated changes.
2. Static verification uses the command stored in the methodology configuration.
3. Every acceptance criterion maps to passing automated evidence or explicit human verification for inherently non-automatable judgment. Unverifiable core behavior blocks completion; a non-core deferral needs explicit user approval.
4. Completion is blocked while any code-smell finding remains `must_fix`.
5. The completion commit includes Feature-specific evidence with `must_fix: 0`.
6. The workflow stops after handoff unless the user already authorized continuation within the batch.

## Edge cases

- Changes to Yaya Loop's own workflow rules take effect on the next Feature; the current Feature follows the committed rules that existed when it started.
- Failed or unavailable independent review blocks completion rather than being silently skipped.
- Unresolved dirty worktrees, oversized Features, unavailable core verification, and material ambiguity require a maintainer decision.
- Already-authorized work starts after a resource and change plan without another approval gate. Resume an in-progress Feature by default; never abandon it silently.
- Documentation-only work uses relevant structural, link and contract checks, without unrelated business suites or services.
- Full-suite deferrals require explicit user direction and durable scope, reason and catch-up timing. A done Feature does not imply a pending batch suite passed.

## Change history

- 2026-11-26: Authorized automated delivery, batch verification, document boundaries and history-preserving synchronization.

- 2026-08-26: Added the initial reverse-engineered module definition and the self-modification rule snapshot.
