# SPDX-License-Identifier: MIT
"""Identify the two findings on the linked but superseded Persian readers."""
from checks import *
before=D/'superseded/fa-table';release=before/'releases/fa'
for x in read(before/'BUILD_FILES.tsv'):
 q=before/x['path']
 assert q.stat().st_size==int(x['bytes']) and sha(q)==x['sha256']
for t in ('complete','debug','sets','basics'):
 folder=release/'builds'/t;g=obj(folder/'GATES.json')
 pp=release/f'PAGE_RECORDS_{t}.tsv'
 pages=read(pp)
 assert len(pages)==g['pages'] and g['pdf_sha256']==sha(folder/g['pdf'])
 bad=[int(r['page'])for r in pages if r['verdict']!='pass']
 assert bad=={'complete':[470],'debug':[443]}.get(t,[])
 retained=read(folder/'RETAINED_VIEWS.tsv')
 assert len(retained)==len(pages)
 if t=='complete':
  assert [int(x['page'])for x in retained if x['basis']!='same physical page and identical PNG']==[18,19,20,21,804,806,808]
 for n,r in enumerate(pages,1):
  assert r['page']==str(n) and sha(folder/'view'/f'{n:04d}.png')==r['image_sha256']
  if t in ('sets','basics'):continue
  log('table-print-'+t+'-'+str(n),'physical page on superseded linked print',g['pdf']+' page '+str(n),'records/superseded/fa-table/releases/fa/'+pp.name+' '+r['pdf_sha256']+', PNG '+r['image_sha256'],r['observations'],r['verdict'])
 if t in ('sets','basics'):continue
 log('table-print-all-'+t,'visual decision on previous reader',g['pdf'],'records/superseded/fa-table/releases/fa/builds/'+t+'/RETAINED_VIEWS.tsv '+sha(folder/'RETAINED_VIEWS.tsv'),f"Of {len(pages)} observed pages in {t}, one requires a new layout at {bad[0]}. "+('The earlier seven changed images were also checked directly and showed updated contents and bibliography.'if t=='complete'else 'This also resolves the earlier concern about the marginal label on page 614. The converged placement was separate.'),'finding')
print('All prior table print receipts reconciled.')
