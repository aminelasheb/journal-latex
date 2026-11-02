from pathlib import Path
import json,re,csv,unicodedata
R=Path(__file__).resolve().parents[1]; D=R/'analysis/reference_records'
C=json.loads((D/'crossref_results.json').read_text(encoding='utf-8'))
entries=[]
def add(key,kind,**kw):
 if 'type' in kw: kw['note']=kw.get('note','')+'; '+kw.pop('type')
 entries.append({'key':key,'type':kind,**kw})
def cross(key,kind,year,**extra):
 j=C[key]; assert 'error' not in j,key
 fields={'author':' and '.join(a.get('family','')+', '+a.get('given','') for a in j['author']), 'title':j['title'][0].replace('\xa0',' '),'year':str(year),'doi':j['DOI']}
 if j.get('container-title'):fields['journal' if kind=='article' else 'booktitle']=j['container-title'][0]
 for src,dst in [('page','pages'),('volume','volume'),('issue','number'),('publisher','publisher')]:
    if j.get(src):fields[dst]=re.sub(r'(?<=\d)[–-](?=\d)', '--', str(j[src]))
 fields.update(extra);add(key,kind,**fields)
add('anrmalin','misc',author='{Agence Nationale de la Recherche}',title='{MAnuels scoLaires INclusifs (MALIN), ANR-21-CE38-0014}',year='2021',url='https://anr.fr/Projet-ANR-21-CE38-0014',note='Project record, accessed 20 October 2026')
add('lincker2023model','inproceedings',author='Lincker, Élise and Pons, Olivier and Guinaudeau, Camille and Barbet, Isabelle and Dupire, Jérôme and Hudelot, Céline and Mousseau, Vincent and Huron, Caroline',title='{Layout- and Activity-based Textbook Modeling for Automatic PDF Textbook Extraction}',booktitle='Proceedings of the 5th International Workshop on Intelligent Textbooks (iTextbooks 2023)',series='CEUR Workshop Proceedings',volume='3444',pages='37--53',year='2023',url='https://hal.science/hal-04184895',note='HAL: hal-04184895; supplied PDF pp. 2--18')
cross('lincker2023classification','inproceedings',2023)
add('lincker2025thesis','phdthesis',author='Lincker, Élise',title="{Structuration, classification et génération automatiques pour l'accessibilité des manuels scolaires}",school='Conservatoire national des arts et métiers',year='2025',type='Doctoral dissertation',url='https://theses.hal.science/tel-05625126',note='NNT 2025CNAM0066; HAL deposit 18 May 2026; PDF pagination includes HAL cover')
cross('yadav2025','inproceedings',2025)
add('lasheb2025inforsid','inproceedings',author='Lasheb, Mohamed Amine and Pons, Olivier and Bekkouche, Mohammed and Barbet, Isabelle and Huron, Caroline',title="{De l'image à la représentation structurée: analyse et modélisation des manuels scolaires}",booktitle='Actes du congrès INFORSID 2025',year='2025',address='Pau, France',url='https://hal.science/hal-05106133',note='HAL: hal-05106133; final proceedings pagination not established in supplied copy')
cross('lasheb2025icalt','inproceedings',2025)
add('lasheb2026hybrid','inproceedings',author='Lasheb, Mohamed Amine and Pons, Olivier and Barbet, Isabelle and Huron, Caroline',title='{Hybrid Vision-Language Extraction for Inclusive and Accessible Educational Content}',booktitle='Digital Business and Intelligent Systems (DB\&IS 2026)',series='Communications in Computer and Information Science',volume='3085',pages='234--248',year='2026',publisher='Springer Nature Switzerland',doi='10.1007/978-3-032-30863-4_15',note='Publisher conference record verified; HAL: hal-05676837')
add('malinplatform','misc',author='{MALIN project}',title='{MALIN: working textbook extraction, classification and adaptation platform}',year='2026',url='https://malin.cahiersfantastiques.fr/',note='Access-controlled web interface inspected read-only on 20 October 2026; no inference batch submitted. Interface observation, not an experimental publication')
add('pacini2025','inproceedings',author='Pacini, Léa and Dupire, Jérôme and Barbet, Isabelle and Pons, Olivier and Huron, Caroline',title='{Modeling transcription process of educational documents for visually impaired students}',booktitle='AAATE 2025',year='2025',address='Nicosia, Cyprus',url='https://hal.science/hal-05042750',note='HAL author manuscript; body heading uses ``task'' instead of ``process''; final proceedings pagination not established')
add('pacini2023','inproceedings',author='Pacini, Léa and Dupire, Jérôme and Barbet, Isabelle and Pons, Olivier and Guinaudeau, Camille and Mousseau, Vincent and Hudelot, Céline and Huron, Caroline',title="{Textbook's accessibility for children with dyspraxia and visual disability}",booktitle='17th International Conference of the Association for the Advancement of Assistive Technology in Europe (AAATE 2023)',year='2023',url='https://hal.science/hal-04410340',note='Extended abstract; HAL: hal-04410340')
add('lincker2025alt','inproceedings',author='Lincker, Élise and Olamisan, Elisabeth and Pazakou, Theodora and Gouiffès, Michèle and Guinaudeau, Camille and Dufaux, Frédéric',title="{Accessibilité visuelle et éducation inclusive: Étude préliminaire sur la génération de textes alternatifs}",booktitle='Actes de l\'atelier Intelligence Artificielle générative et ÉDUcation (IA-ÉDU 2025)',pages='1--9',year='2025',url='https://ia-edu.lis-lab.fr/doc/Actes_IA_EDU_2025.pdf')
cross('ad2at2025','inproceedings',2025)
cross('gomez2020','article',2020)
add('cartable2022','techreport',author='{Le Cartable Fantastique}',title='{Les Fantastiques Exercices de mathématiques cycles 2 et 3: rapport final}',institution='Le Cartable Fantastique',number='Dossier 00000809',year='2022',month='January',note='CNSA final report supplied in the documentary corpus, PDF pp. 1--28')
add('layoutlmv3','inproceedings',author='Huang, Yupan and Lv, Tengchao and Cui, Lei and Lu, Yutong and Wei, Furu',title='{LayoutLMv3: Pre-training for Document AI with Unified Text and Image Masking}',booktitle='Proceedings of the 30th ACM International Conference on Multimedia',pages='4083--4091',year='2022',doi='10.1145/3503161.3548112',note='Conference metadata checked against DBLP and arXiv:2204.08387')
cross('doclaynet','inproceedings',2022)
add('publaynet','inproceedings',author='Zhong, Xu and Tang, Jianbin and Jimeno Yepes, Antonio',title='{PubLayNet: Largest Dataset Ever for Document Layout Analysis}',booktitle='2019 International Conference on Document Analysis and Recognition (ICDAR)',pages='1015--1022',year='2019',doi='10.1109/ICDAR.2019.00166',url='https://arxiv.org/abs/1908.07836')
cross('docbank','inproceedings',2020)
add('m6doc','inproceedings',author='Cheng, Huiyu and Zhang, Peirong and Wu, Sihang and Zhang, Jiaxin and Zhu, Qiyuan and Xie, Zecheng and Li, Jing and Ding, Kai and Jin, Lianwen',title='{M6Doc: A Large-Scale Multi-Format, Multi-Type, Multi-Layout, Multi-Language, Multi-Annotation Category Dataset for Modern Document Layout Analysis}',booktitle='Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition',pages='15138--15147',year='2023',url='https://openaccess.thecvf.com/content/CVPR2023/papers/Cheng_M6Doc_A_Large-Scale_Multi-Format_Multi-Type_Multi-Layout_Multi-Language_Multi-Annotation_Category_Dataset_CVPR_2023_paper.pdf')
add('omnidocbench','inproceedings',author='Ouyang, Linke and Qu, Yuan and Zhou, Hongbin and Zhu, Jiawei and Zhang, Rui and Lin, Qunshu and Wang, Bin and Zhao, Zhiyuan and Jiang, Man and Zhao, Xiaomeng and Shi, Jin and Wu, Fan and Chu, Pei and Liu, Minghao and Li, Zhenxiang and Xu, Chao and Zhang, Bo and Shi, Botian and Tu, Zhongying and He, Conghui',title='{OmniDocBench: Benchmarking Diverse PDF Document Parsing with Comprehensive Annotations}',booktitle='Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition',pages='24838--24848',year='2025',url='https://openaccess.thecvf.com/content/CVPR2025/html/Ouyang_OmniDocBench_Benchmarking_Diverse_PDF_Document_Parsing_with_Comprehensive_Annotations_CVPR_2025_paper.html')
for key,arxiv,year in [('docling','2408.09869',2024),('mineru','2509.22186',2025)]:
 j=json.loads((D/f'{key}_meta.json').read_text(encoding='utf-8'))
 authors=j['citation_author']
 # arXiv citation authors already use Family, Given ordering.
 add(key,'misc',author=' and '.join(authors),title='{'+j['citation_title'][0]+'}',year=str(year),doi='10.48550/arXiv.'+arxiv,url='https://arxiv.org/abs/'+arxiv,note='arXiv preprint, version 1; not represented here as a peer-reviewed journal article')
cross('kapur2024','inproceedings',2024,title="{Reference-Based Metrics Are Biased Against Blind and Low-Vision Users' Image Description Preferences}")
add('w3cimages','misc',author='{W3C Web Accessibility Initiative}',title='{Images Tutorial}',year='2026',url='https://www.w3.org/WAI/tutorials/images/',note='Updated 8 April 2026; accessed 20 October 2026')
assert len(entries)==25,len(entries)
def clean(v):
 v=str(v).replace('\xa0',' ').replace('–','--').replace('’',"'").replace('�',"'")
 v=re.sub(r'(?<!\\)&',r'\\&',v)
 accents={'é':"{\\'e}",'É':"{\\'E}",'è':'{\\`e}','È':'{\\`E}','à':'{\\`a}','À':'{\\`A}','ê':'{\\^e}','Ê':'{\\^E}','ô':'{\\^o}','î':'{\\^i}','ï':'{\\"i}','ë':'{\\"e}','ç':'{\\c{c}}','Ç':'{\\c{C}}','ü':'{\\"u}','ö':'{\\"o}','ä':'{\\"a}'}
 v=''.join(accents.get(c,c) for c in v)
 return v
bib=['% Verified-source bibliography. No DOI has been inferred. See analysis/verified_references.csv.\n']
for e in entries:
 bib.append('@'+e['type']+'{'+e['key']+',\n'+',\n'.join('  '+k+' = {'+clean(v)+'}' for k,v in e.items() if k not in ['key','type'])+'\n}\n')
(R/'references.bib').write_text('\n'.join(bib),encoding='utf-8')
(D/'bibliography_entries.json').write_text(json.dumps(entries,ensure_ascii=False,indent=2),encoding='utf-8')
with (R/'analysis/verified_references.csv').open('w',encoding='utf-8-sig',newline='') as f:
 fields=['key','title','authors','year','type','doi','primary_verification','status','access_date','limitations']
 w=csv.DictWriter(f,fieldnames=fields);w.writeheader()
 for e in entries:
  source=('Crossref record saved in analysis/reference_records/'+e['key']+'.json') if e['key'] in C and 'error' not in C[e['key']] else e.get('url',('https://doi.org/'+e['doi'] if e.get('doi') else 'Supplied source PDF'))
  if e['key']=='lasheb2026hybrid':source='https://link.springer.com/chapter/10.1007/978-3-032-30863-4_15; supplied P13 pp.1-16'
  w.writerow({'key':e['key'],'title':e['title'],'authors':e['author'],'year':e['year'],'type':e['type'],'doi':e.get('doi',''),'primary_verification':source,'status':'Source identity verified; publication status as explicitly labelled','access_date':'2026-10-20','limitations':e.get('note','')})
print('Written',len(entries),'verified-source entries')
