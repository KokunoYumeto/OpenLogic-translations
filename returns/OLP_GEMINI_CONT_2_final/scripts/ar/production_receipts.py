# SPDX-License-Identifier: MIT
"""Account for native convergence, link destination and revised outline checks."""
import sys,csv
from pathlib import Path
sys.path.insert(0,'run/scripts')
from events import *
def log(t):
 d=D/'ar';l=R/'releases/ar';b=l/'builds'/t
 g=obj(b/'GATES.json')
 table=d/'navigation'/(t+'.tsv')
 z=obj(table.with_suffix('.json'))
 assert sha(table)==z['table_sha256'] and sha(b/g['pdf'])==g['pdf_sha256']==z['pdf_sha256']
 assert z['result']=='pass' and z['links']==g['rectangles'] and sum(z['categories'].values())==len(read(table))
 assert not g['ascii_udf'] and not g['raw_markers'] and not g['notdef']
 ext=z['categories'].get('link_uri',0)
 add('destinations-'+t,'ar','independent PDF navigation','linked '+t,'records/ar/navigation/'+t+'.tsv '+sha(table),f"The {t} file resolves {z['destinations']:,} named destinations. Checked {z['bookmarks']} bookmark actions and {z['links']-ext:,} internal link areas against the page table. The {ext} external areas have valid HTTP or HTTPS targets. No network request was made.")
 if t in ('basics','sets'):return
 native=obj(b/'NATIVE.json')
 proof=d/'proof_tables'/t
 events=read(proof/'PRINT_COMPARISON.tsv')
 assert len(events)==native['passes'] and events[-1]['pdf_sha256']==g['source_pdf_sha256']==native['sha256']
 assert len({r['sha256_excluding_dates_and_id'] for r in events})==1
 aux=read(proof/'CONVERGENCE.tsv')
 assert all(x['supplied_sha256']==x['resulting_sha256'] for x in aux)
 add('native-'+t,'ar','native stream and auxiliary convergence',t,'records/ar/proof_tables/'+t+'/PRINT_COMPARISON.tsv and CONVERGENCE.tsv '+sha(proof/'CONVERGENCE.tsv'),f"The {t} job converged in {native['passes']} passes on {g['pages']} pages. All {len(aux)} starting auxiliary files reproduced their supplied digests. Excluding creation and modification times and trailer IDs, native streams share SHA-256 {events[-1]['sha256_excluding_dates_and_id']}.")
 note=b/'OUTLINE.tsv'
 if note.is_file():
  values=read(note)
  assert sha(note)==obj(b/'OUTLINE.json')['changes_sha256']
  for r in values:
   add('outline-'+t+'-'+r['bookmark'],'ar','PDF bookmark title',t+' outline number '+r['bookmark'],f"releases/ar/builds/{t}/OUTLINE.tsv object {r['xref']}, page {r['page']}",r['reason']+' Destination '+r['destination']+' remains bound to physical page '+r['page']+'.')
 add('ascii-'+t,'ar','undefined identifier regression',t,'releases/ar/builds/'+t+'/ASCII_UDF.tsv '+sha(b/'ASCII_UDF.tsv'),f"In addition to the implicit word boundaries used by the original probe, the independent ASCII boundary check tested {g['words_scanned']:,} words of {t} without exposing the marker next to Arabic script.")
if __name__=='__main__':
 for t in sys.argv[1:]:log(t)
