from pathlib import Path
import re, json, hashlib, difflib

R = Path(r'C:\Users\lasheb\Documents\Malin Journal\journal-latex')
O = R/'state_of_the_art_revision'
P = R/'sections/literature.tex'
old = P.read_bytes().decode('utf-8')
assert old == (O/'baseline/sections/literature.tex').read_bytes().decode('utf-8')
new = old.replace('\\subsubsection{Positioning against document understanding and accessibility methods}',
                  '\\subsubsection{State of the art and methodological positioning}',1)

addition = r'''\paragraph{Educational classification and adaptation decisions}
Educational labels can describe a subject domain, cognitive demand, answer format or adaptation operation; these properties support different downstream decisions. A text-based approach to Bloom-level classification combines part-of-speech-weighted TF-IDF and word2vec to classify examination text by cognitive level \cite[Secs.~3--4,6]{mohammed2020bloom}. EduQuest instead provides question-format annotations alongside GPT-3.5-assigned cognitive-process and knowledge labels for educational question generation; the authors identify expert validation of the latter labels as outstanding \cite[Sec.~3.2; Appendix~B]{holl2024eduquest}. These studies make educational metadata usable, but their targets differ from choosing an accessible transformation of an existing exercise. MALIN's comparison of text, layout and image views addresses adaptation-category prediction \cite{lincker2023classification}; its evaluated fusion and implementation boundaries are detailed in Section~\ref{sec:classification}. A cognitive label characterizes the reasoning demand, while a format label constrains possible controls. Neither alone determines which changes preserve that demand for a particular learner.

\paragraph{Generative transformation and inspectable authoring}
Source-based transformation already extends beyond question generation. Learn Your Way personalizes textbook content and generates alternative presentations and assessments; its technical preprint reports expert appraisal and a randomized learning study on one chapter \cite[Secs.~2--6]{learnlm2025textbook}. This establishes a relevant approach to textbook augmentation, with an evaluation target distinct from preserving an existing exercise's response operation. Interactive authoring also benefits from representations that educators can inspect before accepting generated behavior. SimStep uses editable concept, scenario, learning-goal and interaction graphs to guide LLM-generated simulations, with teacher authoring and abstraction-fidelity evaluations \cite[Secs.~5--7]{kaputa2026simstep}. Its separation of conceptual consistency from executable behavior is relevant to reviewing generated educational resources. For Patty, the corresponding questions concern whether typed JSON retains the authorized activity and whether its rendered controls realize it (Sections~\ref{sec:adaptation}--\ref{sec:workflow}). These are methodological connections, not evidence of a shared representation or comparable accessibility outcomes.

'''
marker = '\\paragraph{Image descriptions and accessible task equivalence}'
assert new.count(marker)==1
new = new.replace(marker,addition.replace('\n','\r\n')+marker)

# Consolidate a defensive generic-model paragraph; preserve its substantive scope.
a = r'''LayoutLMv3 combines textual and visual pretraining through unified masking and a word--patch alignment objective \cite{layoutlmv3}. Such architectures support multimodal document learning, but their existence does not demonstrate automatic recovery of the pedagogical categories needed by MALIN. Nor does the MALIN literature establish that every newer document model is inferior to its chosen detector. Comparisons must be restricted to the models, annotations and test conditions actually evaluated.'''
b = r'''LayoutLMv3 combines textual and visual pretraining through unified masking and a word--patch alignment objective \cite{layoutlmv3}. These mechanisms support multimodal representations; recovering instructional roles and selecting adaptations remain task-specific evaluation questions. Their relevance to MALIN concerns the available evidence channels, not an unevaluated superiority claim over newer models.'''
assert new.count(a)==1;new=new.replace(a,b)

a = r'''Grammar-constrained decoding restricts generation to a formal output language \cite{geng2023}; post-generation schema checks instead accept or reject an existing body. Neither mechanism alone establishes preservation of source characters, image ownership or instructional intent. Web accessibility requirements such as keyboard operation and programmatically identifiable controls address another responsibility \cite{wcag22}. The transferable assessment must therefore check content, representation and interaction separately, rather than choose one parser as a universal solution. Versioned schemas and explicit validation vocabularies supply structural assertions, while migration and retained-field checks require a separate mapping contract \cite{jsonschemaval}.'''
b = r'''The combined methodological lesson is to distinguish document recovery, educational decisions and executable interaction. Grammar-constrained decoding restricts generation to a formal output language \cite{geng2023}; post-generation schema checks accept or reject an existing body. Neither establishes source-character preservation, image ownership or instructional intent. Keyboard operation and programmatically identifiable controls address functional access \cite{wcag22}; versioned schemas supply structural assertions, while migration and retained-field checks need an explicit mapping contract \cite{jsonschemaval}. MALIN's preservation methodology connects these established mechanisms by asking which source information and learner operation each transformation must retain or explicitly authorize. Its contribution is this cross-stage analysis and bounded verification, rather than novelty of parsing, fusion or generative authoring themselves.'''
assert new.count(a)==1;new=new.replace(a,b)

# Keep all existing table/figure/equation environments exactly, including citations.
blocks=lambda s:re.findall(r'\\begin\{(table\*?|figure\*?|equation\*?)\}.*?\\end\{\1\}',s,re.S)
assert blocks(old)==blocks(new)
for key in re.findall(r'\\cite\w*(?:\[[^\]]*\])*\{([^}]+)\}',old):assert '{'+key+'}' in new

bib = r'''

% Targeted educational classification and generative-authoring enhancement.
% Primary-source/version checks: state_of_the_art_revision/VERIFIED_PRIMARY_SOURCES.md.
@article{mohammed2020bloom,
  author = {Mohammed, Manal and Omar, Nazlia},
  title = {Question classification based on {Bloom's} taxonomy cognitive domain using modified {TF-IDF} and word2vec},
  journal = {PLOS ONE},
  volume = {15},
  number = {3},
  pages = {e0230442},
  year = {2020},
  doi = {10.1371/journal.pone.0230442}
}

@inproceedings{holl2024eduquest,
  author = {Holl, Oliver and Szolnoky Cunha, Filipe and Streuli, David and Laborie, Timoth{\'e}},
  title = {{EduQuest}: Lecture Texts and Questions for Higher Education},
  booktitle = {Proceedings of the 17th International Conference on Educational Data Mining},
  pages = {849--856},
  year = {2024},
  publisher = {International Educational Data Mining Society},
  doi = {10.5281/zenodo.12729970},
  url = {https://educationaldatamining.org/EDM2024/proceedings/2024.EDM-posters.97/index.html}
}

@misc{learnlm2025textbook,
  author = {{LearnLM Team, Google}},
  title = {Towards an {AI}-Augmented Textbook},
  year = {2025},
  doi = {10.48550/arXiv.2509.13348},
  url = {https://arxiv.org/abs/2509.13348v4},
  note = {Technical preprint, arXiv:2509.13348, version 4, 30 September 2025; PDF dated 1 October 2025}
}

@inproceedings{kaputa2026simstep,
  author = {Kaputa, Zoe and Rajaram, Anika and Feliciano, Vryan and Lyu, Zhuoyue and Agrawala, Maneesh and Subramonyam, Hariharan},
  title = {{SimStep}: Human-in-the-Loop Authoring of Interactive Educational Simulations Through Task-Level Abstractions},
  booktitle = {Proceedings of the 2026 CHI Conference on Human Factors in Computing Systems},
  year = {2026},
  pages = {1--34},
  publisher = {ACM},
  note = {Article 75},
  doi = {10.1145/3772318.3791514}
}
'''
B=R/'references.bib';oldbib=B.read_bytes().decode('utf-8')
assert oldbib==(O/'baseline/references.bib').read_bytes().decode('utf-8')
assert not any(k in oldbib for k in ['mohammed2020bloom','holl2024eduquest','learnlm2025textbook','kaputa2026simstep'])
P.write_bytes(new.encode('utf-8'));B.write_bytes((oldbib+bib.replace('\n','\r\n')).encode('utf-8'))
(O/'added_passages.tex').write_text(addition,encoding='utf-8')
delta=len(re.findall(r'\S+',new))-len(re.findall(r'\S+',old))
(O/'edit_scope.json').write_text(json.dumps({'changed_active_files':['sections/literature.tex','references.bib'],'related_work_net_whitespace_tokens':delta,'new_keys':['mohammed2020bloom','holl2024eduquest','learnlm2025textbook','kaputa2026simstep'],'table_2_identical':True},indent=2),encoding='utf-8')
print('Related-work enhancement applied; net whitespace-token change:',delta)
