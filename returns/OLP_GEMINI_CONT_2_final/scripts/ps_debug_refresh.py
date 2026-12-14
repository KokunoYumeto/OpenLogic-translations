# SPDX-License-Identifier: MIT
"""Install a late change only if the active pass has not yet loaded that path.
This is a one-time timing receipt. A repeat build already starts with the
corrected sources and needs only ps_debug_build.sh, followed by the checks.
"""
from pathlib import Path
import sys,json,hashlib,datetime,os,re,csv,subprocess
from shutil import copyfile
job=sys.argv[1]; assert job in ['complete','debug']
W=Path('work/locale/ps')
base=Path('psreaders')/job
src=base/'locale/ps'
fls=src/f'open-logic-{job}-ps.fls'
name='content/normal-modal-logic/tableaux/countermodels.tex'
log=src/f'open-logic-{job}-ps.log'
def sha(b):return hashlib.sha256(b).hexdigest()
def digest(p):return sha(p.read_bytes())
original=digest(src/name)
h=digest(W/name)
assert h==next(r['sha256'] for r in json.loads((W/'COVERAGE.json').read_text())['units'] if r['path']==name)
assert h!=original
for t in ['open-logic-coverage.sty','open-logic-coverage-map.tex']:
    assert digest(W/t)==digest(src/t)
for q in (fls,log,base/'console'):
    assert name not in q.read_text(errors='replace')
tmp=src/(name+'.new')
copyfile(W/name,tmp)
assert digest(tmp)==h
tmp.replace(src/name)
copyfile(W/'COVERAGE.json',src/'COVERAGE.json')
now=datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds')
rows=[]
for p in (fls,log,base/'console'):
    b=p.read_bytes()
    assert name.encode() not in b
    rows.append([now,name,original,h,p.name,len(b),sha(b),'absent from this prefix'])
with open(f'run/records/ps/{job}/BEFORE_INPUT.tsv','w') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n')
    w.writerow('utc path before_sha256 after_sha256 monitor prefix_bytes prefix_sha256 observed'.split())
    w.writerows(rows)
subprocess.run([sys.executable,'-B','run/scripts/ps_debug_review.py','inputs',job],check=True)
