# SPDX-License-Identifier: MIT
"""Attach the full mark and overlay scans to the first corrected book output."""
from reader_common import *
import shutil,st_qed,st_qed_aux,clearance,relations
def retain(t):
 assert t in BOOKS
 folder=Path('run/records/superseded/ar-classical-terminal',t)
 p=paths(t)[0]
 q=Path('acresolved',t,'passes/1',p.name)
 dest=folder/'reader'
 tmp=Path('ac_temp/reader/resolved-'+t+'-1')
 h=sha(q)
 assert sha(folder/q.name)==h
 if not (tmp/'marks/CLEARANCE.json').is_file():
  st_qed.check(q,tmp/'marks')
  st_qed_aux.check(q,q,tmp/'marks')
  clearance.measure(t,tmp/'marks',q)
 if not (tmp/'rel/SUMMARY.json').is_file():
  relations.inspect(t,q,tmp/'rel','initial')
 m=load(tmp/'marks/QED.json');x=load(tmp/'marks/CLEARANCE.json');a=load(tmp/'rel/SUMMARY.json')
 assert m['pdf_sha256']==x['pdf_sha256']==a['pdf_sha256']==h
 assert m['equal_counts'] and not m['proof_page_flags']and m['aux_sha256']==sha(q.with_suffix('.aux'))
 assert x['measured']==m['located']=={'complete':771,'debug':743}[t]
 assert x['inspect']==x['inner_pixels']==x['outside_first_fifth']==0
 assert not a['found'] and a['negations']==a['intersections']=={'complete':334,'debug':310}[t]
 for sub in ('rel','marks'):shutil.copytree(tmp/sub,dest/sub,dirs_exist_ok=True)
def register(t):
 import checks
 base=Path('run/records/superseded/ar-classical-terminal',t)
 root=str(base.relative_to('run'))+'/reader/'
 w=base/'reader'
 f=base/paths(t)[0].name
 m=load(w/'marks/QED.json');x=load(w/'marks/CLEARANCE.json');a=load(w/'rel/SUMMARY.json')
 assert m['pdf_sha256']==x['pdf_sha256']==a['pdf_sha256']==sha(f)
 assert x['table_sha256']==sha(w/'marks/CLEARANCE.tsv') and a['pairs_sha256']==sha(w/'rel/PAIRS.tsv')
 assert len(read(w/'marks/QED_BINDINGS.tsv'))==m['numbered_proofs']==m['located']==x['measured']
 assert all(r['result']=='pass'for r in read(w/'marks/CLEARANCE.tsv'))
 z,=[r for r in read(w/'rel/PAIRS.tsv')if r['relation_code']=='U+22A8']
 assert z['verdict']=='pass'and all(r['verdict']=='pass'for r in read(w/'rel/PAIRS.tsv'))
 checks.log('first-fixed-ends-'+t,'reprinted physical proof terminals',f.name,root+'marks/QED_BINDINGS.tsv and CLEARANCE.tsv, PDF '+sha(f),f"The first corrected {t} pass contains {x['measured']} clear squares, all on the left in their own proof intervals. The minimum white rim measures {x['minimum_rim_pt']} PDF points.",kind=checks.auto)
 checks.log('first-fixed-strokes-'+t,'reprinted overlay ink',f.name,root+'rel/PAIRS.tsv, PDF '+sha(f),f"All {a['intersections']} transverse strokes intersect their relation contours. For the previously unmarked double tack on page {z['page']}, one point in the shared ink is at horizontal {z['witness_x_pt']} and vertical {z['witness_y_pt']} PDF points.",kind=checks.auto)
def narrow_diagnostic():
 import checks
 base=Path('run/records/superseded/ar-classical-terminal/debug/reader')
 r=base/'raster'
 a=load(r/'CLEARANCE.json')
 z,=[row for row in read(r/'CLEARANCE.tsv')if row['result']=='inspect']
 b=base/'marks'
 y,=read(b/'NARROW.tsv')
 assert a['table_sha256']==sha(r/'CLEARANCE.tsv') and sha(b/'NARROW.tsv')==load(b/'CLEARANCE.json')['narrow_sha256']
 assert y['page']==z['page']=='122' and y['marker']==z['marker']=='2' and y['raster_pt']==z['outer_gap_capped_2.5pt']
 assert y['adjacent_codes']=='U+1EE22' and y['verdict']=='clear' and y['pdf_sha256']==a['pdf_sha256']
 assert sha(b/y['file'])==y['image_sha256']and float(y['verified_clear_band_pt'])>=.07
 prm='records/superseded/ar-classical-terminal/debug/reader/'
 checks.log('corner-raster','diagnostic rim alarm','first corrected debug p. 122 marker 2',prm+'raster/CLEARANCE.tsv, PDF '+a['pdf_sha256'],'One of 743 rim measurements falls inside the automatic review band. At 1728 dpi the closest exterior pixel lies 0.0858 point from the square. The interior is white. A contour check is needed.','finding',checks.auto)
 checks.log('corner-outline','diagnostic rim check','first corrected debug p. 122 marker 2',prm+'marks/NARROW.tsv and '+y['file']+' '+y['image_sha256'],'The bottom dot of the adjacent letter at glyph position 2666 is above and to the right of the square. The full marker plus a 0.070 point outer band is disjoint from the glyph outline. At 65-fold magnification a white diagonal gap remains at the closest corner.')
if __name__=='__main__':
 for t in sys.argv[1:]:
  retain(t)
  register(t)
  if t=='debug':narrow_diagnostic()
