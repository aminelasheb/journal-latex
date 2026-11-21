# Implementation and verification details

Companion to the manuscript sections on extraction, classification, adaptation, human supervision and technical verification. These version-specific descriptions retain the exact technical definitions underlying the condensed main-text explanations. They record the existing examined mechanisms and executed checks; they introduce no new execution or producing-release attribution. Source identities and file/function locators remain in S2/source_manifest.json and CLAIM_TO_CODE_EVIDENCE.md; exact commands and access tiers remain in REPRODUCTION_COMMANDS.md and MALIN_reproduction_specification.md.

The text--style service, published hybrid method, examined Patty release, interface observations, isolated converter and protected output cohort remain distinct. Historical source/schema access and protected ZIP authorization are still required for their respective replay routes. The original scripts, fixtures, expected outcomes and per-body verdicts are unchanged.

Reference keys and label identifiers in the exact specifications below resolve to the manuscript bibliography and corresponding sections/figures/tables. The LaTeX notation preserves literal field names, versions, marker syntax and formulas without reinterpretation.

## Extraction implementation details

### E1

PyMuPDF/PDFMiner; model identity; absent sequence alignment/provider schema/verified crop check; no score transfer.

Exact technical specification:

```latex
Native text and typography are recovered with PyMuPDF, whereas the publication describes PDFMiner. The service exports one semicolon-separated CSV per page, with phrase, font family, size, color, dominant style and word-level overrides. Dominant style is weighted by span text length; overrides are associated by geometric overlap. Visual processing detects and crops illustrations and draws identifiers on the rendered page. The vision--language stage combines prompt text, the CSV contents and the annotated image, selecting \texttt{gemini-2.5-flash}. Its generation call does not supply a provider response schema. The style-mode postprocessor repairs JSON and backslash escaping; it does not implement the sequence-alignment style restoration described in the paper. This route has no verified explicit crop-existence validator. These differences bound what publication results establish about the service.
```

### E2

Per-page list requirement, valid empty list and missing continuation.

Exact technical specification:

```latex
The service orchestrator requires a JSON list for each requested page before classification. Its FastAPI service exposes job status and classified JSON/ZIP downloads. This defines an extraction-to-classification code path, but does not document a completed run continuing into adaptation. Empty lists satisfy the page-output check, so page-file completeness does not imply exercise completeness.
```

### E3

YOLO/Gemini2.0 image-only path, French parser defaults, version3 interface boundary.

Exact technical specification:

```latex
In the examined Patty release, the worker renders one page using Poppler's \texttt{pdftoppm}. An externally configured Ultralytics YOLO checkpoint localizes illustrations; the worker sorts boxes top-to-bottom then left-to-right, crops PNGs, and overlays IDs using OpenCV. The Gemini adapter submits a saved prompt and annotated raster to \texttt{gemini-2.0-flash}; this call has no native-text CSV argument. After fence cleanup, Pydantic validates the French-field JSON array. Extra fields are ignored, empty arrays can be valid, and only numbered records become downstream exercises. The platform interface's English-field version~3/CSV controls and the native-text/style channel evaluated in the hybrid paper cannot be attributed to this call path \cite{lasheb2026hybrid,malinplatform}.
```

## Interface-conversion details

### E4

Explicit six-scalar/word-bank map, sidecar, join+digest check, asset scope, rejection, authentication/database boundary.

Exact technical specification:

```latex
An isolated converter implements a strict numbered-exercise subset without changing either application. It maps instruction to a single \texttt{consignes} entry, statement to \texttt{enonce}, hint/example/references to their Patty counterparts, and word-bank strings to \texttt{autre}. A separate sidecar retains the structured word-bank role, source/page context, imported-class provenance, asset mapping and original key presence. These are prototype metadata, not added Patty schema fields. The converter rejects unsupported fields, versions, class names, duplicate identities and inconsistent asset manifests. The Patty payload is validated with the \texttt{Exercise} model from the examined Patty release; the text--style classifier input pair is computed with its actual \texttt{exercise\_inputs} function. Here the source exercise record is the pre-conversion JSON object, the Patty payload is the French-field target, and the envelope combines that payload with separately retained sidecar metadata. Reverse mapping first requires Patty \texttt{autre} to equal the newline-joined sidecar labels, then reconstructs source fields and compares their record digest. It hashes the pre-conversion JSON record serialized with sorted object keys, original string code points/list order, UTF-8 without ASCII escaping, and compact comma/colon separators; nonstandard numbers are rejected. This serialization does not normalize text or identify the original textbook PDF. Every supported image marker in instruction, statement, hint, example and references is resolved against the asset manifest; image syntax in labels and identity/number metadata is explicitly rejected. Malformed markers, missing reverse mappings and inconsistent asset ownership are rejected. The sidecar retains supplied context rather than independently verifying its origin. Its self-stored digest detects specified inconsistencies; an attacker who replaces both data and digest is outside this check, which supplies no cryptographic authentication. The comparison uses Patty's adaptation-text assembly rules without executing their database-bound function. Figure~\ref{fig:architecture}(b) distinguishes this isolated procedure from the Patty application. Tests and limitations are reported in Section~\ref{sec:interfacevalidation}.
```

### V3

Target/list consistency,unsupported channels, restricted grammar, collision and unauthenticated digest.

Exact technical specification:

```latex
Two counterexamples explain the verification boundary. Recovery from a sidecar can succeed even when target word-bank text is corrupted; therefore the target text must equal the declared list join before reconstruction. Image syntax placed in labels can evade scalar-field scanning; the supported subset consequently rejects it there, even for an existing asset. The marker grammar is the declared \texttt{\textbackslash image\{ID\}} form in five scalar text fields, not a general HTML/Markdown image parser. Other markup is not claimed as resolved image syntax. Patty word-bank serialization collisions remain possible while distinct envelopes round-trip exactly. A self-stored record digest detects specified inconsistencies, not coordinated replacement of record and digest.
```

## Classifier input and routing details

### C1

Two textual inputs, identities, category-to-generation transition and missing checkpoint/label correspondence.

Exact technical specification:

```latex
Patty's classification form accepts page/exercise identifiers, a combined \texttt{instruction\_\allowbreak hint\_\allowbreak example} field and a \texttt{statement} field, or a TSV containing these fields \cite{malinplatform}. It presents adaptation categories and can initiate adaptation after classification. This interface supports the transition from a category decision to generation, but does not identify the deployed checkpoint, ensemble configuration or mapping from the 2023/2025 label inventories to the current vocabulary. That mapping must be versioned before published classifier scores can be assigned to the deployed service.
```

### C2

CamemBERT textual route,256-token limit,29 names versus multimodal experiment, class settings prerequisite.

Exact technical specification:

```latex
In the examined Patty release, instructions, hint and example are joined by newlines into one field; the statement alone forms the other. The sandbox can also read these fields from TSV with page/number or a structured exercise identifier. The classifier loads an external CamemBERT checkpoint on CPU, tokenizes the two fields, truncates or pads to 256 tokens, then maps argmax to 29 fixed names. This is a textual route, distinct from the published multimodal fusion \cite{lincker2023classification}. Names such as \texttt{CochePhrase}, \texttt{CliqueEcrire}, \texttt{CocheMot}, \texttt{Associe}, \texttt{Texte} and \texttt{EditPhrase} are routing labels, not a validated instructional taxonomy. A class without settings cannot trigger adaptation; eligible jobs can be submitted after settings are supplied.
```

### C3

Ordered bank inclusion, original fields,32/29 distinction, no speculative score/import mapping.

Exact technical specification:

```latex
The independent text--style classifier consumer constructs a different pair: nonempty instruction, hint and example are joined by spaces; word-bank labels, in their original order, precede the statement with newline separators. Null text becomes an empty string. Original structured fields remain alongside the derived inputs and appended \texttt{classification}. Thus identical routing vocabularies do not imply identical classifier inputs, checkpoints or a verified import of decisions into Patty. The published 32-class study and the 29-name textual route have no recovered checkpoint-to-label correspondence; a speculative class mapping would not justify transferring their scores.
```

## Generation configuration details

### A1

Category prompt, concrete versioned settings/provider provenance, local validation, no performance inference.

Exact technical specification:

```latex
The worker sends stored exercise full text with the system prompt for the chosen class. A direct sandbox batch can instead accept typed or imported text, including text entries inside ZIP files. Settings can have parent versions; each adaptation links to its specific settings and provider/model instead of resolving the current settings at read time. Model options in the examined release include \texttt{gemini-2.0-flash}, \texttt{gpt-4o-2024-08-06} and \texttt{mistral-medium-2505}, not performance comparisons. The adapter can request JSON in text, a JSON object, or a schema-constrained response. OpenAI and Mistral implement structured requests; the Gemini adapter in that release falls back from provider schema to JSON object mode. Local Pydantic validation remains in the response path.
```

## Architecture and execution details

### P1

Processing responsibilities,source/assets/stage records, traceability versus deployed/cohort linkage.

Exact technical specification:

```latex
Keeping the selected interaction traceable requires persistence beyond the rendered page. A Vue/TypeScript operator interface communicates with FastAPI; a separate Python worker processes persistent stage records in PostgreSQL. File storage holds PDF bytes, crops and attachments; database records identify book/page ranges, exercise locations, settings and responses \cite{pattyaudit}. Figure~\ref{fig:architecture}(a) summarizes processing dependencies in the examined Patty release. These mechanisms support traceable operations, while the deployed release and source linkage of downloaded bodies remain unidentified.
```

### P2

Valid-empty versus failure; absent bounded retry/backoff; no recovery completeness claim.

Exact technical specification:

```latex
The worker prioritizes extraction, classification and adaptation in that order and commits by phase. Caught non-JSON, schema-invalid and unknown errors are terminal for the pending selector; failures outside the covered call may be selected again. A valid empty extraction is distinct from failure. No bounded retry/backoff guarantee follows from this loop. Detailed source locators are retained in S2.
```

## Verification protocol details

### V1

Five/three/v2 fixture; parser-only result; no classifier/generator/browser or broader test execution.

Exact technical specification:

```latex
An isolated check used the examined Patty release's deterministic image-exercise test adapters \cite{pattyaudit}. Extraction returned five crop placeholders; the valid v2 adaptation referenced three, each followed by a free-text control. The extraction parser distinguished non-JSON, wrong-shaped JSON, an exception and a valid empty list. This fixture checks parser and contract behavior, rather than semantic loss. It does not execute YOLO, CamemBERT, provider inference, persistence or browser rendering. The repository's wider Cypress classification-to-HTML test was examined but not executed.
```

### V2

40/6/8 separate groups,one exercise, exactness/strict decoding and no arbitrary-payload guarantee.

Exact technical specification:

```latex
Forty deterministic interface assertions pass on one exercise and controlled mutations using Python~3.12.14/Pydantic~2.14.3. They cover source-field recovery, null and absent-key states, target/sidecar word-bank consistency, supported asset references and declared ownership, class/context retention and unsupported-input rejection. The changed-text assertion checks the target statement, not arbitrary payload integrity. Six additional targeted checks preserve NFD text, CRLF, nonbreaking spaces, empty/whitespace-only labels and leading-zero number strings, and reject integer exercise numbers rather than coercing them. Eight standard-library helper assertions separately check canonicalization and strict decoding, including duplicate-key rejection. These overlapping checks are not independent exercise trials.
```

### V4

556/278 cohort unit, exact strict/model comparator,no repair,225/278,seven separate expectations.

Exact technical specification:

```latex
An independently recomputed route reads the authorized ZIP bytes directly, without cached member lists or verdicts as validation inputs. Bounded recursive inspection retains duplicate filenames by namespace and canonical JSON content; 556 member occurrences yield the same 278 distinct artifacts. Every body is parsed without repair, checked by Draft~2020-12 against the exact historical schema, and passed to the corresponding isolated \texttt{Exercise.model\_validate} models \cite{pattyaudit}. The environment is Python~3.12.14, jsonschema~4.26.0 and the historically pinned Pydantic~2.10.6. Observed results are 278 parseable, 225 strict-schema compliant and 278 model-accepted bodies (Table~\ref{tab:exportchecks}). Expected totals are compared only after computation; stored verdicts never drive cohort selection or validation. Seven pre-specified expectations on original valid/invalid bodies, duplicate-name variants, nested namespaces and an unsafe-path fixture also pass. They exercise the checker without textbook content.
```

## Strict-schema diagnostic details

### V5

Counterfactual removals not repairs, counting units, unchanged complete53 disjoint causes and no renderer result.

Exact technical specification:

```latex
Full validation yields 53 root \texttt{anyOf} errors. Error trees also include deliberately nonmatching version/type branches; S2 separates these from applicable-branch diagnostics. The latter contain 313 validation-error nodes and 328 offending/missing-key occurrences, not 328 distinct bodies. For the display properties, observed occurrences are 252 for \texttt{reducedLineSpacing}, 42 for \texttt{editable}, and 15 each for \texttt{align}/\texttt{height}. An in-memory diagnostic removing only those four names leaves one failing body; additionally renaming the two generator keys leaves none. Original exported bodies are never repaired or overwritten.
```

## Extraction workflow configuration concordance

The native-text hybrid experiment, independent text--style service, examined Patty image-based release and observed interface schema are separate evidence objects. Their methodological relation is described in the article; exact implementation-specific configurations retained below define the corresponding input/validation scope. These descriptions do not establish a deployed interchange or an additional execution.

### Configuration record 1

```latex
\paragraph{Implementation compatibility}
\label{sec:latestcode}
The independent text--style extraction service connects multimodal page processing to exercise classification. Its native-text and style-restoration mechanisms differ from the configuration evaluated in the hybrid publication \cite{lasheb2026hybrid}; these differences determine which published results can be assigned to the implementation. The author-shared distribution provides matching extraction source, while exact source versions and distribution concordance are specified in S2. A matched extraction-to-Patty run and reproduction of the published experiment remain unverified.

Native text and typography are recovered with PyMuPDF, whereas the publication describes PDFMiner. The service combines a page-level text--style map with detected illustrations and an annotated page in a request to \texttt{gemini-2.5-flash}. Unlike the published method, its postprocessing repairs generated JSON without implementing sequence-alignment style restoration; its generation call supplies no provider response schema, and an explicit crop-existence validator remains unverified. These differences affect fidelity and consistency checking, so the published scores cannot be assigned to this service without reproduction.

The service requires a JSON list for each requested page before classification and makes classified outputs available for download. Empty lists satisfy this check: page-output completeness does not establish exercise completeness. This extraction-to-classification path does not document a completed continuation into adaptation.

\paragraph{Patty image-based extraction path.}
The examined Patty release uses image-based extraction: a YOLO detector localizes illustrations, and \texttt{gemini-2.0-flash} receives a prompt and annotated page raster without native-text input. A typed parser validates the resulting French-field exercise array; additional fields are ignored, empty arrays can be valid, and only numbered records continue downstream. This differs materially from native-text anchoring. The interface's English-field version~3/CSV controls and the hybrid paper's text/style channel cannot be attributed to this call path \cite{lasheb2026hybrid,malinplatform}. S2, Extraction implementation details, retains rendering, crop-order and parser-preparation operations.
```

### Configuration record 2

```latex
Patty's extraction interface provides a versioned schema with English fields, including \texttt{instruction}, \texttt{labels}, \texttt{statement}, \texttt{hint}, \texttt{example} and \texttt{references} \cite{malinplatform}. Its extraction prompt requests exact copying from a native text table and uses the page image for boundaries and structure. This interface design applies source-text anchoring, while leaving the configuration of individual production runs unspecified; it does not establish that each run used the 2026 paper's configuration.
```
