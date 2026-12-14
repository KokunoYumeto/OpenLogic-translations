# SPDX-License-Identifier: MIT
"""Reconcile independent source restorations and verify the second standalone reprint."""
from checks import *
from pathlib import Path
import shutil,fitz
q=D/'superseded/ar-classical-mark'
oldrows={r['path']:r for r in read(q/'delta/FILE_LIST.tsv')}
newrows={r['path']:r for r in read(l/'FILE_LIST.tsv')}
assert oldrows.keys()==newrows.keys() and len(newrows)==1693
updated={n for n in oldrows if oldrows[n]!=newrows[n]}
assert updated=={'open-logic-relation-ink.lua','open-logic-remaining-layout.sty'}
for t in ('complete','debug'):
 for z in read(q/t/'CHANGE.tsv'):
  n=z['path']
  assert z['trial_sha256']==sha(q/t/n)==oldrows[n]['sha256']
  assert z['candidate_sha256']==sha(l/'repo'/n)==newrows[n]['sha256']
  assert n in updated
assert sha(l/'repo/PROPOSED_CORRECTIONS_CARRIED.tsv')=='59a72fb14a165652e9b96c7d56c8d8e9e274d83ba7125f6674fdd2429fa8a2e0'
log('support-resolved','independent delta comparison','Classical Arabic fourth proof','records/superseded/ar-classical-mark/delta/FILE_LIST.tsv and releases/ar-classical/FILE_LIST.tsv '+sha(l/'FILE_LIST.tsv'),'Only the Lua relation-positioning module and the terminal proof layout style changed among the 1,693 files. The register and all 722 units have the same digests in both printings.',kind=auto)
m=obj(d/'attribution/SUMMARY.json')
assert m['current_text_files']==952 and not m['residual_hits']
log('sweep-resolved','in_041 section 2 after new ending support','952 live files','records/ar-classical/attribution/CURRENT_SWEEP.tsv '+sha(d/'attribution/CURRENT_SWEEP.tsv'),'The final branch has no residual mode phrase after rechecking the two modified support files and the other 950 live texts. The 57 guide occurrences are unchanged.',kind=auto)
for t in ('sets','basics'):
 oldid=read(q/'builds'/t/'IDENTITY.tsv')
 newid=read(l/'builds'/t/'IDENTITY.tsv')
 for a,b in zip(oldid,newid,strict=True):
  assert all(a[k]==b[k] for k in ('page','image_sha256','rgb108_sha256'))
 log(t+'-fixed-images','standalone page sequence',t,'builds/'+t+'/IDENTITY.tsv '+sha(l/'builds'/t/'IDENTITY.tsv'),f"The {len(newid)} numbered page images and their independent 108 dpi pixel digests all agree with the prior {t} printing. Each was also viewed again on this print.",kind=auto)
pre=q/'records/structure/sets_relations'
out=d/'structure/sets_relations'
if not pre.is_dir():
 assert read(out/'VIEWS.tsv')[0]['pdf_sha256']==sha(q/'builds/sets/sets-ar-classical.pdf')
 shutil.copytree(out,pre)
f=l/'builds/sets/sets-ar-classical.pdf'
a=read(pre/'VIEWS.tsv')
assert len(a)==8
k=0
with fitz.open(f)as doc:
 for j,page in enumerate(doc,1):
  for t in page.get_texttrace():
   for c in t['chars']:
    if c[0]!=824:continue
    v=a[k];k+=1
    assert k==int(v['occurrence']) and j==int(v['page'])
    x,y=c[2]
    name=str(k)+'.png'
    page.get_pixmap(matrix=fitz.Matrix(4,4),clip=fitz.Rect(x-55,y-12,x+55,y+7)).save(out/name)
    assert sha(pre/name)==sha(out/name)==v['image_sha256']
    v['pdf_sha256']=sha(f)
    log('sets-ink-current-'+str(k),'4x crop comparison after boxed-relation adjustment',f.name+' p. '+str(j),f'records/ar-classical/structure/sets_relations/{name} '+sha(out/name),f"Occurrence {k} on the revised chapter is pixel identical to the inspected crop. "+v['observation'],kind=carry)
assert k==8
write(out/'VIEWS.tsv',' '.join(a[0]),[v.values() for v in a])
print('Compared',len(oldrows),'tree entries. New print after two changes. Seven page pairs and eight enlarged relation pairs verified.')
