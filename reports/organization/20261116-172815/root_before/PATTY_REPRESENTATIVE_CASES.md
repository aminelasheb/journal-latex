# Deterministic technical case selection

| Namespace | Member | SHA-256 | Format | Configured control nodes | Phases | Explicit statement pages | Selection rationale |
|---|---|---|---|---|---|---|---|
| CE2_2019 | P117Ex10.json | d42ba37f643506d96770305b2f5a8c02fc1d35c040431db34f6a4f2f34dc4e2d | v1 | {'freeTextInput': 1} | 1 | 1 | Simple v1: schema-pass, no flags/images; smallest configured control count |
| CE2_2019 | P46Ex5.json | 77dd7960078cb33091a15c82dee865cf8c281abcbfe5f702ebe427beb4887fbc | v1 | {'selectableInput': 81} | 1 | 1 | Complex v1: maximum configured controls; ties namespace/name/hash |
| CE2_2019 | P29Ex11.json | 6f557c1c402ae603d3b0526cc61ce74c7c827a419fa8a8b7ea4ff5e950917ebb | v2 | {'freeTextInput': 1} | 2 | 2 | First multi-phase v2 |
| CE2_2019 | P23Ex11.json | b50c46b08fd297affbfe0daeabcabbe6cfb1b4ea2fd02a019f177422f734abe0 | v1 | {'freeTextInput': 1} | 1 | 1 | First image-bearing record |
| CE2_2019 | P51Ex9.json | a4c6b3d305a1f2070f85523c3a6c44529797cd145e61095bf5db3a9f4408e163 | v2 | {'selectableInput': 49, 'freeTextInput': 1} | 2 | 1 | First generated-statement v2 |
| CE2_2019 | P18Ex8.json | 2805526fe06b174d6c17e0bb63a44c58a8d2d814990ae2d9624e3c6b16d81b46 | v1 | {} | 1 | 2 | No configured control / empty instruction |
| CE2_2019 | P9Ex3.json | ba26b974fcbb82670518b93349d0cd874b5f975931b9e1f288784826246810a1 | v1 | {'swappableInput': 11} | 1 | 3 | First strict-schema incompatible v1 |
| CE2_2019 | P52Ex1.json | 8cc63fbc5abb751e3dc2b639716b97aba449c2d8aa7c09753555946704adf949 | v1 | {'freeTextInput': 3} | 1 | 1 | Duplicate filename: retain distinct content variant |
| CE2_2019 | P52Ex1.json | 85b2e947f328b7482345d2f8b3f48ff3753408e80e7dd8e15b50c6c23baeea1e | v1 | {'selectableInput': 24} | 1 | 1 | Duplicate filename: retain distinct content variant |

Selection is deterministic as described in each rationale; sorting ties uses namespace, filename and canonical hash. These are illustrative structures, not a statistically representative sample of source books or adaptation quality. Every case has adapted JSON and archive/member identity; none has source-PDF/import linkage, actual class/settings/model provenance, correction/approval history, complete assets or tested standalone HTML. Rights are unresolved for every case. No content or screenshot has been inserted into the manuscript. Source archive locations are recoverable from the manifest by namespace/member/hash; use hash to distinguish P52Ex1 variants.


Audit performed locally, 16 November 2026. No manuscript/source-repository modification, compilation, rendering, model inference or external data upload. Rights to publish underlying textbook content remain unverified. Machine evidence and reproducible scripts: `analysis/patty_export_audit/`.
