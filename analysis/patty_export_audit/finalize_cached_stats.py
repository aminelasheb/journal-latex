"""Aggregate the already parsed records, using the nested archive's own textbook namespace."""
from pathlib import Path
import json,collections,csv
O=Path(__file__).resolve().parent;R=O.parents[1];d=json.loads((O/'audit_results.json').read_text(encoding='utf-8'))
for collection in ['archives','members','records']:
 for r in d[collection]:
  name=r.get('label',r.get('archive','')).split('!')[-1]
  if 'CE2' in name:r['group']='CE2_2019'
  elif 'Fantastic' in name:r['group']='Fantastic'
  elif 'CM1' in name:r['group']='CM1_2019'
unique={};conflicts=collections.defaultdict(set)
for r in d['records']:
 if r['parse_valid']:unique.setdefault((r['group'],r['canonical_sha256']),r);conflicts[(r['group'],r['member'])].add(r['canonical_sha256'])
u=list(unique.values());d['unique_records']=u
interactive={'freeTextInput','multipleChoicesInput','selectableInput','swappableInput','editableTextInput','splitWordInput'}
d['aggregate']={}
for g in sorted(set(r['group']for r in u)):
 rr=[r for r in u if r['group']==g]
 d['aggregate'][g]={'records':len(rr),'versions':dict(collections.Counter(r['format']for r in rr)),'schema_valid':sum(r['schema_valid']for r in rr),'kinds':dict(sum((collections.Counter(r['kinds'])for r in rr),collections.Counter())),'interactive_occurrences':dict(sum((collections.Counter(r['interactive'])for r in rr),collections.Counter())),'component_record_counts':{k:sum(k in r['interactive']for r in rr)for k in sorted(interactive)},'pages_inferred_from_filenames':len(set(r['filename_page']for r in rr)),'without_controls':sum(r['controls']==0 for r in rr),'multi_control_types':sum(len(r['interactive'])>1 for r in rr),'multi_phase':sum(r['phase_count']>1 for r in rr),'multi_statement_page':sum(r['statement_pages']>1 for r in rr),'image_records':sum(bool(r['image_identifiers'])for r in rr),'flags_records':sum(bool(r['flags'])for r in rr),'empty_text_nodes':sum(r['empty_text_nodes']for r in rr),'generator_records':sum(r['generator_count']>0 for r in rr)}
d['dedup'].update(namespace_canonical_records=len(u),namespace_filename_identities=len(conflicts),filename_conflicts=[{'group':g,'member':n,'variants':len(v)}for(g,n),v in conflicts.items()if len(v)>1])
(O/'audit_results.json').write_text(json.dumps(d,ensure_ascii=False,indent=2),encoding='utf-8')
with (R/'PATTY_ARCHIVE_MANIFEST.csv').open('w',newline='',encoding='utf-8-sig')as f:
 w=csv.DictWriter(f,fieldnames=d['members'][0]);w.writeheader();w.writerows(d['members'])
print(json.dumps({'dedup':d['dedup'],'aggregate':d['aggregate'],'schema_failures':[{'group':x['group'],'file':x['member'],'errors':x['schema_errors'],'leaves':x['schema_error_leaves'][:8]}for x in u if not x['schema_valid']],'flags':[(r['group'],r['member'],r['flags'][:3])for r in u if r['flags']][:12],'unexpected_fields':[(r['member'],r['unexpected_fields'][:2])for r in u if r['unexpected_fields']][:8]},ensure_ascii=False,indent=2))
