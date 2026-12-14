# SPDX-License-Identifier: MIT
"""Append the three initial Pashto page decisions superseded by magnification."""
from events import *
D1=D/'ps'; L=R/'releases/ps'
old=D/'superseded/ps-first'
obs={599:'In table 54.2 the upper points of the two diamond signs intersect the middle horizontal rule. The top letter strokes have insufficient clearance.',602:'In table 54.3 the five right-hand diamond tips meet their respective upper borders. The packed rows leave little space for descenders.',604:'In table 54.5 the lower two diamonds meet the cell separator. The upper signs are flush with the top edge.'}
def first():
 v=D1/'views/complete/identical.tsv'
 a=read(v)
 for r in a:
  i=int(r['page'])
  if i not in obs:continue
  r['observations']=obs[i];r['verdict']='finding'
  add(f'reopen-{i}','ps','enlarged modal rule table',f'first complete page {i}',f"records/ps/modal and initial page {i} image "+r['image_sha256'],obs[i],'finding',review)
 assert sum(r['verdict']=='finding' for r in a)==3
 write(v,' '.join(a[0]),[r.values() for r in a])
 sys.path.insert(0,'run/scripts/ps')
 from collect_views import collect
 collect('complete')
def final():
 for t in ('complete','debug'):
  a=read(old/f'PAGE_RECORDS_{t}.tsv')
  b=read(L/f'PAGE_RECORDS_{t}.tsv')
  assert len(a)==len(b)
  refreshed=[]
  for n,(r,s) in enumerate(zip(a,b),1):
   assert s['verdict']=='pass'
   if r['image_sha256']!=s['image_sha256']:
    refreshed.append(n)
    assert r['verdict']=='finding' and s['observations']!=r['observations']
   else:assert r['verdict']=='pass' and r['observations']==s['observations']
  assert refreshed==([599,602,604] if t=='complete' else [575,579,582])
  add('table-correction-'+t,'ps','post-repair views',t,'records/ps/'+t+'/DRAFT_IDENTITY.tsv',f"Only pages {', '.join(map(str,refreshed))} changed in {t}. Fresh observations resolve the three rule contacts. All other images have matching identities at both sizes.",kind=review)
if __name__=='__main__':globals()[sys.argv[1]]()
