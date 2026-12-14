# SPDX-License-Identifier: MIT
"""Apply Arabic November fragment inversions to a disposable copy. Preserve accepted changes and local typography."""
from sync_map import *
import shutil
# Each number denotes the one-based logical record in the original TSV.
# Cases considered separately because the accepted and proposed edits touch the same paragraph.
keep={153,137,199,288,290,300,354,372,389,396,450,452,453,454,501,538,542,551,563,564,571,574,576,605,
 659,668,795,830,855,966,975,1007,1009,1019,1022,1080,1083,1110,1147,1148,1204,1270,1453,1461,1514,1516,1517}
handled_elsewhere={921}
# Earlier changes made explicit direct use of these lines. Their associated wrappers will be retired in reverse order.
unwrap={1551,1552,1553,1554,1555,1558,1559,1560}
def doit():
 dest=arfile
 assert str(dest)=='sync_ar/restored'
 shutil.copytree(AR/'content',dest/'content',dirs_exist_ok=True)
 edits=[];skips=[];allids=[]
 for i in reversed(list(tri)):
  v=tri[i];f=v['file'];r=rows[i-1]
  if i<122 or i in handled_elsewhere or i in keep or v['triage'] not in ('UNCLEAR','STILL_NEW') or not P[f] or '/biographies/' in f:continue
  if i>=1549 and i not in unwrap:continue
  p=dest/f;raw=p.read_bytes()
  old,new=split(r['old']),split(r['new'])
  eol='\r\n' if b'\r\n' in raw else '\n'
  t=raw.decode().replace('\r\n','\n')
  if i in (1117,1053):old,new=old[:1],new[:1]
  if i in (1436,1209,1160,1015,663,198,194):continue
  if len(old)!=len(new) or any(t.count(s)!=1 for s in new):
   skips.append([i,f,len(old),len(new),[t.count(s) for s in new]])
   continue
  cand=t
  for j,(s,z) in enumerate(zip(new,old),1):
   assert cand.count(s)==1,(i,j)
   a=cand.index(s)
   line=1+cand[:a].count('\n')
   origline=readfile(AR/f)[:readfile(AR/f).find(s)].count('\n')+1 if s in readfile(AR/f) else getloc(i)
   h=nearest(P,f,ar2en(f,origline))
   if s==z:continue
   edits.append(dict(row=i,part=j,file=f,line=line,anchor=origline,near=h[2],before=s,after=z))
   cand=cand.replace(s,z)
  allids.append(i)
  p.write_bytes(cand.replace('\n',eol).encode())
 print(len(allids),'inversions',len(edits),'fragments',len(set(x['file'] for x in edits)),'files')
 print(len(skips),'skips', ' '.join(str(s[0]) for s in sorted(skips)))
 write(WORK/'fragments.tsv',edits)
 (WORK/'skips.json').write_text(json.dumps(skips))
if __name__=='__main__':doit()
