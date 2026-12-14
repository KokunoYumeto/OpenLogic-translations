# SPDX-License-Identifier: MIT
"""Re-anchor the dated November sync and the two inherited claims files.
The main-branch Arabic locations and dispositions are not Classical Arabic decisions.
Only the row identity and English locator from that branch are used here.
"""
from ac_proposals_audit import *
@cache
def heads():
 r=read(R/'PROPAGATION.tsv')
 t=read('run/records/ar/sync/PROPAGATION.tsv')
 assert len(r)==len(t)==1565
 for j,(old,anchor) in enumerate(zip(r,t),1):
  assert old['path']==anchor['file'] and old['change_id']==anchor['change_id'] and int(anchor['row'])==j
 return [(j,x,x['path'],a['english_lines'])for j,(x,a)in enumerate(zip(r,t),1)]
def near(f,en,ix,pad=1):
 z=[k for k in byfile[f] if interval(H[k]['en'],en)<=pad]
 for n in err[f]:
  if interval(er[n-1]['en'],en)<=pad:z.extend(ix[n])
 return list(dict.fromkeys(z))
def claims(src,ix):
 for j,v in enumerate(src,1):
  f,_,ac0=v['file_and_line'].partition(':'); k,options,q=lead(v)
  old=v['english_a699128f'];text=flat(old);pn=v['proposal']
  if k.startswith('E'):
   n=int(k[1:]);keys=list(ix[n]);en=er[n-1]['en']
  elif not k:
   assert src is prior and j==276
   en='77-82';keys=[]
  else:
   m=re.search(r'\[at L(\d+)',old);num=int(m[1])if m else 0
   tags=options.split();hits=[]
   if num:
    dist=min(abs(H[y]['raw']-num) if num < H[y]['raw'] else interval(H[y]['en'],str(num))for y in tags)
    hits=[y for y in tags if interval(H[y]['en'],str(num))<=max(1,dist)]
   else:
    hits=[y for y in tags if text and text in [flat(H[y]['old']),flat(H[y]['body'])]]
    if not hits:
     hits=[y for y in tags if flat(H[y]['old']) and flat(H[y]['old']) in text and len(flat(H[y]['old']))>18]
   keys=hits or [k]
   if q<0.91 and not hits:
    # Resolve shortened / stale quotes against the translated locator as well.
    c=first(ac0)
    if c:
     dist=min(interval(H[y]['ac'],str(c))for y in tags)
     if dist<=4:keys.extend(y for y in tags if interval(H[y]['ac'],str(c))==dist)
   keys=list(dict.fromkeys(keys)); en=H[keys[0]]['en']
  # Generic opening delimiters or stale proof starts in the inherited claims can outscore
  # the actual passage. Re-anchor from the text under review in those particular cases.
  if (src is draft and j==274) or (src is prior and j==170):
   assert 'This is fairly intuitive: a curve' in old
   keys=['470-06'];en=H[keys[0]]['en']
  if (src is draft and j==845) or (src is prior and j==465):
   assert 'نيومان' in v['edition_rendering']
   keys=['483-77'];en=H[keys[0]]['en']
  if (src is draft and j==1005) or (src is prior and j==539):
   assert 'finiteaxiomatizability' in f
   keys=['479-35','479-36'];en=H['479-35']['en']
  if src is prior and j==234:en='30';keys=[]
  for n in err[f]:
   if interval(er[n-1]['en'],en)<=1 and ('E'+str(n)) in ix[n]:keys.extend(ix[n])
  yield j,f,en,mapped(f,en,1),list(dict.fromkeys(keys)),q
def sync():
 for j,x,f,en in heads():
  ac=mapped(f,en,2)
  a=loc(P,f,ac)
  def cov(z):
   b=bag(z)
   return round(sum((bag(a)&b).values())/sum(b.values()),4) if b else ''
  yield j,x,f,en,ac,cov(x['old']),cov(x['new'])
if __name__=='__main__':
 for j,x,f,en,ac,m,n in sync():
  if n and m and m<n and not byfile[f] and not err[f]:print(j,f,en,ac,m,n)
