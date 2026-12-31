"""Record repository state without changing branches, staging files or committing."""
from datetime import datetime, timezone
import json
from pathlib import Path
import subprocess

evidence = Path(__file__).resolve().parent
root = evidence.parents[2]
repositories = {}
for name in ['root','frontend','backend','infrastructure']:
    directory = root if name == 'root' else root / name
    def git(*args):
        return subprocess.check_output(['git',*args],cwd=directory).decode('utf-8').strip()
    repositories[name] = {
        'path':str(directory),'branch':git('branch','--show-current'),
        'head':git('rev-parse','HEAD'),
        'status':git('status','--short','--untracked-files=normal').splitlines(),
    }
record = {'recordedAt':datetime.now(timezone.utc).isoformat(),
          'commitsCreated':False,'deploymentPerformed':False,
          'repositories':repositories}
(evidence / 'bloque-11-repos.json').write_text(json.dumps(record,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps({name:{'branch':data['branch'],'entries':len(data['status'])} for name,data in repositories.items()}))
