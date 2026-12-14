# SPDX-License-Identifier: MIT
"""Bind magnified table inspections to actual final readers."""
from checks import *
def probe():
 a,b=read(d/'table_trials/probe/DETAILS.tsv')
 assert a['rule_rectangle_bp']==b['rule_rectangle_bp'] and a['driver_sha256']==b['driver_sha256']
 assert a['header_codepoints_hex']!=b['header_codepoints_hex'] and a['verdict']=='finding'and b['verdict']=='pass'
 for x in [a,b]:
  folder=d/'table_trials/probe'/x['variant']
  assert sha(folder/'grid.png')==x['png_sha256']and sha(folder/'proofs.pdf')==x['pdf_sha256']
  log('table-probe-'+x['variant'],'OLP-0394 layout control',x['variant']+' page 2','records/fa/table_trials/probe/DETAILS.tsv '+x['png_sha256'],x['observations']+' Rule coordinates in PDF points '+x['rule_rectangle_bp']+'.',x['verdict'])
def bind(t):
 path=d/'table_trials/release'/t;stats=obj(path/'TEST.json')
 assert stats['physical_rows_match'] and stats['physical_header_matches'] and stats['numeric_source_check']
 values=read(path/'VALUES.tsv');assert len(values)==9 and all(r['matches']=='1'for r in values)
 bars=d/'structure/bars'/t
 assert stats['pdf_sha256']==obj(bars/'RESULT.json')['pdf_sha256']
 assert stats['page']=={'debug':443,'complete':470}[t]
 log('table-calculation-'+t,'OLP-0394 nine assignments and header order',t+' p. '+str(stats['page']),'records/fa/table_trials/release/'+t+'/TEST.json, VALUES.tsv '+sha(path/'VALUES.tsv'),f"The {t} reprint has its outer negation before the first occurrence of the antecedent and the inner conditional enclosed. All 72 cells agree at their physical column positions with the source tokens and independent three-valued calculation.",kind=auto)
 for row in read(bars/'VISUAL.tsv'):
  n=row['page']
  assert row['verdict']=='pass' and row['image_sha256']==sha(bars/f'{int(n):04d}.png')
  log('table-view-'+t+'-'+n,'physical grid and divider review',t+' p. '+n,'records/fa/structure/bars/'+t+'/VISUAL.tsv '+row['image_sha256'],row['observation'])
if __name__=='__main__':
 probe()
 for t in sys.argv[1:]:bind(t)
