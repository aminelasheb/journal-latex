from pathlib import Path
import sys,json,re,hashlib
R=Path(__file__).resolve().parents[1];sys.path.insert(0,str(R/'build/deps'))
import fitz
from PIL import Image,ImageDraw
out=R/'build'/'qa';out.mkdir(exist_ok=True)
doc=fitz.open(R/'MALIN_Journal.pdf'); text=[];issues=[]
for i,page in enumerate(doc,1):
 page.get_pixmap(matrix=fitz.Matrix(1.25,1.25)).save(out/f'page-{i:02d}.png')
 t=page.get_text();text.append(t)
 if '\ufffd' in t:issues.append(f'PDF p{i}: replacement character')
 for block in page.get_text('dict')['blocks']:
  if block['type']!=0:continue
  for line in block['lines']:
   for s in line['spans']:
    x0,y0,x1,y1=s['bbox']
    if x0 < 12 or x1 > page.rect.width-12: issues.append(f'p{i}: horizontal boundary {s["text"][:60]}')
for start in range(0,len(doc),6):
 sheet=Image.new('RGB',(3*410,2*590),'#e5e8e9');d=ImageDraw.Draw(sheet)
 for j in range(min(6,len(doc)-start)):
  p=out/f'page-{start+j+1:02d}.png';im=Image.open(p).convert('RGB');im.thumbnail((400,562))
  x=(j%3)*410+(410-im.width)//2;y=(j//3)*590+22;sheet.paste(im,(x,y));d.text(((j%3)*410+8,(j//3)*590+4),f'Manuscript PDF p{start+j+1}',fill='black')
 sheet.save(out/f'contact-{start//6+1:02d}.jpg',quality=90)
(out/'manuscript_text.txt').write_text('\n\n'.join(f'===== PDF PAGE {i+1} =====\n{t}' for i,t in enumerate(text)),encoding='utf-8')
manifest=json.loads((R/'analysis/corpus_manifest.json').read_text(encoding='utf-8'))
hashes=[]
for rec in manifest:
 actual=hashlib.sha256((R.parent/rec['file']).read_bytes()).hexdigest();hashes.append({'id':rec['id'],'unchanged':actual==rec['sha256'],'sha256':actual})
assert all(x['unchanged'] for x in hashes)
log=(R/'build/main.log').read_text(encoding='utf-8',errors='replace')
report={'pdf_pages':len(doc),'pdf_bytes':(R/'MALIN_Journal.pdf').stat().st_size,'rendered_pages':len(doc),'boundary_issues':issues,'unresolved_citations':bool(re.search(r'undefined citations|Citation .*undefined',log)),'overfull_boxes':re.findall(r'Overfull[^\n]*',log),'source_hashes':hashes}
(R/'analysis/quality_checks.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
print(json.dumps({k:v for k,v in report.items() if k!='source_hashes'},indent=2))
