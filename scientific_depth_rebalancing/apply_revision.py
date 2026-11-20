from pathlib import Path
import json,zipfile,hashlib,re
R=Path(__file__).resolve().parent.parent; Q=Path(__file__).resolve().parent
plan=json.loads((Q/'revision_plan.json').read_text(encoding='utf-8'))
assert (Q/'TECHNICAL_DENSITY_AUDIT.md').exists()
# Store the exact, pre-existing technical descriptions before editing the manuscript.
groups=[('Extraction implementation details',['E1','E2','E3']),('Interface-conversion details',['E4','V3']),('Classifier input and routing details',['C1','C2','C3']),('Generation configuration details',['A1']),('Architecture and execution details',['P1','P2']),('Verification protocol details',['V1','V2','V4']),('Strict-schema diagnostic details',['V5'])]
parts=['# Implementation and verification details','','Companion to the manuscript sections on extraction, classification, adaptation, human supervision and technical verification. These version-specific descriptions retain the exact technical definitions underlying the condensed main-text explanations. They record the existing examined mechanisms and executed checks; they introduce no new execution or producing-release attribution. Source identities and file/function locators remain in S2/source_manifest.json and CLAIM_TO_CODE_EVIDENCE.md; exact commands and access tiers remain in REPRODUCTION_COMMANDS.md and MALIN_reproduction_specification.md.','','The text--style service, published hybrid method, examined Patty release, interface observations, isolated converter and protected output cohort remain distinct. Historical source/schema access and protected ZIP authorization are still required for their respective replay routes. The original scripts, fixtures, expected outcomes and per-body verdicts are unchanged.','','Reference keys and label identifiers in the exact specifications below resolve to the manuscript bibliography and corresponding sections/figures/tables. The LaTeX notation preserves literal field names, versions, marker syntax and formulas without reinterpretation.']
for title,ids in groups:
 parts+=['','## '+title]
 for id in ids:
  x=next(x for x in plan if x['id']==id)
  parts+=['','### '+id,'',x['retained'],'','Exact technical specification:','','```latex',x['old'],'```']
supp=R/'supplementary/MALIN_implementation_and_verification_details.md'
supp.write_text('\n'.join(parts)+'\n',encoding='utf-8')
for x in plan: assert x['old'] in supp.read_text(encoding='utf-8'),x['id']
for file in dict.fromkeys(x['file'] for x in plan):
 p=R/file; text=p.read_text(encoding='utf-8')
 for x in plan:
  if x['file']==file:
   assert text.count(x['old'])==1,x['id']; text=text.replace(x['old'],x['new'],1)
 p.write_text(text,encoding='utf-8',newline='\n')
spec=R/'supplementary/MALIN_reproduction_specification.md'
text=spec.read_text(encoding='utf-8').replace('MALIN_S1_S2_Narrative_Candidate.zip','MALIN_S1_S2_Rebalanced_Candidate.zip').replace('professional_scientific_narrative_revision/MALIN_S1_S2_Rebalanced_Candidate.zip','scientific_depth_rebalancing/MALIN_S1_S2_Rebalanced_Candidate.zip')
text+='\n## Detailed implementation and verification companion\nS2/MALIN_implementation_and_verification_details.md retains the exact extraction, converter, classifier-input, provider, worker and test/diagnostic specifications summarized in the main article. The section names are the main-text supplementary locators. No executable, fixture, expected result or protected input is changed by this documentation update.\n'
spec.write_text(text,encoding='utf-8',newline='\n')
original=Q/'baseline/MALIN_S1_S2_Narrative_Candidate.zip'
with zipfile.ZipFile(original) as z: members={n:z.read(n) for n in z.namelist()}
old_members=members.copy()
members['S2/MALIN_implementation_and_verification_details.md']=supp.read_bytes()
members['S1/MALIN_reproduction_specification.md']=spec.read_bytes()
members['CURRENT_REBALANCING_DOCUMENTATION_ADDENDUM.md']=b'# Scientific-depth documentation update\n\nThe main article condenses selected implementation internals. S2/MALIN_implementation_and_verification_details.md retains the exact specifications and original numerical diagnostics. Original executable checks, fixtures, results, source hashes and access/security conditions are unchanged. This is a local supporting candidate, not a public deposit or new execution.\n'
manifest=json.loads(members['release_manifest.json']); manifest['candidate_id']='2026-11-20-scientific-depth-rebalancing'; manifest['public_release']=False
manifest['files']={n:hashlib.sha256(b).hexdigest() for n,b in sorted(members.items()) if n!='release_manifest.json'}
members['release_manifest.json']=json.dumps(manifest,indent=2).encode('utf-8')
candidate=Q/'MALIN_S1_S2_Rebalanced_Candidate.zip'
with zipfile.ZipFile(candidate,'w',zipfile.ZIP_DEFLATED) as z:
 for n,b in sorted(members.items()): z.writestr(n,b)
unchanged=[n for n in old_members if n not in ['release_manifest.json','S1/MALIN_reproduction_specification.md']]
assert all(old_members[n]==members[n] for n in unchanged)
with zipfile.ZipFile(candidate) as z:
 for x in plan: assert x['old'] in z.read('S2/MALIN_implementation_and_verification_details.md').decode('utf-8')
 assert all(hashlib.sha256(z.read(n)).hexdigest()==h for n,h in manifest['files'].items())
(Q/'supplementary_verification.json').write_text(json.dumps({'exact_original_paragraphs_retained':len(plan),'unchanged_existing_members':len(unchanged),'original_scripts_fixtures_results_manifests_unchanged':True,'new_archive_members':len(members),'archive_sha256':hashlib.sha256(candidate.read_bytes()).hexdigest(),'release_manifest_verified':True,'public_release':False},indent=2),encoding='utf-8')
print('Applied',len(plan),'controlled paragraph refinements; exact details retained in S2 and verified local bundle. No experimental execution.')
