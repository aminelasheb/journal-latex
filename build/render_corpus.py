from pathlib import Path
import json,subprocess,os,concurrent.futures
from PIL import Image, ImageOps, ImageDraw
root=Path(__file__).resolve().parents[1]; source=root.parent
pop=r'C:\Users\lasheb\.cache\codex-runtimes\codex-primary-runtime\dependencies\native\poppler\Library\bin\pdftoppm.exe'
tess=r'C:\Program Files\Tesseract-OCR\tesseract.exe'
records=json.loads((root/'analysis/corpus_manifest.json').read_text(encoding='utf-8'))
def process(rec):
    rid=rec['id']; folder=root/'extracted_figures'/rid; folder.mkdir(exist_ok=True)
    subprocess.run([pop,'-r','45','-png',str(source/rec['file']),str(folder/'page')],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,check=True)
    files=sorted(folder.glob('page-*.png'))
    for chunk in range(0,len(files),16):
        sheet=Image.new('RGB',(4*310,4*440),'#eeeeee'); d=ImageDraw.Draw(sheet)
        for j,p in enumerate(files[chunk:chunk+16]):
            im=Image.open(p).convert('RGB'); im.thumbnail((300,410)); x=(j%4)*310+(310-im.width)//2; y=(j//4)*440+22
            sheet.paste(im,(x,y)); d.text(((j%4)*310+10,(j//4)*440+4),f'{rid} PDF p{chunk+j+1}',fill='black')
        sheet.save(folder/f'contact-{chunk//16+1:02d}.jpg',quality=86)
    ocr=[]
    if rid in ['P02','P17']:
        pages=json.loads((root/f'analysis/fulltext/{rid}.json').read_text(encoding='utf-8'))
        for i in range(rec['pages']):
            if rid=='P17' and i==0: continue
            tmp=folder/f'ocr-page-{i+1:03d}'
            subprocess.run([pop,'-f',str(i+1),'-l',str(i+1),'-r','160','-png','-singlefile',str(source/rec['file']),str(tmp)],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,check=True)
            result=subprocess.run([tess,str(tmp)+'.png','stdout','-l','fra+eng','--psm','3'],capture_output=True,env={**os.environ,'OMP_THREAD_LIMIT':'1'})
            pages[i]=result.stdout.decode('utf-8',errors='replace'); ocr.append(i+1)
        (root/f'analysis/fulltext/{rid}_ocr.json').write_text(json.dumps(pages,ensure_ascii=False),encoding='utf-8')
        (root/f'analysis/fulltext/{rid}_ocr.txt').write_text('\n\n'.join(f'===== PDF PAGE {i+1} OCR =====\n{t}' for i,t in enumerate(pages)),encoding='utf-8')
    print(rid, 'rendered',len(files),'OCR',len(ocr),flush=True)
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
    list(pool.map(process,records))
