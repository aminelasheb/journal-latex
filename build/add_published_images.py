from pathlib import Path
import sys,json,shutil,hashlib,re,csv
R=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(R/'build/deps'))
import fitz
from PIL import Image

archive=R/'build/before_published_images_2026-10-21'
archive.mkdir(exist_ok=True)
for name in ['main.tex','MALIN_Journal.pdf','sections/evolution.tex','sections/workflow.tex','sections/frontmatter.tex']:
 dest=archive/name;dest.parent.mkdir(parents=True,exist_ok=True)
 if not dest.exists():shutil.copyfile(R/name,dest)
manifest=json.loads((R/'analysis/corpus_manifest.json').read_text(encoding='utf-8'))
assets=[
 {'id':'published_original_exercise','source':'P16','page':3,'figure':'Figure 1(a)','rect':[101,351,320,421],'description':'Original fill-in-the-blank exercise displayed in the publication','license':'CC BY 4.0 stated on PDF pp.1–2; no separate exclusion identified for this figure'},
 {'id':'published_adapted_exercise','source':'P16','page':3,'figure':'Figure 1(b)','rect':[324,350,475,421],'description':'Published screenshot of the adapted multiple-choice interaction','license':'CC BY 4.0 stated on PDF pp.1–2; no separate exclusion identified for this figure'},
 {'id':'published_annotation_interface','source':'P10','page':11,'figure':'Figure 9','rect':[126,150,469,354],'description':'Published screenshot of exercise annotation for classification','license':'CC BY 4.0 stated on HAL cover, PDF p.1; underlying textbook content retains third-party rights'},
 {'id':'published_extraction_json','source':'P10','page':10,'figure':'Figure 8','rect':[126,244,469,326],'description':'Published screenshot of an extraction/structuring JSON output','license':'CC BY 4.0 stated on HAL cover, PDF p.1'}]
reuse=R/'extracted_figures/selected_for_manuscript';reuse.mkdir(exist_ok=True)
for a in assets:
 rec=next(x for x in manifest if x['id']==a['source'])
 src=R.parent/rec['file'];assert hashlib.sha256(src.read_bytes()).hexdigest()==rec['sha256']
 doc=fitz.open(src);page=doc[a['page']-1];rect=fitz.Rect(a['rect'])
 # Preserve the source PDF drawing operations in the crop; no image synthesis or retouching.
 out=fitz.open();p=out.new_page(width=rect.width,height=rect.height)
 p.show_pdf_page(p.rect,doc,a['page']-1,clip=rect)
 pdf=R/'figures'/f"{a['id']}.pdf";out.save(pdf,garbage=4,deflate=True);out.close()
 # High-resolution inspection image is separate from the editable/vector source crop.
 png=R/'figures'/f"{a['id']}.png"
 page.get_pixmap(matrix=fitz.Matrix(3,3),clip=rect,alpha=False).save(png)
 shutil.copyfile(pdf,reuse/pdf.name);shutil.copyfile(png,reuse/png.name)
 a.update({'source_file':rec['file'],'source_sha256':rec['sha256'],'crop_pdf':str(pdf),'preview_png':str(png),'changes':'Cropped to the original panel; no retouching, text rewriting or generative content.'})

(R/'analysis/reused_figure_manifest.json').write_text(json.dumps(assets,ensure_ascii=False,indent=2),encoding='utf-8')
with (R/'analysis/reused_figures_rights.csv').open('w',encoding='utf-8-sig',newline='') as f:
 fields=['id','source','page','figure','description','license','changes','source_file','source_sha256','crop_pdf']
 w=csv.DictWriter(f,fieldnames=fields,extrasaction='ignore');w.writeheader();w.writerows(assets)

def put(path,s): (R/path).write_text(s.strip()+'\n',encoding='utf-8')
e=(R/'sections/evolution.tex').read_text(encoding='utf-8')
insert=r'''
Figure~\ref{fig:publishedextraction} provides actual screenshots from this visual predecessor. The annotation interface records the semantic regions used to prepare classification data, while the JSON example shows the serialization of recovered exercise fields \cite{lasheb2025inforsid}. They illustrate two different source examples. Annotation, extraction and subsequent prediction should remain distinguishable: the screenshot of the annotation interface is not a new detector evaluation. Together, the panels make concrete why both region membership and typed textual fields are needed downstream.

\begin{figure}[htbp]
\centering
{\small\bfseries (a) Published annotation interface\par}\smallskip
\includegraphics[width=.94\linewidth]{figures/published_annotation_interface.pdf}
\par\medskip
{\small\bfseries (b) Published extraction/structuring output\par}\smallskip
\includegraphics[width=.94\linewidth]{figures/published_extraction_json.pdf}
\caption{Actual screenshots from the earlier visual-processing work: (a) annotation for classification; (b) a structured JSON output. Reproduced from Lasheb et al. \cite[Fig.~9, PDF p.~11; Fig.~8, PDF p.~10]{lasheb2025inforsid}, \textcopyright~2025 the authors, under \href{https://creativecommons.org/licenses/by/4.0/}{CC BY 4.0}, as stated in the supplied HAL version. Panels were cropped from their source pages and arranged vertically; the screenshot contents were not altered. Embedded textbook content retains its third-party rights. These are published illustrations of the 2025 route, not new outputs of the 2026 hybrid experiment.}
\label{fig:publishedextraction}
\end{figure}
'''
needle='\\subsubsection{Why the latest route combines evidence channels}'
assert needle in e;e=e.replace(needle,insert+'\n'+needle)
put('sections/evolution.tex',e)

w=(R/'sections/workflow.tex').read_text(encoding='utf-8')
start=w.index('The adaptation must preserve the distinction')
end=w.index('The learner-facing output is therefore more than an HTML transcription.',start)
w=w[:start]+r'''
The adaptation must preserve the distinction between the operation being learned and the motor action used to express a response. Figure~\ref{fig:workedexample} reproduces the real original/adapted pair published by Lincker et al. \cite{lincker2023model}. A fill-in-the-blank exercise asks the learner to choose between the French forms ``on'' and ``ont''. The adapted version exposes a choice control at the response position, avoiding the need to copy and complete the entire sentence by hand. The contrast makes the role of an adaptation category concrete: it determines an interaction pattern, while the grammatical decision remains with the learner.

\begin{figure}[htbp]
\centering
\begin{minipage}[t]{.57\linewidth}
\centering\small\textbf{(a) Published original exercise}\par\medskip
\includegraphics[width=\linewidth]{figures/published_original_exercise.pdf}
\end{minipage}\hfill
\begin{minipage}[t]{.40\linewidth}
\centering\small\textbf{(b) Published adapted interaction}\par\medskip
\includegraphics[width=\linewidth]{figures/published_adapted_exercise.pdf}
\end{minipage}
\caption{Real exercise/adaptation pair reproduced from Lincker et al. \cite[Fig.~1, p.~38; supplied PDF p.~3]{lincker2023model}, \textcopyright~2023 the authors, under \href{https://creativecommons.org/licenses/by/4.0/}{CC BY 4.0}. The source instruction is ``Complete the sentences using on or ont''. Panels were cropped from the source page and given English panel labels; their contents were not changed. The original/adapted example illustrates the target interaction and is not presented as a newly generated output, a complete-pipeline test or a learner-effect result. Underlying educational content retains its original rights.}
\label{fig:workedexample}
\end{figure}

The extraction stage must preserve the response items and available forms; classification must route the exercise to a compatible completion pattern; adaptation must place the controls at the intended response positions. The published screenshot illustrates the output demand that motivates this dependency. It does not show an automatic trace through every current module, so the need for a versioned full-chain example remains.

'''+w[end:]
put('sections/workflow.tex',w)

f=(R/'sections/frontmatter.tex').read_text(encoding='utf-8')
f=f.replace('{\\small Literature and platform inspection: 20 October 2026\\par}','{\\small Literature and platform inspection: 20 October 2026; visual revision: 21 October 2026\\par}')
put('sections/frontmatter.tex',f)

d=(R/'sections/declarations.tex').read_text(encoding='utf-8')
d=d.replace('The diagrams are explanatory syntheses, not generated experimental images.','The original vector diagrams are explanatory syntheses, not generated experimental images. The reproduced screenshots and exercise panels were extracted from the cited supplied publications, without generative editing; their sources and stated licences are identified in the captions.')
put('sections/declarations.tex',d)

audit=R/'build/audit_manuscript.py';s=audit.read_text(encoding='utf-8')
s=s.replace("tables=len(re.findall(r'\\\\begin\\{table\\}',tex))", "tables=len(re.findall(r'\\\\begin\\{table\\}',tex))\nfigure_count=len(re.findall(r'\\\\begin\\{figure\\}',tex))+1\nimage_assets=re.findall(r'\\\\includegraphics(?:\\[[^\\]]*\\])?\\{([^}]+)\\}',tex)")
s=s.replace("'figure_inputs':figs,'table_count':tables,'total_figure_and_table_elements':len(figs)+tables,", "'figure_inputs':figs,'figure_count_including_graphical_abstract':figure_count,'published_image_assets':image_assets,'missing_image_assets':[p for p in image_assets if not (R/p).is_file()],'table_count':tables,'total_figure_and_table_elements':figure_count+tables,")
audit.write_text(s,encoding='utf-8')

put('analysis/published_images_revision.md',r'''
# Images réelles intégrées — 21 octobre 2026

À la demande de l’utilisateur, quatre panneaux visuels ont été extraits des PDF originaux et intégrés en deux figures composées :

1. P10, INFORSID 2025, figure 9, page PDF11 : interface d’annotation réelle, avec régions de manuel et choix d’annotation.
2. P10, figure8, page PDF10 : capture réelle d’une sortie JSON d’extraction/structuration.
3. P16, iTextbooks 2023, figure1(a), page PDF3 / article p38 : exercice original.
4. P16, figure1(b), même page : capture réelle de l’adaptation à choix multiples.

Les crops PDF conservent les objets du fichier source. Les PNG sont des rendus haute résolution pour contrôle. Aucun contenu n’a été généré, retouché ou reconstruit. Les nouveaux labels anglais et la disposition des panneaux sont explicités dans les légendes. Les empreintes SHA-256 sources sont consignées et vérifiées.

## Licences et réserves

P10 indique CC BY4.0 sur la couverture HAL. P16 indique CC BY4.0 sur la couverture et sur la première page scientifique (copyright des auteurs). Les légendes attribuent auteur/source/figure/page, lient https://creativecommons.org/licenses/by/4.0/ et indiquent les modifications de cadrage/disposition. La licence de l’article ne doit pas être interprétée comme une nouvelle autorisation globale sur l’intégralité des manuels inclus dans ses exemples : les droits des contenus pédagogiques tiers restent réservés et doivent être confirmés pour la soumission finale. Aucune exclusion spécifique de ces figures n’a été identifiée dans les pages sources inspectées.

Les illustrations de P13 (tous droits réservés) et la capture de la thèse (HAL Authorization, sans licence de réutilisation établie) ne sont pas reproduites. Elles restent disponibles pour examen; une inclusion future nécessite une autorisation adaptée. Aucun message de demande de permission n’a été envoyé.

## Limites scientifiques

La capture P10 est celle de l’annotation pour classification, pas une prédiction du détecteur mesurée ici. Le JSON P10 montre un autre exemple source, pas la sortie exacte de la page d’annotation affichée. Le couple P16 illustre une adaptation cible publiée, sans prouver qu’elle a été générée automatiquement par la version actuelle. Ces images ne sont ni des expériences nouvelles ni des résultats des 791 exercices de P13.

Le schéma pédagogique inventé pour la version précédente est remplacé dans le manuscrit par la paire publiée P16. Son fichier source est conservé dans le dossier des figures mais n’est plus inclus. Les cinq schémas originaux restants apportent la synthèse; les deux nouvelles figures apportent des illustrations réelles. Avec trois tableaux, le document comporte dix éléments graphiques au total.
''')

# Supersede statements in analysis that said no reproduced figure was included.
p=R/'analysis/figure_review_and_rights.md';s=p.read_text(encoding='utf-8')
s='''# Figures et droits — état révisé le 21 octobre 2026\n\n**Le manuscrit contient désormais des images réelles des publications.** Voir `published_images_revision.md`, `reused_figures_rights.csv` et `reused_figure_manifest.json` pour les quatre panneaux, leurs crops, sources, empreintes et licences.\n\nCinq schémas originaux restent intégrés; le schéma inventé `worked_example.tikz` est remplacé par la paire originale/adaptée de P16. Une figure réelle P10 montre l’interface d’annotation et un exemple distinct de JSON. Sept figures au total, graphical abstract compris, et trois tableaux. Les fichiers antérieurs sont conservés pour traçabilité, sans autorisation de réutilisation implicite.\n\nLes images P10/P16 portent le crédit et la licence CC BY4.0 constatée dans les PDF. La portée des droits sur le matériel pédagogique tiers reste à confirmer pour soumission publique. Les éléments tous droits réservés de P13, la thèse et la capture du site ne sont pas intégrés faute de permission de reproduction établie.\n\nLes 556 pages des 28 PDF ont été rendues pour examen; aucune source originale n’a été modifiée. Les PNG haute résolution contrôlent les crops PDF; ils ne sont pas issus d’une génération ou retouche IA.\n'''
put('analysis/figure_review_and_rights.md',s)
p=R/'analysis/contribution_audit.md';s=p.read_text(encoding='utf-8')
s=s.replace("- L’exemple illustré du papier est entièrement rédigé et dessiné pour expliquer la transformation. Il ne représente pas une sortie réelle du modèle ni une observation expérimentale.","- L’exemple dessiné de la version précédente a été remplacé le 21/10/2026 par la paire originale/adaptée publiée dans P16; deux captures réelles de P10 sont ajoutées. Ce sont des illustrations antérieures attribuées, pas des sorties nouvelles de l’implémentation actuelle.")
s=s.replace('six schémas vectoriels originaux','cinq schémas vectoriels originaux et deux figures composées de panneaux publiés')
s=s.replace('six illustrations originales','cinq illustrations originales et deux figures reproduites avec attribution')
put('analysis/contribution_audit.md',s)
p=R/'analysis/claim_source_ledger.csv';records=list(csv.DictReader(p.open(encoding='utf-8-sig')))
for row in records:
 if row['claim_id']=='C11':row.update({'claim':'Published original/adapted exercise, with choice interaction','source_key':'lincker2023model','locator':'P16 Figure1(a/b), PDF p3 / article p38','status':'Already published','scope':'Reproduced with attribution; no newly generated adaptation or learner trial'})
records.append({'claim_id':'C12','claim':'Real annotation interface and separate JSON output from visual predecessor','source_key':'lasheb2025inforsid','locator':'P10 Figures9/8, PDF pp11/10','status':'Already published','scope':'Reproduced screenshots; distinct examples; not DBIS2026 evaluation outputs'})
with p.open('w',encoding='utf-8-sig',newline='') as f:
 writer=csv.DictWriter(f,fieldnames=list(records[0]));writer.writeheader();writer.writerows(records)
print('Four actual source panels extracted, credited and included as two compound figures.')
