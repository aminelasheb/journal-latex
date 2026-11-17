# Strict-schema failure accounting

Recomputed directly from authorized ZIP bytes and the actual frozen schema/model:556 member occurrences,278 distinct namespace/canonical-content bodies,225 strict passes,53 failures,278 pinned-model passes. The producing release is unknown; the historical schema is an explicitly chosen comparator, not established as the intended generation schema.

| Exclusive cause group | Bodies | Property occurrences | Version | Overlap |
|---|---:|---|---|---|
| reducedLineSpacing | 42 | 252 | v1 | none with other rows |
| editable | 4 | 42 | v1 | none with other rows |
| align and height together | 6 | 15 each | 5 v1;1 v2 | same6 bodies; disjoint from other rows |
| items_per_page / color_index instead of required itemsPerPage / colorIndex | 1 | 2 extra +2 missing properties | v2 | disjoint from all three display groups |

The three display groups are mutually disjoint:42+4+6=52. The remaining v2 body uses snake_case generator keys where the schema requires camelCase. Both unexpected snake_case properties and both missing camelCase properties belong to the same single body. Therefore42+4+6+1=53, without counting alias symptoms as separate artifacts. All pairwise overlaps and per-body hashes/verdicts are retained in the JSON/CSV; no protected text values are emitted.

The authoritative schema reports53 top-level anyOf errors, one per failing body. Its12500 error-tree nodes include nonmatching version/type alternatives and must not be counted as independent defects. For diagnostics only, unique explicit format/kind constants and the mutually exclusive pages/generated structural alternatives select the applicable branch; full and branch-specialized pass/fail verdicts agree for every body. This yields313 active validation-error nodes and328 offending-key/missing-key occurrences. Cause-group counts count distinct body identities. These are different units.

As an in-memory diagnostic only, removing the four display-property names leaves exactly one strict failure; additionally renaming the two generator keys yields zero residual strict failures. No original export or persisted adaptation is repaired. This counterfactual confirms the residual accounting; it does not demonstrate corrected rendering, semantics or accessibility. Model serialization of the four display names was measured previously, while rendering effects remain unmeasured.

The known two CE2 filename variants remain separate by content identity. Recomputed control-kind incidence is114 bodies with free text,42 multiple choice,80 selection,4 swapping,38 editable text. Their sum278 is coincidental:one body has both free-text and selection nodes and one has no materialized controls (generator case). Counts are per-body presence, not number of widgets; generator descriptors are excluded. Detailed patterns are in strict_schema_failure_causes.json.
