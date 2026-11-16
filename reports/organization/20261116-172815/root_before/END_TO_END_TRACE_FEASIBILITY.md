# End-to-end trace feasibility — targeted existing-artifact audit

## Decision

**C — UNAVAILABLE WITHOUT NEW EXECUTION for the complete latest-extraction → Patty adaptation → reviewed HTML demonstration in the accessible local artifacts.** The upstream extraction/classification segment is **B — PARTIAL BUT RECOVERABLE FROM EXISTING ARTIFACTS**, and its file relationships were checked without rerunning inference. The current deployed Patty database/outputs are **D — IMPOSSIBLE TO ASSESS WITH CURRENT ACCESS** in this local investigation. No candidate meets A for the full methodology. This is a scoped finding, not proof that no such trace exists with the authors or service maintainers.

New information relative to the previous manuscript reports: two retained extraction-service job folders contain substantial matched upstream evidence. Earlier wording that no matched *complete* trace was supplied remains accurate; it must not be generalized into an absence of all real processing artifacts. This session changes no manuscript files or prior reports.

## Scope and safeguards

Read the five requested reports first. Inspected the existing results/service job directories, historical result paths in Git, selected Patty tests/fixture producers and export templates/baseline inventory. No full source audit, model execution, browser rendering, database startup, remote request, provider call, integration, new reviewer or literature search. Key files, key-usage database contents and environment credentials were not read. No textbook text, images, prompts, raw model responses or complete research outputs were copied into these reports. Only paths, IDs, structural counts, hashes and non-secret job metadata are retained.

Repository HEADs: extraction `c3bfe81fdc15d9d22d46312f69da03ebf08763cf`; Patty `9bc8e7eaa673d884602ace49f1d1cdd4333c34c8`. Extraction has local modifications/untracked source and deleted working-tree historical outputs; Patty was clean. Git HEAD identifies available history, **not** the exact generating source/configuration of a November service job. Job timestamps and filesystem dates are provenance clues, not immutable execution attestation.

## Candidate 1 — strongest genuine upstream trace

Base directory: `C:\Users\lasheb\Documents\GitHub\extractionPipeline-TxtStyle\service-data\jobs\52f7b350-f1cb-4b71-9c53-cc5030241715`.

- Job `52f7b350-f1cb-4b71-9c53-cc5030241715` records `succeeded`, requested PDF page 7 only, `style_mode=false`, started `2026-11-08T19:57:48.339652+00:00` and finished `2026-11-08T19:59:13.327359+00:00`. These are recorded UTC times, not timings measured in this session.
- `input.pdf` has 208 PDF pages; SHA-256 `4c26dd81c0767d911d1fe0fdf64b5ec9fd7370ff3770f62364d814736919fee8`. Publisher/title/ISBN and reuse authorization are not established by its pathname. The printed page mapping is not independently established here.
- `files_style/page_7.csv` has 83 nonempty phrase entries; each phrase occurs in native text extracted from the same input PDF page after whitespace-only normalization (83/83). This corroborates page association; it does not establish exercise completeness, order, pedagogical fidelity or style accuracy.
- `extractionOut/page_7.json` and `extraction-classification-out/page_7.json` each contain the same 10 exercise IDs. Removing only the classification field makes every original exercise object exactly equal to its classified counterpart. That proves preservation at this enrichment boundary, not that the original extraction was faithful.
- A concrete multimodal candidate is **`p7_ex10`**, predicted **`CliqueEcrire`**, with reference **`p7c0`**. The matching file is `output/detImages/predict/crops/p7c0.png`. Existence and name linkage were checked; its pedagogical ownership and visual fidelity were not adjudicated.
- `result.json` is structurally identical to the concatenated classified page output. `results.zip` contains `result.json`, `page_7.json`, `images/p7c0.png`; all three members have identical bytes to their respective local artifacts. The archive does not contain adapted JSON or HTML.
- The retained log names all seven rendering/native-text/detection/crop/annotation/extraction/classification scripts and 10 classification records. It does not explicitly pin a provider model revision or checkpoint digest. The current code's Gemini/CamemBERT names cannot retrospectively establish the models that produced this job. No provider request/response attestation or source manifest was located in this folder.

### Exact local artifact identities for candidate 1

All paths below are relative to the candidate's base directory. This permits read-only re-verification without publishing the material.

| Artifact | Bytes | SHA-256 |
|---|---|---|
| `input.pdf` | 170413318 | `4c26dd81c0767d911d1fe0fdf64b5ec9fd7370ff3770f62364d814736919fee8` |
| `job.json` | 367 | `aeefca091cc2c8f002583c4428e1c3f23639938403d577b7da49f549e59b772c` |
| `pipeline.log` | 2762 | `3ca0586430c5e74e4ef2347d32b1665d32347a0b7c5b22e41b84ce10273517c2` |
| `result.json` | 5715 | `73dba6deadb226d35b4a32cac97a4bba3c8678df877f29d665d357cc9e559469` |
| `results.zip` | 1561541 | `df88eb466443f2004f897391157b5bcd31854078e9c459f4fed74f734f2fef88` |
| `extraction-classification-out\page_7.json` | 5715 | `73dba6deadb226d35b4a32cac97a4bba3c8678df877f29d665d357cc9e559469` |
| `extractionOut\page_7.json` | 5343 | `b0f6fdeab9693950f68632f25aaecb29d4fa3aabf4a335fbf0f9e518c6077809` |
| `files_style\page_7.csv` | 8879 | `dd4431ebc2a7182904cf6e284de74fe16a415404443c146cf58e12ec52af6b05` |
| `output\detImages\predict\page_7.json` | 283 | `e11bdd8dbe6b4073fb6977f5bb99aa5e0f5e581682eb97ddb1784f80dfdce715` |
| `output\detImages\predict\crops\p7c0.png` | 1633802 | `917e32322bb6db5c335cd4f81a553b839a0dbaffdba50926a0533155849efa06` |

Verification procedure: read `job.json`; hash the input and artifacts; compare its selected source page with CSV phrases in memory; compare exercise IDs and all original fields before/after classification; locate every referenced crop; compare result JSON to classified page output; compare all ZIP members to their local counterparts. `build/investigate_existing_trace.py` implements those checks without executing repository code or models. Summary evidence is in `analysis/end_to_end_existing_artifacts.json`. Keep that evidence private until rights review; hashes identify files but grant no redistribution rights.

## Candidate 2 — separate upstream job, not an interchangeable continuation

`C:\Users\lasheb\Documents\GitHub\extractionPipeline-TxtStyle\service-data\jobs\bbe2264a-2aff-46e3-b965-6e25f8c5876d` records a successful one-page input/job on 8 November 2026, `style_mode=false`, ten extracted/classified exercises, 74/74 native CSV phrases matching its input page after whitespace normalization, unchanged source fields after enrichment, and exact merged-result/archive identities. Input SHA-256 is `a0addc380b5e37ce91baca83e6dc0f7c7288e271f699e756cc2273ee53cfb88e`. Its archive contains an image asset, but its extracted exercise records have no `pNcM` crop references. Therefore crop existence alone cannot establish this job's exercise-to-image association. It is a different input digest and job; no merging with candidate 1 is warranted.

The root `extraction-classification-out/page_17.json` and `page_18.json` contain 10 and 11 classified records respectively. Their source outputs/input manifest are absent from the current root result folders. Similar numbering or exercise counts do not join them to either service job. They remain secondary, incomplete candidates.

## Candidate 3 — historical tracked extraction outputs

Git HEAD contains 43 historical native/result/crop files across the specifically examined paths, even though many are deleted in the working tree. Examples: `extractionOut/page_9.json`, `extractionOutStyle/page_9.json`, `extractionOutStyle_Cleaned/page_9.json`, `files_style/page_9.csv`, `output/detImages/predict/crops/p9c0.png`. Their existence was checked with read-only `git ls-tree`; no checkout/restoration or raw content export was performed. This makes upstream artifacts potentially recoverable from the cited Git object, but does not provide a classifier/strategy/adapted JSON/HTML chain or an attested source-PDF mapping. Not a full trace.

## Candidate 4 — Patty integration-test fixtures and screenshots

`C:\Users\lasheb\Desktop\patty\Patty\frontend\e2e-tests\images.cy.ts` connects the fixture `inputs/images.pdf`, `dummy-for-images` extraction/adaptation, class setup `dummy-rcimage-exercise-class`, JSON exports, standalone HTML routes and screenshot assertions. The pinned fixture setup names RCImage; it is test configuration, not an adjudicated production category for candidate 1. The test's classification path still depends on actual classifier assets; it was not rerun here.

`backend/patty/extraction/llm/dummy.py` and `backend/patty/adaptation/llm/dummy.py` supply predetermined extraction/adaptation payloads. The adaptation producer returns a v2 interaction using three image references and free-text controls; the source fixture has five placeholders. The previous bounded parser check records this behavior. Those responses are not generated inference evidence for a newly recovered exercise.

Tracked browser baseline images exist under `frontend/e2e-tests/images.cy.ts.screenshots/{chromium,electron,firefox}/baseline/`, including sandbox export and textbook export screenshots. They are visual test expectations, not fresh execution logs, machine-readable HTML exports or proof that the tests passed at the inspected commit. Their names do not connect them to either independent extraction-service job. They were inventoried without redisplaying textbook imagery.

`frontend/e2e-tests/exportedData.cy.ts` additionally specifies a different dummy adaptation (`P42Ex5`) and manual-edit/answer-storage behavior. This is a separate fixture; its edits cannot be used as correction/approval evidence for `p7_ex10`. Six local `.html` files are source/development/export-template shells; no exercise-bearing generated HTML artifact was located. No local `.sql`, `.dump`, `.sqlite`, `.sqlite3` or `.log` runtime artifact was located inside the Patty checkout. These extension-based checks do not exclude databases or storage outside the supplied checkout, archives with other extensions, or live service records. No such external store was accessed.

## Compatibility findings

| Boundary | Available evidence | Conclusion |
|---|---|---|
| Latest extraction → latest classification | Both same-job JSONs, exact preservation after removing classification, consumer checks | Demonstrated artifact relationship for the retained pages; classifier accuracy not established |
| Latest JSON → pinned Patty extraction parser | English `type=exercise`, properties.number/instruction/labels/statement versus French `type=exercice`, numero/consignes/enonce etc.; extra fields ignored in Patty | Direct compatibility not established; literal mismatch can reject type, while naive renaming alone risks default/extra-field loss |
| Word banks | Latest labels list joins statement input; H has no separate labels field | Must preserve the original labels and explicitly define downstream placement; TSV alone is not lossless |
| Assets / identities | Local crop reference p7c0; H maps local identifiers to database/file-store image IDs | Names alone do not create an asset import, source-page mapping or common exercise ID |
| Class / strategy | Both inspected vocabularies have 29 names; current upstream prediction known; published ensemble has 32 classes | Same spelling is not checkpoint/decision equivalence. H TSV recomputes rather than importing class_name as an attributed override. No candidate-specific settings/prompt mapping found |
| Adapted schema | H provides v1/v2 schema and dummy v2 payload; thesis/interface naming differs | Schema support is implemented; no candidate-specific adapted result or validated conversion supplied |
| Human correction / delivery | H supports correction/approval; export selection does not enforce approval | Available controls are not evidence of a correction, approval or export event for the upstream candidates |

## Scientific claims supported

Existing artifacts support **upstream processing provenance and a lossless classification-enrichment boundary on these files**, plus separately documented Patty implementation/test expectations. They do not yet support one complete latest-extraction→adaptation demonstration, complete technical correctness, pedagogical fidelity, functional accessibility validation, end-to-end accuracy or learning benefit. Native phrase occurrence is weaker than faithful exercise recovery; schema acceptance is weaker than semantic equivalence; a screenshot is weaker than an executable, provenance-matched export.

## Article-type implication

The discovery strengthens the concrete evidence base beyond code inspection for the extraction/classification segment. It does not resolve the distinct-Method contribution or the missing continuation into Patty. Retain the provisional Review framing pending author/editorial decision, as in CONTRIBUTION_BOUNDARY.md. An existing successful run cannot be relabeled as a newly validated integrated method. Minimum next evidence is specified separately; no article type or manuscript claim was changed.

Manuscript/PDF/source hashes were checked unchanged in this audit. The source repositories were read only. Rights are **unverified for all real textbook candidates**; local possession, a public paper's licence or a code-test inclusion does not authorize republication of embedded textbook content.
