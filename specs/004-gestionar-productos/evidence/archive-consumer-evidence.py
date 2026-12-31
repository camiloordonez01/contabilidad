"""Keep regenerated consumer QA evidence inside block 11; preserve prior tracked baselines."""
import hashlib
import json
from pathlib import Path
import shutil
import subprocess

root = Path(__file__).resolve().parents[3]
evidence = Path(__file__).resolve().parent
prefixes = ('specs/001-gestionar-terceros/evidence/', 'specs/002-editar-perfil-empresa/evidence/')
status = subprocess.check_output(['git','status','--porcelain','-z','--untracked-files=no'],cwd=root,stderr=subprocess.DEVNULL).decode('utf-8').split('\0')
changed = [entry[3:] for entry in status if entry]
untracked = subprocess.check_output(['git','ls-files','--others','--exclude-standard','-z'],cwd=root).decode('utf-8').split('\0')
manifest = evidence / 'consumer-regression-manifest.json'
records = json.loads(manifest.read_text(encoding='utf-8')) if manifest.exists() else []
records = {record['source']:record for record in records}
for relative in sorted(set(changed + untracked)):
    if not relative.startswith(prefixes):
        continue
    source = root / relative
    if not source.is_file():
        continue
    destination = evidence / 'consumer-regression' / relative
    destination.parent.mkdir(parents=True,exist_ok=True)
    shutil.copy2(source,destination)
    fingerprint = hashlib.sha256(source.read_bytes()).hexdigest()
    tracked = relative in changed
    records[relative] = {'source':relative,'archived':destination.relative_to(evidence).as_posix(),
                    'sha256':fingerprint,'tracked_baseline_restored':tracked}
    if tracked:
        subprocess.run(['git','restore','--source=HEAD','--worktree','--',relative],cwd=root,check=True)
        # Keep the original bytes too: CRLF conversion can leave restored JSON spuriously modified on Windows.
        source.write_bytes(subprocess.check_output(['git','show',f'HEAD:{relative}'],cwd=root))
    else:
        source.unlink()
records = list(records.values())
manifest.write_text(json.dumps(records,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps({'archived':len(records),'tracked_baselines_restored':sum(r['tracked_baseline_restored'] for r in records)}))
