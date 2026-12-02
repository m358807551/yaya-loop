# 07 · Product, design and planning boundaries

Product is the source of business intent. Design documents explain significant technical mechanisms and constraints; they never authorize additional business scope. Coding Rules hold stable principles; existing API/database documents hold complete contracts and schemas. Feature and Progress record implementation and evidence.

The full project contract is in [Coding Rules sections 1.5–1.7](./templates/coding_rules.md.tmpl). Use `docs/design/README.md` as an index when significant designs need documenting. Keep design organized by stable topic, avoid duplicate contracts, and do not require a document for every local implementation choice.

Capability-scope changes update the inventory before Product; existing behavior changes update Product before Features. Authorized technical work may reference design or rules and must have observable technical acceptance. A Product module's data-model section describes business objects and relationships, not storage schema. Pure editorial relocation changes neither business meaning nor implementation, creates no business Feature and preserves historical references.

For existing Feature plans, use incremental synchronization for new modules, refactors and editorial reorganization. Generate only when no plan exists or the user explicitly requests replacement. Large editorial diffs do not authorize plan regeneration. Existing projects need not create empty design files or rewrite completed Features to adopt this contract.

## Capability inventory before Product

The workflow is **capability inventory -> Product elaboration -> incremental Feature planning -> implementation and acceptance**.

- `docs/function-list.md` groups target business capabilities. It is upstream input, not detailed acceptance, technical design, implementation status or blanket authorization.
- Product remains the detailed business contract for implementation and acceptance. Feature and Progress remain the only execution-status records.
- Read the inventory before the Product overview when it exists. Load only relevant Product modules and Feature details. Elaborate and plan only the currently authorized scope.
- Add, remove or change capability scope in the inventory before updating Product; changes only to existing interactions, rules or boundaries update Product directly. Do not infer new scope from implementation.
- Resolve conflicts between the inventory and accepted Product explicitly; never silently let a broad item override detailed behavior. Reference the relevant inventory group in newly elaborated Product; business Feature sources still point to concrete Product clauses.
- For a new project, render `methodology/templates/function-list.md.tmpl` in `document_language` from confirmed intent before Product. Elicitors return drafts; the standardizer owns durable writes.
- For an existing project without an inventory, preserve Product and completed history. During authorized adoption or a capability-scope change, create a scoped inventory from confirmed intent; mark it as partial when appropriate. Its absence does not block already-planned execution or authorize whole-plan regeneration.
