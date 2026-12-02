# Product workflow

## Module positioning

This module turns natural-language product intent into durable, structured Product documents that remain the single source of truth for what a project should do.

## Core flows

1. Initialize a Product from a short project description through focused elicitation.
2. Route every later requirement, correction, or product-level bug through the product change workflow.
3. Update the affected Product module before any implementation work begins.
4. Preserve module ownership, dependencies, acceptance criteria, and change history.

## Data and state

- `docs/product.md` stores positioning, users, the core loop, module inventory, and dependencies.
- `docs/product/NN-name.md` stores detailed behavior and acceptance boundaries for one module.
- Product state evolves through explicit changes; source documents are never silently rewritten from implementation guesses.

## Interaction model

The maintainer describes intent in natural language. The agent asks only questions that materially change product behavior, proposes structured drafts, and requests confirmation for destructive or foundational changes.

## Acceptance criteria

1. A new project can turn a short description into a Product overview and module documents.
2. A later product change updates Product documents before changing Features or source code.
3. Product documents describe observable intent and avoid implementation-specific decisions.
4. Each module contains concrete acceptance criteria and explicitly excluded edge cases.
5. A change remains traceable through module history and subsequent Feature synchronization.

Product records business intent, design records significant mechanisms, Coding Rules record stable principles, and API/schema documentation records complete contracts. Moving technical detail out of Product without changing meaning is editorial; purely technical implementation tasks do not require inventing Product changes.

## Edge cases

- Existing projects may require reverse engineering and human correction before their Product is trustworthy.
- Ambiguous requirements must pause for clarification rather than being silently converted into product decisions.
- Product and implementation may temporarily disagree during migration; the discrepancy must be surfaced explicitly.

## Change history

- 2026-11-26: Authorized automated delivery, batch verification, document boundaries and history-preserving synchronization.

- 2026-08-26: Added the initial reverse-engineered module definition.

## Upstream capability inventory

Source: [Product and planning](../function-list.md#product-and-planning).

The workflow is capability inventory -> Product elaboration -> incremental Feature planning -> implementation and acceptance. A grouped docs/function-list.md records business capabilities before detailed Product behavior. It contains neither implementation status nor technical design and never authorizes all listed work. Product remains the detailed implementation and acceptance contract.

Additions, removals or changes to capability scope update the inventory before Product. Changes only to an existing capability's interaction, rules or boundaries update Product directly. Unresolved conflicts between inventory and Product must be surfaced. Existing projects without an inventory retain their accepted Product and history; adoption creates a scoped inventory from confirmed intent without inventing scope or regenerating Features.

Acceptance: initialization, change routing, planning and execution must distinguish inventory from Product and the Feature index; only authorized, elaborated behavior becomes planned work. The inventory follows document_language, and both workflow distributions agree.

- 2026-12-02: Authorized upstream capability intake and scoped adoption.

