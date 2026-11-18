# Drive and container-distribution audit

## Access and identity
The Google Drive connector verified folder “MethodX MALIN” and both direct children. Folder and file permission metadata report anyone/reader with discovery disabled: link-accessible, not a general redistribution licence. Location: https://drive.google.com/drive/folders/1S4MBnW-Exwaor4kuihu_W1AoNvw4HWa7. The current 259-byte access notice indicates credentials on request and private Patty repository access by collaborator invitation. No credential value was retrieved from a credential store, reproduced or probed. No permission or remote file was changed.

The connector refused the ZIP because its 1,104,876,967 bytes exceed the 268,435,456-byte connector cap. A local copy at C:/Users/lasheb/Downloads/malin-extraction-1.0.0.zip was inspected. An anonymous HTTPS download was then streamed to a hash without saving remote bytes: HTTP 200, identical size and SHA-256 `c217c70014b9250e2eec41229e9e41f7e29577ff7abc9c70918a274dded4b91f`. This establishes byte identity, not merely a filename/size match. See remote_archive_hash_check.json and drive_access_verification.json.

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
