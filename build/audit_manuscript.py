from pathlib import Path
import re,json,csv,collections
R=Path(__file__).resolve().parents[1]
tex='\n'.join(p.read_text(encoding='utf-8') for p in [R/'main.tex',*(R/'sections').glob('*.tex')])
entries=json.loads((R/'analysis/reference_records/bibliography_entries.json').read_text(encoding='utf-8'))
keys=[e['key'] for e in entries];cited=[]
for m in re.finditer(r'\\cite(?:t|p|author|year)?(?:\[[^\]]*\])?\{([^}]+)\}',tex):cited.extend(x.strip() for x in m[1].split(','))
def words(s):
 s=re.sub(r'\\(?:cite|ref|label|url)[a-z]*(?:\[[^\]]*\])?\{[^}]*\}','',s)
 s=re.sub(r'\\[a-zA-Z]+\*?(?:\[[^\]]*\])?',' ',s)
 return re.findall(r"[A-Za-z0-9]+(?:['’–-][A-Za-z0-9]+)*",s)
front=(R/'sections/frontmatter.tex').read_text(encoding='utf-8')
abstract=front.split('\\section*{Abstract}')[1].split('\\section*{Review Highlights}')[0]
background=(R/'sections/background.tex').read_text(encoding='utf-8').split('\\section{Background}')[1]
conclusion=(R/'sections/conclusion.tex').read_text(encoding='utf-8').split('\\section{Conclusion}')[1]
figs=re.findall(r'\\input\{(figures/[^}]+)\}',tex)
tables=len(re.findall(r'\\begin\{table\}',tex))
figure_count=len(re.findall(r'\\begin\{figure\}',tex))+1
image_assets=re.findall(r'\\includegraphics(?:\[[^\]]*\])?\{([^}]+)\}',tex)
doi=[e['doi'].lower() for e in entries if e.get('doi')]
report={
 'reference_count':len(entries),'cited_key_count':len(set(cited)),
 'missing_keys':sorted(set(cited)-set(keys)),
 'uncited_entries':sorted(set(keys)-set(cited)),
 'duplicate_keys':[k for k,v in collections.Counter(keys).items() if v>1],
 'duplicate_dois':[k for k,v in collections.Counter(doi).items() if v>1],
 'doi_syntax_errors':[d for d in doi if not re.fullmatch(r'10\.\d{4,9}/\S+',d)],
 'abstract_words':len(words(abstract)),'background_words':len(words(background)),'conclusion_words':len(words(conclusion)),
 'figure_inputs':figs,'figure_count_including_graphical_abstract':figure_count,'published_image_assets':image_assets,'missing_image_assets':[p for p in image_assets if not (R/p).is_file()],'table_count':tables,'total_figure_and_table_elements':figure_count+tables,
 'digicpa_in_manuscript':bool(re.search('digicpa',tex,re.I)),
 'unverified_metadata':['Final proceedings pages: INFORSID 2025 and Pacini AAATE 2023/2025; explicitly not invented'],
 'scope':'Checks identities/links against documented verification records and consistency; not independent proof of every scientific claim or a replication.'}
log=(R/'build/main.log').read_text(encoding='utf-8',errors='replace')
report['unresolved_references']=bool(re.search(r'undefined references|Reference .*undefined|Citation .*undefined',log))
report['latex_overfull']=re.findall(r'Overfull[^\n]*',log)
report['limits_pass']=report['abstract_words']<=200 and report['background_words']<=500 and report['conclusion_words']<=250 and report['total_figure_and_table_elements']<=10
report['technical_checks_pass']=not any(report[k] for k in ['missing_keys','uncited_entries','duplicate_keys','duplicate_dois','doi_syntax_errors','missing_image_assets','digicpa_in_manuscript','unresolved_references','latex_overfull'])
(R/'analysis/bibliography_audit.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(report,ensure_ascii=False,indent=2))
if not(report['limits_pass'] and report['technical_checks_pass']):raise SystemExit(2)
