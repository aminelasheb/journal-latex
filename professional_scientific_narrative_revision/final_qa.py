from pathlib import Path
import sys, json, shutil, hashlib, subprocess, re
sys.stdout.reconfigure(encoding='utf-8')
R=Path(__file__).resolve().parent.parent
Q=Path(__file__).resolve().parent
sys.path.insert(0,str(R/'build/deps'))
import fitz
from PIL import Image, ImageDraw
layout=Q/'layout'; layout.mkdir(exist_ok=True)
doc=fitz.open(R/'MALIN_Journal.pdf')
texts=[]; outside=[]
for i,p in enumerate(doc):
    texts.append(f'\n===== PDF PAGE {i+1} =====\n'+p.get_text())
    p.get_pixmap(matrix=fitz.Matrix(1.25,1.25)).save(layout/f'page-{i+1:02}.png')
    for word in p.get_text('words'):
        if word[0]<12 or word[2]>p.rect.width-12:
            outside.append({'page':i+1,'bbox':word[:4]})
for start in range(0,len(doc),6):
    im=Image.new('RGB',(1230,1180),'#e5e8e9'); draw=ImageDraw.Draw(im)
    for j in range(min(6,len(doc)-start)):
        thumb=Image.open(layout/f'page-{start+j+1:02}.png'); thumb.thumbnail((400,562))
        x=(j%3)*410+(410-thumb.width)//2; y=(j//3)*590+22
        im.paste(thumb,(x,y)); draw.text(((j%3)*410+12,(j//3)*590+4),f'PDF page {start+j+1}',fill='black')
    im.save(layout/f'contact-{start+1:02}-{min(start+6,len(doc)):02}.png')
(Q/'manuscript_text.txt').write_text(''.join(texts),encoding='utf-8')
shutil.copy2(R/'MALIN_Journal.pdf',Q/'MALIN_Journal_Professional_Narrative.pdf')
patch=[]; changed=[]
for baseline in sorted((Q/'baseline/sections').glob('*.tex')):
    current=R/'sections'/baseline.name
    if baseline.read_bytes()==current.read_bytes(): continue
    changed.append(str(current.relative_to(R)).replace('\\','/'))
    old=str(baseline.relative_to(R)).replace('\\','/')
    new=str(current.relative_to(R)).replace('\\','/')
    result=subprocess.run(['git','diff','--no-index','--',old,new],cwd=R,capture_output=True)
    assert result.returncode==1
    block=result.stdout.decode('utf-8').replace('a/'+old,'a/'+new)
    patch.append(block)
(Q/'MANUSCRIPT_SOURCE_DIFF.patch').write_text(''.join(patch),encoding='utf-8',newline='\n')
check=subprocess.run(['git','apply','--reverse','--check',str(Q/'MANUSCRIPT_SOURCE_DIFF.patch')],cwd=R,capture_output=True)
assert check.returncode==0,check.stderr.decode('utf-8')
log=(R/'build/main.log').read_text(encoding='utf-8',errors='replace')
issues=[line for line in log.splitlines() if re.search(r'Overfull|undefined|multiply defined|LaTeX Error',line,re.I)]
qa={'pdf_sha256':hashlib.sha256((R/'MALIN_Journal.pdf').read_bytes()).hexdigest(),'pages':len(doc),'changed_active_section_files':changed,'reverse_patch_check':True,'log_issues':issues,'words_outside_12pt_page_boundary':outside,'rendered_all_pages':True}
(Q/'final_qa.json').write_text(json.dumps(qa,indent=2),encoding='utf-8')
print(json.dumps(qa,indent=2))
