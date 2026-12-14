# SPDX-License-Identifier: MIT
"""Reproduce the in_026 text triage on the supplied Modern Standard Arabic tree. These scores are not decisions."""
import csv,re,json,collections,hashlib,sys,functools
from pathlib import Path
AR=Path('baseline/ar')
EN=Path('trees/en')
SYNC=AR/'evidence/sync-20261130'
OUT=Path('run/records/ar/sync')
WORK=Path('sync_ar')
def read(p):
 with p.open(encoding='utf-8-sig') as f:return list(csv.DictReader(f,delimiter='\t'))
def write(p,rows,cols=None):
 with p.open('w',encoding='utf-8',newline='') as f:
  w=csv.DictWriter(f,cols or rows[0].keys(),delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(rows)
def sha(x):return hashlib.sha256(x.encode()).hexdigest()
def norm(s):return ' '.join(s.replace('!!^','!!').replace(r'\Olref',r'\olref').replace('{}','').split())
def split(s):return [p.strip() for p in s.split('[... edit ...]') if p.strip()]
def score(seg,t):
 s=norm(seg)
 if not s:return 0.
 if s in t:return 1.
 a=s.split()
 if len(a)<=3:return 0.
 return sum(' '.join(a[i:i+3]) in t for i in range(len(a)-2))/(len(a)-2)
def ss(a,t):return sum(score(x,t) for x in a)/len(a) if a else 0.
rows=read(SYNC/'PROPAGATION.tsv')
carried=read(SYNC/'ENGLISH_ERRATA_CARRIED.tsv')
diff=next(Path('inputs/english').glob('*.diff')).read_text()
changed=set(re.findall(r'^diff --git a/(.*?) b/',diff,re.M))
@functools.lru_cache(None)
def readfile(p):return p.read_text(encoding='utf-8-sig')
def triage(i,r):
 f=r['path'];t=norm(readfile(AR/f));e=norm(readfile(EN/f))
 old,new=split(r['old']),split(r['new'])
 a,b=ss(old,t),ss(new,t)
 tag='NO_EDIT'
 if r['status']=='applied':
  if all(v.strip().startswith('%') for v in (r['old'],r['new'])) and all(norm(s) in e for s in new):tag='ACCEPTED_COMMENT'
  elif not new:tag='NO_NEW_FRAGMENT'
  elif b>=.55 and b>a+.10:tag='STILL_NEW'
  elif a>=.55 and a>b+.10:tag='REVERTED'
  else:tag='UNCLEAR'
 if r['status']=='restored':tag='RESTORED'
 return dict(row=i,old_score='%.5f'%a,new_score='%.5f'%b,triage=tag,in_EN=f in changed,status=r['status'],change_id=r['change_id'],file=f)
tri={i:triage(i,r) for i,r in enumerate(rows,1)}
if __name__=='__main__':
 write(OUT/'INITIAL.tsv',list(tri.values()))
 print(collections.Counter((v['change_id'][0],v['triage'],v['in_EN']) for v in tri.values()))
