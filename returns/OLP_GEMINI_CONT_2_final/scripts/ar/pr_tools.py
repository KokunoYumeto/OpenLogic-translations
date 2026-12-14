# SPDX-License-Identifier: MIT
"""Locate disputed passages by adjacent ordered TeX landmarks, retaining both sides of the diff for review."""
import pr_map as p
from pr_text import reasons
from pathlib import Path
from functools import cache
import re, json, sys,csv,hashlib,collections,difflib, argparse
OUT=p.OUT
ORIG=Path('baseline/ar')
def rows(f):
 with Path(f).open(encoding='utf-8-sig') as g:return list(csv.DictReader(g,delimiter='\t'))
def save(name,fields,seq):
 if 'reason' in fields.split():
  j=fields.split().index('reason')
  seq=[list(v) for v in seq]
  for v in seq:v[j]=reasons(v[j])
 with (OUT/name).open('w') as g:
  w=csv.writer(g,delimiter='\t');w.writerow(fields.split());w.writerows(seq)
def sha(s):return hashlib.sha256(s.encode()).hexdigest()
def short(s,m):
 if len(s)<=m:return s
 return s[:m//2]+' … '+s[-m//2:]
@cache
def sync():
 d=collections.defaultdict(list)
 for n,r in enumerate(rows(ORIG/'evidence/sync-20261130/PROPAGATION.tsv'),1):d[r['path']].append((n,r))
 return d
def linked(f,i,j):
 z=p.norm(' '.join(p.read(ORIG,f)[max(0,i-1):j]))
 return [(n,r['status'])for n,r in sync()[f] if any(p.norm(t)in z for t in [r['new'],r['old']] if len(p.norm(t))>7)]
def location(k):
 h=p.H[k]; f=h['path'];a,b,i,j,m=p.pos(h)
 return f,a,b,i,j,m
def show(n,m=240,wide=False):
 f,a,b,i,j,x=location(n)
 h=p.H[n];lhs,rhs=p.focus(h['old'],h['new'])
 z=p.clean(' '.join(p.read(p.AR,f)[max(0,i-1-int(wide)*2):j+int(wide)*2]))
 print(n+('!' if x=='drift' else ''),Path(f).stem,a, str(i)+'-'+str(j),short(lhs,60),'>',short(rhs,65),','.join(str(q)for q,_ in linked(f,i,j)))
 print(short(z,m))
 if x=='drift' or wide:print('EN',short(p.clean(' '.join(p.read(p.EN,f)[max(a-1,0):b])),m))
def main():
 g=argparse.ArgumentParser()
 g.add_argument('sections',nargs='*');g.add_argument('-w',action='store_true');g.add_argument('-m',type=int,default=240);g.add_argument('-a',action='store_true')
 args=g.parse_args()
 if args.a:p.AR=Path('work/locale/ar')
 for k in p.H:
  if not args.sections or any((x.split(':')[0]<=k<=x.split(':')[1] if ':'in x else k.startswith(x))for x in args.sections):show(k,args.m,args.w)
if __name__=='__main__':main()
def both(seq):
 p.AR=Path('work/locale/ar')
 for e in seq:
  k,rng=(e.split(':')+[''])[:2]
  f,a,b,i,j,m=location(k);z=p.read(p.AR,f)
  if rng:i,j=map(int,rng.split('-'))
  print(k,Path(f).stem,'EN',a,b,p.H[k]['old'])
  print('\n'.join(f'{k} {z[k-1]}' for k in range(i,min(j,len(z))+1)))
