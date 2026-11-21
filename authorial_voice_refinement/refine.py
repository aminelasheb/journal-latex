from pathlib import Path
import json
R=Path(__file__).resolve().parent.parent; Q=Path(__file__).resolve().parent
edits=[
('The paper evaluates four VLM configurations over 100 pages and 791 exercises from five publishers.',
 'The four VLM configurations were evaluated over 100 pages and 791 exercises from five publishers.',
 'Make the evaluated configurations the subject; the surrounding published-method context and original population remain explicit.'),
(r'Lincker distinguishes two classification targets: a \emph{pedagogical operation} describes what the learner is asked to do, whereas an \emph{adaptation category} specifies how the exercise can be presented and answered, particularly when handwriting or visual organization creates a barrier.',
 r'Exercise classification addresses two complementary targets: a \emph{pedagogical operation} describes what the learner is asked to do, whereas an \emph{adaptation category} specifies how the exercise can be presented and answered, particularly when handwriting or visual organization creates a barrier.',
 'Lead with the scientific distinction; the same Lincker citation and exact section/appendix locators remain in the paragraph.'),
(r'A matching activity may use choice controls: the thesis groups \texttt{Associe} within CM rather than defining a separate matching-widget family.',
 r'A matching activity may use choice controls: \texttt{Associe} belongs to CM rather than a separate matching-widget family.',
 'Explain the same source-defined family membership directly; retain the existing Figure4.3 citation in this paragraph.'),
(r'Table~4.1 of the thesis makes the distinction concrete through two visually similar sentence-completion tasks \cite[Sec.~4.2; Table~4.1]{lincker2025thesis}.',
 r'Two visually similar sentence-completion tasks make this distinction concrete \cite[Sec.~4.2; Table~4.1]{lincker2025thesis}.',
 'Make the documented tasks the subject; preserve the identical citation and exact table locator.'),
(r'A complementary example in Appendix~D uses \texttt{Echange} to turn a task asking learners to put supplied words in order into manipulable word units \cite[Appendix~D, Table~D.1]{lincker2025thesis}.',
 r'For a task asking learners to put supplied words in order, the \texttt{Echange} adaptation presents the words as manipulable units \cite[Appendix~D, Table~D.1]{lincker2025thesis}.',
 'Describe the adaptation mechanism directly while retaining the source-specific AppendixD citation.'),
('The examples page pairs adapted JSON with rendered interactions, including editable swappable units for sentence construction.',
 'Adapted JSON is paired with rendered interactions, including editable swappable units for sentence construction.',
 'Remove page-centered narration without adding a platform capability, deployment claim or claim of new execution; the same interface citation supports the paragraph.')]
p=R/'sections/components.tex'; before=p.read_text(encoding='utf-8'); after=before
records=[]
for old,new,why in edits:
 assert after.count(old)==1,old; after=after.replace(old,new,1); records.append(dict(file='sections/components.tex',old=old,new=new,reason=why))
p.write_text(after,encoding='utf-8',newline='\n')
(Q/'sentence_changes.json').write_text(json.dumps(records,indent=2,ensure_ascii=False),encoding='utf-8')
print('Six sentence-level edits in one section file; surrounding paragraphs and all citation commands retained.')
