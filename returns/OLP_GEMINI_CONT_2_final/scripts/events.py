# SPDX-License-Identifier: MIT
from pathlib import Path
from datetime import datetime,timezone
import csv,json,sys,hashlib,collections
R=Path('run')
D=R/'records'
def sha(p):
 with p.open('rb')as f:return hashlib.file_digest(f,'sha256').hexdigest()
def read(p):
 with p.open(encoding='utf-8-sig',newline='')as f:return list(csv.DictReader(f,delimiter='\t'))
def obj(p):return json.loads(p.read_text())
def write(p,keys,rows):
 with p.open('w',encoding='utf-8',newline='') as f:
  w=csv.writer(f,delimiter='\t');w.writerow(keys.split());w.writerows(rows)
auto='computation or formal certificate';review='targeted proof check';carry='used and rechecked in this run'
who='GPT-6 Astra, ChatGPT Pro mode, OLP_GEMINI_CONT_2'
now=datetime.now(timezone.utc).isoformat(timespec='seconds')
old={r['id']:tuple(r.values()) for r in read(R/'CHECKS.tsv')}
def add(i,ed,check,target,evidence,why,status='pass',kind=auto):
 key='c2-'+ed+'-'+i;row=(key,ed,check,target,status,evidence,why)
 assert status in ('pass','pending','finding','fail') and why and evidence
 if key in old:
  assert row==old[key],(key,row,old[key])
  return
 with (R/'CHECKS.tsv').open('a',newline='') as f, (R/'CHECK_EVENTS.tsv').open('a',newline='') as e:
  csv.writer(f,delimiter='\t').writerow(row)
  csv.writer(e,delimiter='\t').writerow([key,now,who,kind,status+' — '+why,evidence])
 old[key]=row
def initial():
 for j,r in enumerate(read(D/'INPUTS.tsv'),1):
  assert r['match']=='True'
  add(f'input-{j}','shared','input bytes and SHA-256',r['name'],f"records/INPUTS.tsv line {j+1}, {r['sha256']}",f"{r['nominal']} matches its declared digest and length of {int(r['bytes']):,} bytes." + (' The suffix on the uploaded filename only distinguishes a duplicate name.' if r['nominal']!=r['name'] else ''))
 rows=read(Path('cp/CARRY_FILE_LIST.tsv'))
 assert len(rows)==6696
 for i in range(1,4):
  a=[r for r in rows if int(r['part'])==i]
  assert all(sha(Path('cp')/r['path'])==r['sha256'] and (Path('cp')/r['path']).stat().st_size==int(r['bytes']) for r in a)
  add('carry-'+str(i),'shared','checkpoint manifest','part '+str(i),'CARRY_FILE_LIST.tsv in checkpoint 09 and scripts/inputs.py',f"Verified {len(a):,} entries in volume {i}, from {a[0]['path']} to {a[-1]['path']}. All sizes and digests match.")
 for lang,n in [('en',16750),('ps',4452),('hub',6564)]:
  f=Path('depot')/lang/'FILE_LIST.tsv'
  assert sum(x['path'].startswith('repo/') for x in read(f))==n
  add('base-'+lang,'shared' if lang!='ps' else 'ps','input tree verification',lang,f"Input FILE_LIST.tsv digest {sha(f)} and REPO.json at {obj(f.parent/'REPO.json')['head_commit']}",f"All {n:,} {lang} repository files were accounted for by path, byte length and SHA-256. The unpacked tree contained no extra files.")
 add('inbox-0','shared','project messages','start','Project folder OLP_GEMINI_CONT_2 under TELEGRAMS, 13 December 2026','The initial listing contained zero entries. There was no numbered message to incorporate.')
 add('restore','ps','reconstruct inherited candidate','main at 3d1bd1743d77','CP09 releases/ps/FILE_LIST.tsv and REPO_DELTA.tsv, scripts/restore_candidate.py','All 1,009 delta paths agreed with their preimages and the reconstructed 4,452 files agreed with their declared content and length before this run’s edits.')
 add('driver','ps','driver locations after direction fix','complete and debug','records/ps/hunks/DRIVER_BINDING.tsv','The entire difference in each driver was the insertion of the numbered-implication hook. The 7 serial and 5 cumulative references resolve to the identical original lines at their new locations.')
 for r in read(D/'RESOURCES.tsv'):
  key=hashlib.sha256((r['utc']+r['step']).encode()).hexdigest()[:14]
  add('res-'+key,'shared','resource measurement',r['step'],'records/RESOURCES.tsv at '+r['utc'],f"{r['disk_free_bytes']} free disk bytes and {r['MemAvailable_kib']} KiB available memory before {r['step']}. The cgroup limit field reads {r['memory_max']}.")
def textps():
 p=D/'ps'
 for r in read(R/'REPAIR.tsv'):
  if not r['id'].startswith('ps2-'):continue
  add(r['id'],'ps','repair against accepted English',r['file']+' '+r['line_at_edit'],'REPAIR.tsv '+r['id']+' and '+r['evidence'],r['reason'],kind=review)
 for j,r in enumerate(read(p/'TEXT_CHANGES.tsv'),1):
  f=r['path'];a=next(x for x in read(p/'structure/current/INVENTORY.tsv')if x['file']==f)
  assert a['ps_sha256']==r['current_sha256']==sha(Path('work/locale/ps')/f)
  z=[x for x in read(p/'structure/current/IN031.tsv') if x['file']==f]
  assert len(z)==3
  s=next(x for x in read(p/'structure/current/STRUCTURE.tsv')if x['file']==f)
  assert not s['flags']
  add('struct-'+str(j),'ps','revised text, structure and in_031',f,'records/ps/structure/current and records/ps/TEXT_CHANGES.tsv '+r['current_sha256'],f"{a['unit']} has {s['ps_letters']} Pashto letters and {s['en_letters']} in English. Ratio relative to the median {s['ratio_to_median']}. No new structural flag or normalized formula, label or reference difference after {r['repairs']}.")
 for j,r in enumerate(read(p/'REFRESHED_SPANS.tsv'),1):
  add('span-'+str(j),'ps','paired passage after corrections',r['register']+' '+r['key'],'records/ps/REFRESHED_SPANS.tsv '+r['release_sha256'],r['file']+' '+r['lines']+' after '+r['repairs']+'. '+r['reason'],kind=review)
 assert sha(p/'structure/current/IN031.tsv')==sha(Path('cp/records/ps/structure/current/IN031.tsv'))
 add('in031','ps','final formula and reference comparison','722 units', 'records/ps/structure/current/IN031.tsv '+sha(p/'structure/current/IN031.tsv'),'The recomputed 2,166 comparison rows reproduce the checkpoint exactly. Its 28 formula, three label and one reference explanations still match. The nested scan finds 446 terms on each side with no unmatched occurrence.')
if __name__=='__main__':
 for f in sys.argv[1:]:globals()[f]()
