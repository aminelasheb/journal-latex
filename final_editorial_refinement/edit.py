from pathlib import Path
import json
R=Path(__file__).resolve().parent.parent; Q=Path(__file__).resolve().parent
edits={
'sections/components.tex':[
('The reported text fields include instruction, labels, statement, hint, example and references.','These text fields include instruction, labels, statement, hint, example and references.','Remove unnecessary documentary qualification within the already identified published architecture.'),
('When native text is unavailable, the reported route uses the visual model for recognition and structuring.','When native text is unavailable, the image-based route uses the visual model for recognition and structuring.','Name the input condition directly; retain the separate fidelity requirement.'),
(r'The thesis starts from 36 adaptation categories and retains 33 after excluding \texttt{NonAdaptable}, \texttt{Atypique} and the very rare \texttt{EchangeLettre} class; multi-label exercises are also excluded from its single-label experiment. Its distinct operation corpus contains 3,301 exercises in 16 classes',r'The adaptation taxonomy initially comprises 36 categories, with 33 retained after excluding \texttt{NonAdaptable}, \texttt{Atypique} and the very rare \texttt{EchangeLettre} class; multi-label exercises are also excluded from this single-label experiment. The distinct operation corpus contains 3,301 exercises in 16 classes','Lead with the taxonomy and corpus rather than the thesis; preserve every filter, count, citation and distinction from the published32-class study.'),
('The examples above make the category a decision between recovered content and generated interaction.','These examples show why category selection links recovered content to generated interaction.','Replace awkward decision-between wording with the same cross-stage relationship.'),
('It describes requests, preparation, retrieval, adaptation choices, verification, delivery and feedback.','The transcription workflow encompasses requests, preparation, retrieval, adaptation choices, verification, delivery and feedback.','Make the studied workflow the subject; keep explicit attribution to the2025 study and its participants.'),
(r'The thesis representation uses names such as \texttt{multipleChoiceInput}, whereas the platform interface uses \texttt{multipleChoicesInput}. The names belong to distinct representation versions.',r'Distinct representation versions use \texttt{multipleChoiceInput} and, in the platform interface, \texttt{multipleChoicesInput}.','Explain the exact schema-name distinction directly; preserve the requirement for stated versions/conversion rules and avoid claiming a verified converter.'),
('rather than inheriting whichever configuration is current at inspection time.','rather than inheriting whichever configuration is current at retrieval time.','Describe record retrieval rather than external inspection; preserve concrete settings/model provenance.')],
'sections/evaluation.tex':[
('These source-reported results do not isolate model architecture under identical prompting.','These published results do not isolate model architecture under identical prompting.','Keep prior-publication status without repetitive source-analysis language.'),
("The paper's composite score is",'The extraction comparison uses the composite score','Introduce the unchanged equation through its scientific purpose and original comparison.'),
('The weights are explicitly described as heuristic','The weights are heuristic','State the same property directly, with the identical supporting citation.'),
('The thesis proposes comparing adapted content and reformulated instructions against 918 manually adapted exercises from a CM1 textbook excluded from model training','A previously proposed evaluation compares adapted content and reformulated instructions against 918 manually adapted exercises from a CM1 textbook excluded from model training','Retain previous-proposal status and the exact citation; the following sentence still states that completed results are unavailable.')]
}
ledger=[]
for file,items in edits.items():
 p=R/file; text=p.read_text(encoding='utf-8')
 for old,new,why in items:
  assert text.count(old)==1,old; text=text.replace(old,new,1); ledger.append(dict(file=file,old=old,new=new,reason=why))
 p.write_text(text,encoding='utf-8',newline='\n')
(Q/'changes.json').write_text(json.dumps(ledger,indent=2,ensure_ascii=False),encoding='utf-8')
print(len(ledger),'local editorial substitutions applied; no supplementary or scientific additions.')
