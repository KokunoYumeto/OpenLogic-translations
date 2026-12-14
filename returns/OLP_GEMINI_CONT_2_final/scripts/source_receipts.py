# SPDX-License-Identifier: MIT
"""Tie the two initial comparison warnings to the individual final decisions."""
from events import *
for ed in ('fa','ar-classical'):
 p=D/ed/'structure/current'
 decisions=read(p/'RESULTS.tsv')
 inv=read(p/'INVENTORY.tsv')
 st=read(p/'STRUCTURE.tsv')
 flags={s['file']for s in read(p/'FLAG_REVIEW.tsv')}
 assert len(inv)==len(st)==722 and len(decisions)==2166
 assert all(not int(r['unexplained']) for r in decisions)
 assert all(x['file']in flags or not x['flags'] for x in st)
 for r,x in zip(inv,st,strict=True):
  assert r['file']==x['file']
  a=[j for j in decisions if j['file']==r['file']]
  assert sorted(o['test'] for o in a)==['formula','label','ref']
  for k in ('structure-','031-formula-','031-label-','031-ref-'):
   key='c2-'+ed+'-'+k+r['unit']
   assert old[key][3:5]==(r['file'],'pass'),key
 prefix='records/'+ed+'/structure/current/'
 a,b,c=[sum(int(r[k]) for r in decisions)for k in ['registered','read_in_context','matched_typography']]
 add('comparison-readback',ed,'in_031 receipt reconciliation','722 units',prefix+'RESULTS.tsv '+sha(p/'RESULTS.tsv'),f'Each of the 722 file keys has three passing comparison entries. The {a+b+c:,} residual occurrences comprise {a:,} register links, {b:,} contextual readings and {c:,} typographical matches. No occurrence is unexplained.')
 add('flags-readback',ed,'structural receipt reconciliation','722 units',prefix+'STRUCTURE.tsv '+sha(p/'STRUCTURE.tsv')+', FLAG_REVIEW.tsv '+sha(p/'FLAG_REVIEW.tsv'),f'All 722 structural decisions are present. The review of {len(flags)} separate file paths includes every current structural flag.')
 print(ed,a,b,c,len(flags))
