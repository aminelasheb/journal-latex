from pathlib import Path
import json
R=Path(__file__).resolve().parents[1];O=R/'reviewer_priorities_revision'
folder='https://drive.google.com/drive/folders/1S4MBnW-Exwaor4kuihu_W1AoNvw4HWa7'
ziphash='c217c70014b9250e2eec41229e9e41f7e29577ff7abc9c70918a274dded4b91f'

(O/'GOOGLE_DRIVE_AND_DOCKER_AUDIT.md').write_text(f'''# Drive and container-distribution audit

## Access and identity
The Google Drive connector verified folder “MethodX MALIN” and both direct children. Folder and file permission metadata report anyone/reader with discovery disabled: link-accessible, not a general redistribution licence. Location: {folder}. The current 259-byte access notice indicates credentials on request and private Patty repository access by collaborator invitation. No credential value was retrieved from a credential store, reproduced or probed. No permission or remote file was changed.

The connector refused the ZIP because its 1,104,876,967 bytes exceed the 268,435,456-byte connector cap. A local copy at C:/Users/lasheb/Downloads/malin-extraction-1.0.0.zip was inspected. An anonymous HTTPS download was then streamed to a hash without saving remote bytes: HTTP 200, identical size and SHA-256 `{ziphash}`. This establishes byte identity, not merely a filename/size match. See remote_archive_hash_check.json and drive_access_verification.json.

## Actual outer ZIP
Four stored, unencrypted members: malin-extraction-1.0.0.tar (1,104,871,424 bytes), compose-distribution.yaml (442), LIRE-MOI-extraction.md (4,324), SHA256SUMS.txt (277). All three published member checksums match the actual unmodified bytes. TAR SHA-256: `fb0965e872f01fff2090d4d476822de4cec4102bc800ef511633b1aa75bf49a4`.

## Actual image and runtime
The TAR has OCI layout/index/blob records and a Docker-compatible manifest; it is an image export, not a TAR of a source checkout. Tag: malin-extraction:1.0.0. Image configuration digest: `a533a045e593130380dc9f917421ffbb02cd4a8e14a488e019bb8ee838d93433`. Created metadata: 2026-11-08T20:07:27.249067442Z; linux/amd64; 18 filesystem layers; working directory /app; user extraction; configured command uvicorn extraction_service.app:app --host 0.0.0.0 --port 8000 --workers 1. Python version metadata: 3.11.18. No source-revision label was found. These identify packaged bytes, not a successful runtime.

Compose references that local tag with pull_policy never, binds host loopback to port 8000 and mounts extraction-data at /data. Requirements and packaged libraries include PyMuPDF, Ultralytics, torch/transformers, google-genai, FastAPI/uvicorn; Ghostscript executable is present. Some requirements are ranges rather than a complete source-build lock. No Dockerfile was found in the outer ZIP or inspected filesystem. An exact rebuild from source/build recipe is consequently not established.

## Included application and model assets
Static layer inspection identifies the extraction_service API/worker/runner, pipeline.py, PyMuPDF text/style extraction, page rendering, detector/crop/annotation scripts, Gemini prompts/caller, postprocessor and classification source. All 17 latest-extraction files selected in the existing frozen manifest match the image bytes exactly (archive_source_concordance.json). This does not equate the entire image or its weights to the published experiment or historical Patty.

Bundled assets include the detector checkpoint at app/models/detImages.pt (64,089,849 bytes; SHA-256 `6011538935d52b3b90fee1acac4ef5cffcab3fd832cf4c6b84700ae05193d4c7`), the CamemBERT classifier checkpoint (442,712,988 bytes; SHA-256 `bf8307f1953b4c0735b10c110b4b79d7f0ef67fa46a0e6371cc3a829c699df6a`) and tokenizer/configuration files. Checkpoints were hashed, never loaded/unpickled. The exact detector training architecture, training split and published-score correspondence were not established from filenames. The source consumer has its fixed adaptation-routing vocabulary, not the published multimodal-fusion experiment.

## Service path and output contracts — static, not executed
Source app.py registers /jobs submission/status, combined JSON, page JSON, ZIP archive and log routes. pipeline.py sequences rendering, text/style, illustration detection/crops/annotation, Gemini and classification. Gemini selects gemini-2.5-flash and makes a network generation request; this path is not offline extraction. runner.py assembles classified page arrays into result.json and results.zip, adding available crop PNGs. These are documented/implemented output contracts, not outputs produced by this audit.

The notice documents docker load and docker compose -f compose-distribution.yaml up -d, Swagger at localhost:8000/docs, PDF submission and job-result downloads. Instructions exist, but no command loading/running the image was executed. Do not run the current credential-bearing image as a smoke test: owner-managed credential removal/rotation and authorization must precede reuse. A later authorized smoke test should distinguish starting the service from performing inference, and use original/open input rather than protected textbook pages.

## Present versus missing resources
- Present: image export, Compose, application source inside layers, dependencies, runtime configuration, prompts, detector/classifier weights, unit-test source and usage instructions.
- Absent from the supplied top-level/package assessment: standalone example PDF and paired expected inference output, production run ledger, matched Patty import/adaptation/HTML trace, S1/S2 candidate and protected benchmark/export cohorts. Python test fixtures are not a recorded model run.
- Build recipe, complete runtime/benchmark reproduction, inference authorization/quota state, raw historical predictions and rights clearance remain unverified or missing.

## Security disposition
The notice explicitly declares embedded API credentials; layer metadata confirms a credential-store file at app/apikey-all.txt. Its contents were not retrieved or retained. Active validity was not tested. Sanitized text evidence excludes secret values. The temporary extracted image TAR was removed after inspection; the original user ZIP was not modified. The publicly link-accessible original must be reviewed by its owner for removal/rebuild and credential rotation. This is distinct from the earlier platform-password notice: removal of that plaintext notice does not establish password rotation. Neither administrative action is claimed complete.

## What can be reproduced without protected data or provider calls
Archive hashing, ZIP/OCI inspection and static comparison can be repeated without inference. Original S2 standard-library helper checks require no third-party source, textbook material or API. Classification assets and code are packaged and could support an authorized local classification attempt on original structured input, but no such run was performed or success guaranteed. Full extraction requires a permitted PDF and authorized online Gemini access; its cost/quota conditions are not inferred from bundled credentials. None of this demonstrates adaptation, accessibility, pedagogical equivalence or a latest-extractor-to-Patty trace.
''',encoding='utf-8')

(O/'RESOURCE_ACCESS_MATRIX.md').write_text(f'''# Resource-access matrix

Checked 18 November 2026. Link-accessible means observed anyone/reader permission and successful anonymous archive retrieval; it does not grant a software/data licence. “Procedure documented” is separate from “execution verified.” No credentials are included here.

## 1. Published hybrid extraction
Location: DOI https://doi.org/10.1007/978-3-032-30863-4_15; existing project paper and frozen source locators. Access: publication record/author material, with publisher/full-text and textbook permissions as applicable. Form: paper and separately identified implementation bytes. Dependencies/inputs: reported native PDF/style/visual route, evaluated VLM configuration and original annotated corpus. Procedure/output: published extraction protocol/results; no benchmark replay in this revision. Limit: neither distributed weights nor selected matching scripts establish exact evaluated model/provider/data conditions or adaptation performance.

## 2. Published adaptation-category classification
Location: DOI https://doi.org/10.1145/3617233.3617239. Access: publication plus authorized original corpus/checkpoints/splits where available. Form: experimental report; multimodal fusion is distinct from the distributed textual route. Dependencies/inputs: original French exercises, retained labels, preprocessing, trained encoders and voting conditions. Procedure/output: source-reported classification evaluations, not reproduced here. Limit: packaged CamemBERT routing cannot inherit the published fusion accuracy or label mapping.

## 3. Extraction/classification distribution
Location: {folder}, file malin-extraction-1.0.0.zip, Drive ID 1t9vg0_WtIVh9u49gIZl9H3REVIlZ_loi. Access: link-readable bytes, anonymously hash-verified. Form: OCI/Docker image plus Compose/instructions; application source inside layers, two model checkpoints/tokenizer. Authorization: owner must resolve credential exposure, inference authorization and redistribution/model/data rights. Dependencies: Docker-compatible Linux/amd64 runtime; included local dependencies; online Gemini for extraction. Inputs: permitted unencrypted PDF/page interval/style flag, or structured exercises for an independently authorized local classifier attempt. Procedure: notice contains load/launch/API steps; only static inspection was executed. Expected contracts: page JSON, classified result.json, results.zip/crops. No paired reference outputs or runtime replay supplied. Limit: component distribution, not benchmark reproduction or Patty integration.

## 4. Historical Patty source
Location: https://github.com/jacquev6/Patty, reference release 20251015-152730 / commit 9bc8e7e; exact analyzed file hashes in recovery/reproducibility/source_manifest.json and S2/source_manifest.json. Access: author-described private repository, collaborator invitation required; no public access inferred. Form: source snapshot/contracts, not bundled in the S1/S2 candidate. Dependencies: reference Python/Node/PostgreSQL stack, provider settings, models and permitted inputs. Procedure: obtain exact required files/configuration, then follow S2 access-tier instructions; no new deployment was run. Expected output: historical JSON/HTML mechanisms only where prerequisites are supplied. Limit: source mechanisms do not identify the current deployed release or demonstrate evaluated accessible use.

## 5. Patty web platform
Location: https://malin.cahiersfantastiques.fr/. Access: authenticated, credentials through authorized request; not included in reports. Form: operator interface and rendered interactions; code access is separate. Dependencies/inputs: authorized account/session and permitted exercises/provider configuration. Procedure/output: existing interface observations show stage options, preview/correction/export; no fresh login or inference was attempted. Limit: interface access is not independent inference reproduction, a code release or an enforced approval policy.

## 6. Synthetic interface-conversion prototype
Location: current local candidate reviewer_priorities_revision/MALIN_S1_S2_Operational_Candidate.zip; converter/fixture paths under r2_corrections/interface_validation/. Access: locally available original material; external distribution/rights arrangements remain to be finalized. Form: converter, original JSON/SVG, controlled mutations and prior results. Dependencies: Python and specified Pydantic; authorized historical extraction model and latest consumer bytes for source-linked checks. Inputs: original authored record, not a PDF/model output. Procedure: existing REPRODUCTION_COMMANDS and authorized_edge_checks.py; original standalone helpers need no source checkout. Outputs: scoped expectations/round trip and rejections, not generated adaptation/HTML. Limit: one isolated representation example, no authenticated source or population accuracy.

## 7. S1 documentary and operational material
Location: supplementary/MALIN_*.md/.csv and blank preservation record; S1/ in the current local candidate. Access: local; not present in the Drive extraction ZIP and not publicly deposited by this revision. Authorization: author-arranged distribution and source rights where relevant. Form: inventory, targeted selection, comparison, D1–D8 procedures and worked record. Dependencies/inputs: no runtime for reading; qualified assessors and authorized source/candidate evidence to apply educational decisions. Procedure/output: record comparator/subchecks/reasons, aggregate P/F/U under the declared scope. Limit: operational policy, not experimentally validated expert reliability or educational scoring.

## 8. S2 executable verification material
Location: the same current local candidate, original utility/interface/schema/archive scripts and content-free results/source hashes. Access: local, source-linked requirements remain controlled. Dependencies: declared Python environments, Pydantic 2.14.3 for interface versus pinned 2.10.6/jsonschema 4.26.0 for structural checks. Inputs: original fixtures; selected third-party files for model/schema-linked checks; four authorized ZIPs for real-cohort replay. Procedure/output: exact existing commands and expected prior counts retained; no checker re-execution here. Limit: original utility checks are self-contained; historical-source and real-cohort checks are not. Drive does not contain this package.

## 9. The 278-body cohort
Location: four originally supplied ZIP inputs identified by hashes in S2/strict_schema_failure_causes.json and structural_validation/independent_results.json; local author Downloads copies. Access: protected textbook-derived material, not redistributed. Authorization: rights-holder/author-controlled permission before reuse. Form: finite exported JSON bodies; no source-run/import/review history or standalone HTML/assets. Dependencies: exact historical schema/model, the pinned structural environment and deduplication rules. Procedure/output: existing archive-to-verdict scripts, expected descriptive totals 278 parsing / 225 strict / 278 model acceptance; results unchanged. Limit: representation audit, not expected-exercise coverage, pedagogical validity or end-to-end performance.

## 10. Latest-extractor-to-Patty integration
Location/status: no verified matched production trace among inspected distribution and existing supplied records. Authorization cannot substitute for missing evidence. Required form/input: one source/page/exercise identity linked to classified output, a documented import/mapping, selected prompt/settings/model, generated/corrected revision, review events and actual HTML/assets/browser result. Procedure/output: not available to reproduce; no invented adapter, shared job/database or inference run. Limit: conceptual workflow and isolated conversion remain distinct from production integration.
''',encoding='utf-8')

(O/'PIPELINE_IMPLEMENTATION_BOUNDARIES.md').write_text('''# Pipeline implementation boundaries

The scientific workflow remains PDF → multimodal recovery → structured exercise → adaptation-category decision → generated typed interaction → HTML → human review/delivery. This is the organizing methodology, not a claim of one evaluated deployment.

## Path A and its distribution
The hybrid publication evaluates its reported native-text/typography, YOLOv11x and VLM configurations. The latest inspected implementation differs in specified extraction/restoration details already recorded in the manuscript. The new distribution contains exactly matching bytes for the 17 latest files in the existing frozen selection, plus a FastAPI service, dependencies and local detector/classifier assets. Static source shows extraction followed by textual CamemBERT classification and JSON/crop assembly. This materially establishes availability of those packaged components, not their successful execution or equivalence of weights/configuration to published experiments.

## Path B: historical Patty
The reference private source implements its own image/Gemini extraction and textual classifier inputs, category-dependent LLM adaptation, typed validation, deterministic HTML rendering, operator correction and export. Approval flags are documented but do not gate reference exports. These mechanisms remain credited; differences with Path A do not negate implemented Patty functionality. Source access and platform credentials follow distinct author-authorized procedures.

## Separate evidence objects
Published component experiments retain their original populations and configurations. The current extraction source, OCI distribution, historical Patty, observed platform interface, original isolated converter and real export bodies are individually identified. An archive-provided checkpoint is not proof it produced a published score. An observed rendered adaptation is not proof it originated from the latest extractor. The synthetic converter is not a production import service.

## Still missing
No supplied matched trace links the latest source PDF/exercise through classified JSON, actual Patty import/strategy, generated/corrected revision and final rendered interaction. The distribution contains no standalone source-PDF/expected-result/HTML trace, and the protected export cohort lacks the missing identity/configuration/review links. No new bridge, common job ID, synchronized database or end-to-end run was created. Additional matched evidence is needed for a processing demonstration; correctness, accessibility and learning benefit would remain separate evaluation claims.
''',encoding='utf-8')

(O/'SECURITY_AND_ACCESS_CHECKLIST.md').write_text('''# Security and access checklist — no credentials

Completed checks:
- Current Drive text notice states credentials on request; no current plaintext platform password was printed or retained.
- Folder/archive/text metadata report anyone-with-link reader, discovery disabled. Anonymous archive bytes were hash-verified; no external permission was changed.
- Patty source is described as private; no public GitHub access or licence was invented.
- Static inspection found a credential-store file in the image; its contents were not read/retained, activated, validated or included in evidence reports.
- Selected application text is redacted before local evidence retention. Image code and checkpoints were never imported, loaded or executed. Temporary image copy was removed; the original user ZIP is untouched.
- Only original documents, metadata and existing original executable material enter the updated S1/S2 candidate; no image layers, credential stores, protected pages or adapted textbook bodies.

Required owner/administrator actions, NOT verified complete:
1. Confirm that the platform password previously exposed in an older notice has been rotated/invalidated. Editing the notice is not rotation. Do not send passwords through reports or public file links.
2. Review/remove embedded API credentials from the distributed image and all relevant image layers; rebuild a credential-free distribution. Rotate/revoke exposed credentials and review their authorization/quota use. No validity test was made here.
3. Review the currently link-readable archive's distribution with the responsible owner. No remote removal, permission change or credential operation is performed by this revision.
4. Establish a named institutional access contact, authorized collaborator-invitation process, safe provider configuration, model/software licensing and textbook/data permissions.
5. Arrange a separately reviewed S1/S2 release or controlled reviewer-access package. Do not imply the extraction Drive archive supplies it or the full Patty source.

Do not run the present image to test whether its credentials work. Availability of bytes and permitted, safe execution are separate questions. Automated pattern scanning of final publication/report materials is recorded separately; it cannot establish credential rotation or audit every arbitrary secret format.
''',encoding='utf-8')

(O/'CLAIM_EVIDENCE_VERIFICATION.md').write_text('''# Claim-to-evidence verification

- Link-readable folder and two files: connector metadata confirms anyone/reader, discovery disabled; drive_access_verification.json. Anonymous archive retrieval succeeds and matches local SHA-256; remote_archive_hash_check.json. Link access is not a licence.
- Current safe access notice: boolean checks confirm “available upon request”, private repository and collaborator invitation. No credential value retained or exposed; no platform login attempted.
- Image/Compose/source/checkpoints/instructions: ZIP and OCI inventories, sanitized selected text, runtime summary and bundled-weight hashes. All published member checksums match. No filename-only Docker inference.
- Latest source concordance: all 17 latest files in the existing frozen manifest match their image file digests. This does not establish a full source checkout, corresponding benchmark weights, immutable cloud inference or production integration.
- Runtime requirement: source generation call uses online Gemini; API source assembles classified JSON/crops. Launch and output contracts are statically documented, not experimentally executed. No paid API call or inference.
- Credential remediation: README declares embedded credentials and image metadata shows a store. Values/validity were not examined. Safe redistribution and owner-confirmed rotation are outstanding.
- S1/S2 availability: a distinct local package exists; the inspected four-member extraction ZIP is not that package. Original S2 executable/fixture/result bytes are preserved; new operational/resource documents are supplied locally. No public S1/S2 deposit is claimed.
- D1–D8: existing Table 3 definitions retained; S1 adds evidence/applicability/adjudication requirements and implementation-specific boundaries. D2/D4/D7 judgments remain prospective; no expert assessment or browser execution is invented.
- Aggregation: required FAIL prevents global PASS; otherwise missing mandatory evidence/applicability yields UNDETERMINED; PASS needs all required checks. Logic examples check consistency of this policy, not pedagogical validity.
- Generation protection: D1/D3 exact protected-field comparison, D2 authorized transformations, D4 task-aware visual decisions, D5/D6 provenance and D7/D8 realized interaction/release. This concept was not executed on generated output.
- Historical approval/export and missing integration: unchanged historical-source mechanisms and existing evidence limits. Manual release policy is proposed and explicitly distinct from a deployed gate.
- All original extraction/classification scores, synthetic assertion results, 278-body totals and 53-cause accounting: preserved by source comparison, not newly estimated or re-executed.

The exact image digest identifies a distribution, not an authenticated academic provenance or an executable reproduction success. No rights clearance, credential rotation, public repository access or journal acceptance is inferred.
''',encoding='utf-8')
print('Resource, archive, pipeline, security and claim-verification reports written.')
