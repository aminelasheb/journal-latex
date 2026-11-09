# Reproducing the audited Patty implementation

**Scope.** Use `9bc8e7eaa673d884602ace49f1d1cdd4333c34c8` (tag `20251015-152730`); see [access/evidence](PLATFORM_CODE_EVIDENCE.md). The current deployment has a different database revision. Obtain the exact deployed release SHA/image digest from its maintainers and the corresponding migration tree; do not substitute the October 2025 code for the current hybrid implementation.

### Offline check completed

```powershell
python -B build/patty_offline_check.py "<local Patty checkout>"
```

Requires Python 3.12+, Git, Pillow and Pydantic 2. The run recorded Python 3.12.14 and Pydantic 2.14.2, not the pinned production dependency version. The harness uses selected modules from Git, a no-op log and a blank image consumed by a dummy that ignores it. It runs deterministic upstream code through the extraction/adaptation parsers and checks valid, malformed, wrong-shaped, empty and absent-number cases. See [actual result](analysis/patty_offline_check.json). It does not load weights, run the DB, exercise the API/worker/HTML renderer, or submit any data.

### Full replication plan (not executed)

Historical adapter identifiers at this commit (accepted code literals, not a current provider availability list or tested model comparison):

- Extraction: Gemini `gemini-2.0-flash`; test adapters `dummy-1`, `dummy-2`, `dummy-for-images`.
- Adaptation: Gemini `gemini-2.0-flash`; OpenAI `gpt-4o-2024-08-06`, `gpt-4o-mini-2024-07-18`, `gpt-4.1-2025-04-14`, `gpt-4.1-mini-2025-04-14`, `gpt-4.1-nano-2025-04-14`; Mistral `mistral-large-2411`, `mistral-medium-2505`, `mistral-medium-2508`, `mistral-small-2501`, `mistral-small-2503`, `mistral-small-2506`; development dummy variants.
- Local assets: `CLASSIFICATION_CAMEMBERT_2025_05_20_PATH` and `IMAGES_DETECTION_MODEL_2025_09_15_PATH` identify configuration slots only. The filename/date is not proof of a particular weight digest or detector generation. The tokenizer directory is `backend/patty/classification/models/camembert_base/`.

Non-secret configuration checklist: disposable `DATABASE_URL`, authorized storage locations via `PDF_FILES_URL`, `EXERCISE_IMAGES_URL` and `EXTERNAL_EXERCISES_URL`, checkpoint paths, and placeholder-only authentication/provider configuration before any use. Consult `backend/patty/settings.py` and the preview's secret template. The dummy fixture check above requires none of these settings. Do not copy a production environment, backup or prompt dump.

1. Obtain authorized source at the stated SHA. The current remote did not provide the code; do not publish the local checkout. Verify the license at that exact revision (the historical indexed website and this checkout differ). Use Python 3.12, Bash, Docker Compose, Node 22, and Poppler. Pinned examples: FastAPI 0.115.14, Pydantic 2.10.6, SQLAlchemy 2.0.41, Alembic 1.16.2, Ultralytics 8.3.199, Transformers 4.41.2 and Torch 2.8.0+cpu. npm versions come from `frontend/package-lock.json`. Use the requirements files rather than guessed current package versions. The preview Compose uses PostgreSQL 15 and mutable base-image tags; record resolved digests for repeatability.
2. Start an isolated disposable development environment with `./dev.sh run` as described by the pinned README. Use an empty local database migrated with Alembic, local file stores, and authorize only locally supplied test fixtures. Review the development setup before startup; avoid production credentials/data, and do not run the preview data loader, which can restore a configured database backup. `./prod.sh publish` is a deployment operation, not a reproduction step.
3. In isolated configuration, provide file-store paths, database connection, and the approved detector/CamemBERT weights and tokenizer assets; record digests, exact licenses and loading protocol. The classifier loads a serialized object with `weights_only=False`; use only a trusted checkpoint. Dummy adapters do not remove the detector and classifier dependencies of the full images test. Never use a real provider without approved rights, keys and inputs.
4. Verify routes against `backend/generated/openapi.json`, extraction and adaptation schema JSONs in `backend/generated/`, and the Pydantic code. Use dummy settings and an authorized miniature PDF, or a repository test fixture only if its reuse is cleared. Create an extraction batch, enable classification and optionally adaptation, seed compatible class settings, record failures and overrides, and compare exported TSV/JSON with worker records. Inspect standalone HTML in a browser without network access and verify response actions. The upstream `frontend/e2e-tests/images.cy.ts` supplies an executable test path; `exportedData.cy.ts` tests serialization/rendering. These suites were inspected, not rerun.
5. For a substantive current evaluation, record the *deployed* SHA, migrations, image/checkpoint hashes, input dataset and rights, provider/model revision and inference settings, prompt revisions or approved hashes, source→page→exercise IDs, raw outcomes, correction/approval events, and accepted export/omission status. Keep sensitive logs and documents private. Require a matched original/extraction/class/JSON/render trace and an independent reference before making any pedagogical or performance claim.

Required author inputs: current read-only source archive or access, build-to-deployment mapping, permissions/approved example and nine anonymized captures, evaluation exports with denominators and error logs, and approved model/strategy identifiers. No real input or evaluation data were uploaded.
