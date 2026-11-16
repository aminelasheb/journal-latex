from pathlib import Path
import json,time,xml.etree.ElementTree as E,re,sys,urllib.request,urllib.parse
R=Path(r'C:\Users\lasheb\Documents\Malin Journal\journal-latex'); D=R/'analysis/methodsx_benchmark'
ids=['PMC12214247','PMC12423416','PMC12775880','PMC13226265','PMC10070817','PMC10491643','PMC12808514','PMC10755776','PMC13226216','PMC10776976']
class Response:
    def __init__(self,data): self.content=data
    def json(self): return json.loads(self.content)
    def raise_for_status(self): pass
class Session:
    def get(self,url,params=None,timeout=45):
        if params:url+='?'+urllib.parse.urlencode(params)
        req=urllib.request.Request(url,headers={'User-Agent':'MALIN-literature-audit/1.0'})
        return Response(urllib.request.urlopen(req,timeout=timeout).read())
s=Session()
out=[]
for pmc in ids:
    row={'pmcid':pmc}
    try:
        q=s.get('https://www.ebi.ac.uk/europepmc/webservices/rest/search',params={'query':'EXT_ID:'+pmc,'format':'json','resultType':'core'},timeout=45).json()
        if not q.get('resultList',{}).get('result'):
            q=s.get('https://www.ebi.ac.uk/europepmc/webservices/rest/search',params={'query':'PMCID:'+pmc,'format':'json','resultType':'core'},timeout=45).json()
        row['metadata']=q['resultList']['result'][0]
        x=s.get(f'https://www.ebi.ac.uk/europepmc/webservices/rest/{pmc}/fullTextXML',timeout=45);x.raise_for_status()
        (D/(pmc+'.xml')).write_bytes(x.content);root=E.fromstring(x.content)
        text='\n'.join(''.join(e.itertext()) for e in root.findall('.//article-title')+root.findall('.//abstract')+root.findall('.//body')+root.findall('.//back'))
        (D/(pmc+'.txt')).write_text(text,encoding='utf8')
        row['xml_status']='ok'; row['article_type_xml']=root.attrib.get('article-type');row['titles']=[ ''.join(e.itertext()) for e in root.findall('.//body//sec/title')];row['pub_dates']=[{'attrs':e.attrib,'text':''.join(e.itertext())}for e in root.findall('.//pub-date')]
        row['figures']=len(root.findall('.//body//fig'));row['tables']=len(root.findall('.//body//table-wrap'));row['references']=len(root.findall('.//ref-list/ref'))
        row['doi']=next((''.join(e.itertext()) for e in root.findall('.//article-id') if e.attrib.get('pub-id-type')=='doi'),None)
        row['sections_top']=len(root.findall('.//body/sec'));row['sections_total']=len(root.findall('.//body//sec'));row['abstract_words']=sum(len(re.findall(r'\b[\w-]+\b',''.join(e.itertext())))for e in root.findall('.//abstract'))
        row['body_words']=sum(len(re.findall(r'\b[\w-]+\b',''.join(e.itertext())))for e in root.findall('./body'))
        row['section_words']=[{'title':''.join(e.find('title').itertext())if e.find('title')is not None else'', 'words':len(re.findall(r'\b[\w-]+\b',''.join(e.itertext())))}for e in root.findall('./body/sec')]
        row['self_uri']=[e.attrib for e in root.findall('.//self-uri')]
    except Exception as e:row['error']=str(e)
    out.append(row);print(pmc,row.get('doi'),row.get('xml_status'),row.get('error'))
(D/'metadata_counts.json').write_text(json.dumps(out,ensure_ascii=False,indent=2),encoding='utf8')

