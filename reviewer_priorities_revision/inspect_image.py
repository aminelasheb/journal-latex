"""Read container metadata/layers only. Never load, import or execute image code."""
from pathlib import Path
import tarfile, json, re, hashlib, sys
sys.stdout.reconfigure(encoding='utf-8')
R=Path(__file__).resolve().parents[1]; O=R/'reviewer_priorities_revision'; D=O/'archive_inspection'
inventory=[]; selected={}; secrets=[]; whiteouts=[]
def redacted(s):
    s=re.sub(r'AIza[0-9A-Za-z_-]{20,}|sk-[0-9A-Za-z_-]{15,}', '[REDACTED]',s)
    s=re.sub(r'(?im)^([^\n]*(?:password|passwd|api[_ -]?key|secret|access[_ -]?token)\s*[:=]\s*).*$' ,r'\1[REDACTED]',s)
    return s
with tarfile.open(D/'malin-extraction-1.0.0.tar','r:') as outer:
    manifest=json.load(outer.extractfile('manifest.json'))[0]
    config=json.load(outer.extractfile(manifest['Config']))
    c=config.get('config',{})
    summary={'repo_tags':manifest.get('RepoTags'),'image_config_digest':manifest['Config'].split('/')[-1],
      'created':config.get('created'),'os':config.get('os'),'architecture':config.get('architecture'),
      'working_dir':c.get('WorkingDir'),'user':c.get('User'),'entrypoint':c.get('Entrypoint'),'command':c.get('Cmd'),
      'environment_variable_names':[x.split('=',1)[0] for x in c.get('Env',[])],
      'exposed_ports':list((c.get('ExposedPorts') or {}).keys()),'layers':len(manifest['Layers'])}
    (D/'image_config_summary.json').write_text(json.dumps(summary,indent=2),encoding='utf-8')
    print(json.dumps(summary,indent=2))
    for li,name in enumerate(manifest['Layers']):
        with outer.extractfile(name) as layerfile,tarfile.open(fileobj=layerfile,mode='r|*') as layer:
            for member in layer:
                path=member.name.lstrip('./'); row={'layer':li,'path':path,'bytes':member.size,'file':member.isfile(),'link':member.issym() or member.islnk()}
                inventory.append(row)
                if '/.wh.' in path: whiteouts.append(row)
                # Candidate credential stores: record existence/size only, never their values.
                credential_file=bool(re.search(r'(?i)(?:^|/)(?:\.env(?:\..*)?|[^/]*(?:api[_-]?keys?|credentials|secrets)[^/]*)$',path))
                if credential_file and member.isfile():
                    secrets.append({'layer':li,'path':path,'bytes':member.size,'contents_not_retained':True});continue
                application_path=path.startswith(('app/','opt/app/','workspace/'))
                wanted=application_path and (path.endswith(('.py','.sh','.yaml','.yml','.json','.txt','.md','.toml','.lock')) or path.endswith('Dockerfile'))
                # Preserve bounded sanitized source evidence, not weights, caches or user examples.
                if wanted and member.isfile() and member.size<=2_000_000 and not any(x in path for x in ['/site-packages/','/node_modules/','/.git/']):
                    raw=layer.extractfile(member).read()
                    try:text=raw.decode('utf-8')
                    except UnicodeDecodeError:continue
                    hits=len(re.findall(r'AIza[0-9A-Za-z_-]{20,}|sk-[0-9A-Za-z_-]{15,}',text))
                    if hits:secrets.append({'layer':li,'path':path,'candidate_secret_values_detected':hits,'contents_redacted':True})
                    safe=redacted(text); key=f'{li:02d}_'+path.replace('/','__')
                    (D/key).write_text(safe,encoding='utf-8')
                    selected[path]={'layer':li,'bytes':len(raw),'sha256':hashlib.sha256(raw).hexdigest(),'sanitized_copy':key}
        print('Layer',li,'metadata inspected')
(D/'layer_file_inventory.json').write_text(json.dumps(inventory,indent=2),encoding='utf-8')
(D/'selected_source_manifest.json').write_text(json.dumps(selected,indent=2),encoding='utf-8')
(D/'credential_locations_redacted.json').write_text(json.dumps(secrets,indent=2),encoding='utf-8')
(D/'whiteouts.json').write_text(json.dumps(whiteouts,indent=2),encoding='utf-8')
weights=[x for x in inventory if x['file'] and (x['path'].endswith(('.pt','.safetensors','pytorch_model.bin')) or 'checkpoint' in x['path'].lower())]
(D/'checkpoint_inventory.json').write_text(json.dumps(weights,indent=2),encoding='utf-8')
print('Total filesystem entries',len(inventory),'selected source files',len(selected),'credential-file indicators',len(secrets))
print('CHECKPOINTS',json.dumps(weights,indent=2))
print('APPLICATION SOURCES',json.dumps(selected,indent=2)[:15000])
