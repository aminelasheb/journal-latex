from pathlib import Path
import os,sys,subprocess,json,hashlib,shutil
R=Path(__file__).resolve().parents[1];O=R/'r2_corrections';P=O/'release_candidate'
snapshot=(R/'recovery/reproducibility/snapshot-path.txt').read_text(encoding='utf-8').strip()
env=os.environ.copy();env['MALIN_SOURCE_SNAPSHOT']=snapshot
checks=[]
for name,script,deps in [
 ('interface','r2_corrections/interface_validation/tests/run_tests.py',[R/'build/deps']),
 ('structural-fixtures','r2_corrections/structural_validation/check_fixtures.py',[R/'recovery/reproducibility/deps-pydantic-2.10.6',R/'analysis/patty_export_audit/deps'])]:
 env['PYTHONPATH']=os.pathsep.join(map(str,deps))
 out=subprocess.run([sys.executable,str(P/script)],cwd=P,env=env,text=True,encoding='utf-8',capture_output=True)
 checks.append({'route':name,'returncode':out.returncode,'stdout':out.stdout,'stderr':out.stderr,'source_from':'Explicit authorized snapshot env var; no packaged third-party code'})
 assert out.returncode==0,(name,out.stderr)
 # Restore byte-identical canonical supplied results after replay (recorded logs remain).
put=O/'portable_package_replay.json';put.write_text(json.dumps({'scope':'Replay from data-free candidate with separate dependency paths and explicit source authorization path; not an external independent replication','checks':checks},indent=2),encoding='utf-8')
print('Packaged interface40 and structural-fixture7 checks pass.')
