"""One archive pass: actual verdicts, complete error trees, active-branch causes.
No protected text values are written. No prior verdicts drive computation.
"""
from pathlib import Path
import sys,json,copy,collections,itertools,argparse,re,csv
O=Path(__file__).resolve().parent
R=O if (O/'r2_corrections/structural_validation/reproduce.py').is_file() else O.parent
def main():
 p=argparse.ArgumentParser();p.add_argument('--snapshot',type=Path,required=True);p.add_argument('--config',type=Path,required=True);p.add_argument('--output',type=Path,default=O);p.add_argument('--deps',type=Path,action='append',default=[]);a=p.parse_args()
 for d in reversed(a.deps):sys.path.insert(0,str(d))
 sys.path.insert(0,str(R/'r2_corrections/structural_validation'));import reproduce as route
 import jsonschema
 out=a.output;out.mkdir(parents=True,exist_ok=True)
 original=route.load_validators;diag={};control_counts=collections.Counter();control_patterns=collections.Counter()
 def wrap(snapshot):
  validator,model,env=original(snapshot);defs=validator.schema['$defs']
  def resolve(s):return defs[s['$ref'].split('/')[-1]] if '$ref' in s else s
  def scoped(s,obj):
   s=copy.deepcopy(resolve(s))
   if 'anyOf' in s and isinstance(obj,dict):
    match=[]
    for part in s['anyOf']:
     part=resolve(part);props=part.get('properties',{});dis=[k for k in ['kind','format'] if k in obj and 'const' in props.get(k,{})]
     if dis and all(obj[k]==props[k]['const'] for k in dis):match.append(part)
    if len(match)==1:s=copy.deepcopy(match[0])
    elif not match:
     shape=[resolve(part) for part in s['anyOf'] if any(k in obj and k in resolve(part).get('required',[]) for k in ['generated','pages'])]
     if len(shape)==1:s=copy.deepcopy(shape[0])
   if isinstance(obj,dict):
    for k,sub in s.get('properties',{}).items():
     if k in obj:s['properties'][k]=scoped(sub,obj[k])
   if isinstance(obj,list) and 'items' in s:
    # Tuple validation preserves one diagnostic path per actual array item.
    item=s.pop('items');s['prefixItems']=[scoped(item,v) for v in obj];s['items']=False
   return s
  def flat(errors):
   result=[]
   for e in errors:
    item={'rule':e.validator,'path':list(e.absolute_path),'schema_path':list(e.absolute_schema_path)}
    if e.validator=='additionalProperties' and isinstance(e.instance,dict):item['properties']=sorted(set(e.instance)-set(e.schema.get('properties',{})))
    if e.validator=='required' and isinstance(e.instance,dict):item['missing_properties']=sorted(set(e.validator_value)-set(e.instance))
    result.append(item);result.extend(flat(e.context))
   return result
  def kinds(obj,inside_generator=False):
   ks=set()
   if isinstance(obj,dict):
    if not inside_generator and obj.get('kind') in ['freeTextInput','multipleChoicesInput','selectableInput','swappableInput','editableTextInput','splitWordInput']:ks.add(obj['kind'])
    for k,v in obj.items():ks|=kinds(v,inside_generator or k=='generator')
   elif isinstance(obj,list):
    for v in obj:ks|=kinds(v,inside_generator)
   return ks
  class Tracking:
   def iter_errors(self,obj):
    full=list(validator.iter_errors(obj));s=scoped(validator.schema,obj);s['$defs']=defs
    active=list(jsonschema.Draft202012Validator(s).iter_errors(obj));assert bool(active)==bool(full),'Diagnostic specialization changed verdict'
    details=flat(active);causes=[]
    # All active leaf failures, not errors from the deliberately nonmatching version/type.
    for e in details:
     if e['rule']=='additionalProperties':
      for key in e.get('properties',[]):causes.append({'cause':'extra:'+key,'path':e['path']+[key],'rule':e['rule']})
     elif e['rule']=='required':
      for key in e.get('missing_properties',[]):causes.append({'cause':'missing:'+key,'path':e['path']+[key],'rule':e['rule']})
     elif e['rule'] not in ['anyOf','oneOf']:causes.append({'cause':'rule:'+e['rule'],'path':e['path'],'rule':e['rule']})
    def count_props(v):
     c=collections.Counter()
     if isinstance(v,dict):
      c.update(k for k in v if k in ['reducedLineSpacing','editable','align','height','items_per_page','color_index','identifier'])
      for x in v.values():c.update(count_props(x))
     elif isinstance(v,list):
      for x in v:c.update(count_props(x))
     return c
    def repair(v,aliases=False):
     if isinstance(v,dict):return {({'items_per_page':'itemsPerPage','color_index':'colorIndex'}.get(k,k) if aliases else k):repair(x,aliases) for k,x in v.items() if k not in ['reducedLineSpacing','editable','align','height']}
     if isinstance(v,list):return [repair(x,aliases) for x in v]
     return v
    key=route.h(route.canonical(obj));diag[key]={'format':obj.get('format'),'root_error_count':len(full),'all_error_nodes':flat(full),'active_error_nodes':details,'causes':causes,'actual_property_occurrences':dict(count_props(obj)),'diagnostic_only_remove_four_pass':validator.is_valid(repair(obj)),'diagnostic_only_remove_four_and_alias_pass':validator.is_valid(repair(obj,True))}
    ks=kinds(obj);control_counts.update(ks);control_patterns['+'.join(sorted(ks)) or 'none']+=1
    return iter(full)
  return Tracking(),model,env
 route.load_validators=wrap
 entries=json.loads(a.config.read_text(encoding='utf-8-sig'))['archives'];res=route.reproduce(entries,a.snapshot)
 (out/'archive_recomputation.json').write_text(json.dumps(res,indent=2),encoding='utf-8')
 records=[];sets=collections.defaultdict(set);occ=collections.Counter()
 for rec in res['records']:
  digest=rec['canonical_sha256'];d=diag[digest];identity=rec['namespace']+':'+digest
  for cause in d['causes']:sets[cause['cause']].add(identity);occ[cause['cause']]+=1
  records.append({'identity':identity,'format':rec['format'],'strict':rec['strict_schema_valid_recomputed'],'model':rec['pydantic_valid_recomputed'],**d})
 failing={x['identity'] for x in records if not x['strict']};explained=set().union(*sets.values()) if sets else set()
 assert explained==failing,(len(explained),len(failing))
 groups={k:{'affected_bodies':len(v),'offending_occurrences':occ[k],'identities':sorted(v),'versions':dict(collections.Counter(x['format'] for x in records if x['identity'] in v))} for k,v in sorted(sets.items())}
 combinations=collections.Counter(tuple(sorted(k for k,v in sets.items() if x in v)) for x in failing)
 result={'environment':res['environment'],'counts':{k:res[k] for k in ['json_member_occurrences','distinct_artifacts','parsing_passes','strict_schema_passes','pydantic_passes']},'failing_bodies':len(failing),'root_validation_errors':sum(x['root_error_count'] for x in records),'diagnostic_error_nodes_all_branches':sum(len(x['all_error_nodes']) for x in records),'active_branch_error_nodes':sum(len(x['active_error_nodes']) for x in records),'cause_groups':groups,'exclusive_combinations':[{'causes':list(k),'bodies':v} for k,v in sorted(combinations.items())],'pairwise_overlaps':[{'causes':[k,l],'bodies':len(sets[k]&sets[l])} for k,l in itertools.combinations(sorted(sets),2)],'unexplained_failures':sorted(failing-explained),'records':records,'control_body_counts':dict(control_counts),'control_body_patterns':dict(control_patterns),'diagnostic_method':'Authoritative full historical schema; diagnostic branches use unique kind/format constants or mutually exclusive pages/generated structure; full and diagnostic verdicts agree per body. All original error-tree branches retained separately. No protected text values emitted.'}
 (out/'strict_schema_failure_causes.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
 with (out/'content_free_verdicts.csv').open('w',encoding='utf-8',newline='') as f:
  w=csv.writer(f);w.writerow(['identity','version','strict_schema','pinned_model','failure_causes'])
  for x in records:w.writerow([x['identity'],x['format'],x['strict'],x['model'],';'.join(sorted({v['cause'] for v in x['causes']}))])
 print(json.dumps({'counts':result['counts'],'cause_groups':{k:{a:b for a,b in v.items() if a!='identities'} for k,v in groups.items()},'exclusive_combinations':result['exclusive_combinations'],'unexplained':result['unexplained_failures'],'control_patterns':result['control_body_patterns']},indent=2))
if __name__=='__main__':main()
