# Archive forensics and deduplication

| Archive/path (! = nesting) | SHA-256 | Namespace inferred from archive name | Members | JSON | HTML | Assets | Duplicates |
|---|---|---|---|---|---|---|---|
| C:\Users\lasheb\Downloads\Outils pour le Français CM1 (2019)-adapted-exercises.zip | 2d1591821ebe1f8c2824123a592e571138593958effad7e605ab8763d1712ec7 | CM1_2019 | 38 | 36 | 0 | 0 | CM1 records duplicate other CM1 archive |
| C:\Users\lasheb\Downloads\Outils pour le Français CM1 (2019)-adapted-exercises.zip!Fantastic exercises-adapted-exercises.zip | 8739c76e681f900923b900c9df0ef75cf421d39cabb54650c4b9ad19b6a76d85 | Fantastic | 0 | 0 | 0 | 0 | Same SHA-256 as supplied Fantastic ZIP |
| C:\Users\lasheb\Downloads\Outils pour le Français CM1 (2019)-adapted-exercises.zip!Outils pour le français CE2 2019-adapted-exercises.zip | 1b998e665fd7fe642e950295f2676fc6d67d9f1f4ed999357c08565d57e7e6bd | CE2_2019 | 242 | 242 | 0 | 0 | Same SHA-256 as supplied CE2 ZIP |
| C:\Users\lasheb\Downloads\Outils pour le Français CM1 (2019)-adapted-exercises (1).zip | 6fc52cad5db8d16041e1d7ab15af4f76e0f4f8cc08cfb570f15b7429d8ff181a | CM1_2019 | 36 | 36 | 0 | 0 | CM1 records duplicate other CM1 archive |
| C:\Users\lasheb\Downloads\Outils pour le français CE2 2019-adapted-exercises.zip | 1b998e665fd7fe642e950295f2676fc6d67d9f1f4ed999357c08565d57e7e6bd | CE2_2019 | 242 | 242 | 0 | 0 | Nested copy also supplied |
| C:\Users\lasheb\Downloads\Fantastic exercises-adapted-exercises.zip | 8739c76e681f900923b900c9df0ef75cf421d39cabb54650c4b9ad19b6a76d85 | Fantastic | 0 | 0 | 0 | 0 | Nested copy also supplied |

All four supplied ZIPs were inspected. The CM1 container has 38 direct members: 36 JSONs plus CE2 and Fantastic ZIPs. Those nested ZIPs are byte-identical to the separately supplied CE2/Fantastic archives. The second CM1 ZIP has the same 36 JSON contents without those nested containers. Fantastic is a structurally valid empty ZIP (22 bytes), not evidence that all attempts failed or that the platform has no adaptations.

Across recursive inspection there are **556 JSON member occurrences**, **278 distinct binary JSON hashes**, **278 canonical-content hashes**, and **278 namespace/content observations**. There are only **277 namespace/filename identities**: CE2 `P52Ex1.json` occurs twice with different contents. Both variants are preserved by member/hash identity. A naive extract-to-directory or `read(name)` would select/overwrite one variant. No contents were extracted to disk. Cross-textbook filenames are never used to deduplicate observations.

ZIPs have no archive comments. Direct compressed/uncompressed sizes, member timestamps and every member digest are in PATTY_ARCHIVE_MANIFEST.csv and audit_results.json. ZIP member timestamps are filesystem/export metadata, not adaptation-generation timestamps. No generator version, authenticated execution log or source-PDF digest is established by the container metadata.

Safety checks precede reads: no absolute/drive/traversal/control-character paths or symbolic links; recursion depth <=3; ancestor-hash loop guard; <=10,000 entries per container; <=32 MiB/member; <=256 MiB cumulative declared decompression; compression ratio <=1000; bounded member reads and CRC checked by complete read. No unsafe member was encountered. Bytes/CRC and duplicate paths were inspected using ZipInfo objects, so duplicate filenames were not collapsed. No embedded file was executed. Nested archives use their own textbook namespace, not their outer CM1 container's identity.

Apparent book identities are CM1 2019 and CE2 2019 from supplied filenames. ISBN/import identity is absent; these names are not substituted for the separately observed Magnard 2025 textbook 2. Asset counts mean standalone image/font members; none exist. There are no HTML members at any level.


Audit performed locally, 16 November 2026. No manuscript/source-repository modification, compilation, rendering, model inference or external data upload. Rights to publish underlying textbook content remain unverified. Machine evidence and reproducible scripts: `analysis/patty_export_audit/`.
