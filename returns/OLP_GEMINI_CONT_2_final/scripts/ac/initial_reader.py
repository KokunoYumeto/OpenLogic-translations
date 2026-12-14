# SPDX-License-Identifier: MIT
"""Preliminary order screen of one printing before the bibliography and references settle.
This saves substantial triage time. Final gates and physical page observations must be
run on the converged, linked outputs even if this initial screen is clean.
"""
from reader_common import *
import collections
import st_fcenter as fc,st_tag_audit as tag,st_qed as qed,st_qed_aux as starts,st_qed_notes as ends,inference_bars as bars
from order_evidence import conversions,CONVERSION_HEADER
def initial(t,n):
 raw,b,_=paths(t)
 p=b/'passes'/str(n)/raw.name
 folder=Path('ac_temp/reader')/'initial'/b.parent.name/t/str(n)
 folder.mkdir(parents=True,exist_ok=True)
 print(t,n,sha(p),flush=True)
 q=folder/'marks'
 qed.check(p,q)
 try:starts.check(p,p,q)
 except ValueError:
  deferred=re.findall(r"\\global\\def\\mark[ivxlcdm]+proof[ivxlcdm]*\{",p.with_suffix(".aux").read_text())
  info=load(q/"QED.json")
  print(len(deferred),"proof markers scheduled for subsequent printing",flush=True)
  if b.parent.name=="acproofs" and n==1:
   assert info["numbered_proofs"]==info["located"]+len(deferred)
  else:
   print("Reference and page assignments still shifting. Require the final proof boundary check after convergence.",flush=True)
 import clearance
 try:clearance.measure(t,q,p)
 except AssertionError:print('Rim inspection needed on interim print.',flush=True)
 ends.inspect(p,q,'magnify')
 a,r=fc.analyze(p,folder/t)
 save(folder/'SUMMARY.json',a)
 print(a,flush=True)
 candidates=[];chars=collections.Counter();missing=[];truncated=[]
 with fitz.open(p)as d:
  for z,x in tag.candidates(d):candidates.append([z[0],z[1],z[2],z[3],z[4],z[-1],' '.join(f'{ord(k):04X}'for k in x)])
  for i,pg in enumerate(d,1):
   w,nd,h=inspect_page(pg)
   if nd or h:missing.append([i,w,nd,len(h)])
   c=fc.trace(pg);s=''.join(y[0]for y in c)
   if any(u in s for u in ['−←','⇒','(1)⇐',')1(⇐','→Elim']):
    for item in re.finditer(r'−←|⇒|.\d.⇐.\d.|→Elim',s):
     j=item.start()
     truncated.append([i,j,','.join(f'{ord(k):04X}'for k in s[max(j-15,0):j+8]),s[j:j+2]=='−←'])
   for sp in pg.get_texttrace():
    chars.update((sp['font'],c[1]) for c in sp['chars'] if c[0]==65533)
  cv=conversions(p)
  for pg in {row[0]for row in cv}:
   d[pg-1].get_pixmap(dpi=130).save(folder/f'conversions-{pg}.png')
 dump(folder/'MAPPING.tsv','font gid raw_CMap_replacements',[[k[0],k[1],n]for k,n in chars.most_common()])
 dump(folder/'HEALTH.tsv','page words nd raw',missing)
 dump(folder/'TAG.tsv','page x0_pt x1_pt baseline_pt class parenthesis_verdict codes',candidates)
 dump(folder/'OTHER.tsv','page index context_codes long_arrow',truncated)
 dump(folder/'CONVERSIONS.tsv',CONVERSION_HEADER,cv)
 print('tags',collections.Counter(round(z[1],1) for z in candidates),'missing',missing[:20],'mappings',chars.most_common(20),flush=True)
 print('conversions',collections.Counter(q[-2]for q in cv),flush=True)
 bars.analyze(p,folder/'bars')
if __name__=='__main__':initial(sys.argv[1],int(sys.argv[2]))
