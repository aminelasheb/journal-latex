from pathlib import Path
import hashlib, json, re, sys
from pypdf import PdfReader

root=Path(r'C:\Users\lasheb\Documents\Malin Journal')
out=root/'journal-latex'
txt=out/'analysis'/'fulltext'; txt.mkdir(exist_ok=True)
records=[]
for n,p in enumerate(sorted(root.glob('*.pdf')),1):
    rid=f'P{n:02d}'
    r=PdfReader(p)
    pages=[]
    for i,page in enumerate(r.pages,1):
        try: t=page.extract_text(extraction_mode='plain') or ''
        except Exception as e: t=f'EXTRACTION ERROR: {e}'
        pages.append(t)
    data={'id':rid,'file':p.name,'pages':len(pages),'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),
          'metadata':{str(k):str(v) for k,v in (r.metadata or {}).items()},
          'page_chars':[len(x) for x in pages], 'low_text_pages':[i+1 for i,x in enumerate(pages) if len(x.strip())<80]}
    (txt/f'{rid}.txt').write_text('\n\n'.join(f'===== {rid} PDF PAGE {i} =====\n{t}' for i,t in enumerate(pages,1)),encoding='utf-8')
    (txt/f'{rid}.json').write_text(json.dumps(pages,ensure_ascii=False),encoding='utf-8')
    records.append(data)
    print(rid,len(pages),p.name,flush=True)
(out/'analysis'/'corpus_manifest.json').write_text(json.dumps(records,ensure_ascii=False,indent=2),encoding='utf-8')
