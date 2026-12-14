# SPDX-License-Identifier: MIT
"""Each mathematical, label and target difference needs an exact proposal interval or a separate reading."""
import sys
sys.path.insert(0,'run/scripts')
from ac_proposals import *
REG=defaultdict(list)
for k,f,en,ar,a,b,why,ok,m in reviews():
 if en!='-':REG[f].append((k,en,ar,why))
def key(x):return x[0].translate(str.maketrans('٠١٢٣٤٥٦٧٨٩','0123456789')).replace(r'\,','').replace(r'\!','').replace('~','').replace(r'\allowbreak','').replace(r'\quad','').replace(r'\qquad','').replace('\\:','').strip('$').strip('،.,')
def cases():
 for i,g in enumerate(json.load(open('ac_temp/now/gaps.json')),1):
  f=g['file'];kind=g['kind']
  leftover=[];handled=[]
  pairs=Counter(map(key,g['en'])) & Counter(map(key,g['ar']))
  for ed,ix in [('en',1),('ar',2)]:
   match=pairs.copy()
   for v in g[ed]:
    l=v[1];hi=l+v[2].count('\n')
    opts=[z for z in REG[f]if interval(z[ix],rng(l,hi))==0]
    if match[key(v)]:
     match[key(v)]-=1;handled.append((ed,v,'typography','Spacing, delimiters, punctuation or numeral glyphs only.'))
    elif opts:
     k,e,m,w=min(opts,key=lambda z:(bound(z[ix])[1]-bound(z[ix])[0],z[0]));handled.append((ed,v,k,w))
    else:leftover.append((ed,v))
  yield i,f,kind,leftover,handled
if __name__=='__main__':
 out=list(cases())
 print(len(out),sum(len(z[3])for z in out),sum(len(z[4])for z in out))
 for i,f,k,r,a in out:
  if not r:continue
  if len(sys.argv)>1 and not int(sys.argv[1])<=i<=int(sys.argv[-1]):continue
  print(i,Path(f).stem,k[0],*[ed[0]+str(v[1])+':'+v[0][:62] for ed,v in r[:12]],'+'+str(len(r)-12)if len(r)>12 else '')
def freeze():
 target=O.parent/'structure/phase2'
 tsvout=[]
 for i,f,k,r,a in cases():
  for ed,v,m,w in a+[(ed,v,'review','')for ed,v in r]:
   tsvout.append([i,f,k,ed,v[1],v[2],m,w])
 (target/'CANDIDATES.tsv').write_bytes(tsv('case file kind side line passage source reason',tsvout))
