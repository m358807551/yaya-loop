# 07 · Product, design and planning boundaries

Product is the source of business intent. Design documents explain significant technical mechanisms and constraints; they never authorize additional business scope. Coding Rules hold stable principles; existing API/database documents hold complete contracts and schemas. Feature and Progress record implementation and evidence.

The full project contract is in [Coding Rules sections 1.5–1.7](./templates/coding_rules.md.tmpl). Use `docs/design/README.md` as an index when significant designs need documenting. Keep design organized by stable topic, avoid duplicate contracts, and do not require a document for every local implementation choice.

Business changes update Product first. Authorized technical work may reference design or rules and must have observable technical acceptance. A Product module's data-model section describes business objects and relationships, not storage schema. Pure editorial relocation changes neither business meaning nor implementation, creates no business Feature and preserves historical references.

For existing Feature plans, use incremental synchronization for new modules, refactors and editorial reorganization. Generate only when no plan exists or the user explicitly requests replacement. Large editorial diffs do not authorize plan regeneration. Existing projects need not create empty design files or rewrite completed Features to adopt this contract.
