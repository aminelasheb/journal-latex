from pathlib import Path
import re
R=Path(__file__).resolve().parents[1]
def replace(file,old,new):
 p=R/file;s=p.read_bytes().decode('utf-8');assert s.count(old)==1,(file,old[:80]);p.write_bytes(s.replace(old,new).encode('utf-8'))

replace('sections/frontmatter.tex',
'Published studies and a local S1/S2 candidate; exact source contracts and textbook-derived archives require authorized access. No public deposit is claimed.',
'Author-shared extraction/classification distribution; Patty access by authorized request; S1/S2 local candidate and protected inputs as specified under Data and code availability.')

replace('sections/review_design.tex',
'The software evidence is a privately frozen, content-addressed selection of 33 files,',
'The software evidence is a frozen, content-addressed selection of 33 files,')
replace('sections/review_design.tex',
'Platform observations corroborate visible controls only \\cite{malinplatform}.',
'Platform observations corroborate visible controls only \\cite{malinplatform}. Static archive inspection identifies the extraction subset in the author-shared distribution; it does not execute its inference or extend the historical Patty evidence. S2 records resource hashes, access conditions and the scope of the inspected artifacts.')

replace('sections/preparation.tex',
'Each record retains source identity/version, input condition, chosen mechanism, transformation, reference comparator, normalization policy, outcome and unsupported claims. Table~\\ref{tab:pattycontracts} gives the eight decision rules; S1 specifies their full evidence records and worked application. Fail blocks the affected use; missing evidence yields undetermined, rather than a presumed pass. D2 owns authorization of pedagogical changes and D7 checks their rendered realization.',
'Each record retains source identity/version, input condition, chosen mechanism, transformation, reference comparator, normalization policy, outcome and unsupported claims. Table~\\ref{tab:pattycontracts} gives the eight decision rules; S1 supplies their evidence requirements, operations, decision conditions, uncertainty resolution and blank assessment record. D2 compares source roles, protected information and the required learner operation with an explicitly authorized adaptation; qualified judgment is needed for pedagogical equivalence. D4 separates deterministic asset checks from task-aware visual assessment. D7 distinguishes JSON validity, rendering, functional interaction, scoped access checks and pedagogical equivalence. D8 links the reviewed revision, reviewer authority and policy to the exported revision and omissions; it does not assume an enforced Patty gate.')

marker='The default is exact Unicode code-point, list-order and key-presence equality:'
p=R/'sections/preparation.tex';s=p.read_bytes().decode('utf-8');assert s.count(marker)==1
add='For required checks, an established fail prevents a global pass; pass requires all applicable mandatory checks to pass. Missing mandatory evidence yields undetermined when no failure is established. Non-applicability needs a recorded source-specific justification, and adjudication retains evidence, assessor role, reasons and output version. These are operational decision rules, not a validated pedagogical score. Protected-field comparison applies across generation as well as extraction, with authorized changes recorded under D2 and model/prompt/settings provenance retained alongside the selected output. No new generation, expert or browser check is claimed here.\r\n\r\n'
s=s.replace(marker,add+marker);p.write_bytes(s.encode('utf-8'))

replace('sections/latest_implementation.tex',
'The source selection and dependencies are preserved privately; external access and redistribution require authorization.',
'The extraction subset is also present in the author-shared distribution: its selected source hashes match the frozen manifest. This provides access to those implementation bytes, without establishing a matched extraction-to-Patty run or reproducing the published experiment.')

replace('sections/discussion.tex',
'The reviewed repositories provide evidence of development, but a link alone does not establish that all dependencies, weights and configuration files required for reproduction are available and consistent. Cloud model names can also denote changing services. Each evaluation should preserve exact model identifiers, dates, generation settings and raw outputs, together with a statement of which artefacts can be shared. Backend performance cannot be inferred from repository availability.',
'The author-shared distribution improves component availability: static inspection identifies a Linux/amd64 image with extraction/classification source, local model assets, dependencies and launch instructions. Its Gemini extraction still requires an authorized online service, and no runtime or benchmark replay was performed. The archive supplies neither a matched Patty trace nor the protected evaluation data. Cloud services can change despite stable model names; reproduction therefore also requires model identifiers, dates, generation settings and raw outputs. S1/S2 distinguish available bytes, documented commands and executed verification, rather than infer performance from a download link.')

replace('sections/declarations.tex',
'No third-party source or textbook-derived body is redistributed in the candidate, and no public deposit or granted access is asserted. The access matrix specifies exact file/hash requests and rights-review steps. External distribution arrangements and a responsible institutional contact are not established. Historical predictions and generation/review provenance remain unavailable. The reference source is identified by commit \\texttt{9bc8e7e} \\cite{pattyaudit}, without assuming the external repository link currently grants access.',
'No third-party source or textbook-derived body is redistributed in the local S1/S2 candidate; it is not contained in the extraction archive. The author-shared resource folder, \\url{https://drive.google.com/drive/folders/1S4MBnW-Exwaor4kuihu_W1AoNvw4HWa7}, is link-readable and contains \\texttt{malin-extraction-1.0.0.zip} and an access notice. Static inspection verifies an OCI/Docker image, application source, detector/classifier assets, Compose configuration and instructions; hashes and component/access records are supplied in S2. The image contains a credential store requiring removal and credential rotation before redistribution or independent reuse. Patty platform credentials are available on authorized request; its private source requires a collaborator invitation from the authors. The historical reference remains commit \\texttt{9bc8e7e} \\cite{pattyaudit}. Local S1/S2 distribution, protected inputs and licensing require separate authorization; historical predictions and generation/review provenance remain unavailable. These resources do not establish unrestricted reproducibility or latest-extractor-to-Patty integration.')
print('Focused manuscript changes applied; Abstract, state of the art, results and Table 3 untouched.')
