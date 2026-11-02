from pathlib import Path
import urllib.request, json, zipfile, xml.etree.ElementTree as ET
root=Path(__file__).resolve().parents[1]; dest=root/'analysis'/'official_sources'; dest.mkdir(exist_ok=True)
urls={
 'method_template.docx':'https://legacyfileshare.elsevier.com/promis_misc/MethodsX-Method-Article-Template.docx',
 'review_template.docx':'https://legacyfileshare.elsevier.com/promis_misc/MethodsX-Review-Template.docx',
 'guide.html':'https://www.sciencedirect.com/journal/methodsx/publish/guide-for-authors',
 'scope.html':'https://www.sciencedirect.com/journal/methodsx/about/aims-and-scope',
 'apc.html':'https://www.sciencedirect.com/journal/methodsx/about/open-access-options',
 'reviewer_guidelines.pdf':'https://legacyfileshare.elsevier.com/promis_misc/751614reviewer_guidelines.pdf'}
log=[]
for name,url in urls.items():
 try:
  req=urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0'})
  with urllib.request.urlopen(req,timeout=35) as r: data=r.read(); status=r.status
  (dest/name).write_bytes(data)
  if name.endswith('docx'):
   with zipfile.ZipFile(dest/name) as z:
    xml=ET.fromstring(z.read('word/document.xml')); ns={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
    text='\n'.join(''.join(p.itertext()) for p in xml.findall('.//w:p',ns))
    (dest/(name+'.txt')).write_text(text,encoding='utf-8')
  log.append({'url':url,'status':status,'bytes':len(data),'local':name})
 except Exception as e:log.append({'url':url,'error':str(e)})
 print(name,log[-1].get('status',log[-1].get('error')),flush=True)
(dest/'access_log.json').write_text(json.dumps(log,indent=2),encoding='utf-8')
