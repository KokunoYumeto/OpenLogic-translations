# SPDX-License-Identifier: MIT
"""Plan each native link in the two pre-convergence impressions for comparison with the final checks."""
from reader_common import *
import parallel_links as links
import collections
out=R/'structure/interim_links'
def audit(name,t):
 f=Path('run/records/superseded/ar-classical-'+name)/t/paths(t)[0].name
 h=sha(f)
 rows=[];hits=[];totals=collections.Counter()
 with fitz.open(f)as doc:n=len(doc)
 links.WORKERS=3
 for i,(g,a,c) in links.planning(f,n):
  rows.append([i,len(g),c['glyphs_scanned'],c['pieces'],len(a)])
  totals.update(c)
  for z in a:
   p,k,x,box,owner,other=z
   assert k=='foreign contact' and p==i
   hits.append([p,x,owner.ordinal,owner.kind,'U+%04X'%ord(owner.char),other.ordinal,other.kind,'U+%04X'%ord(other.char),*box])
 assert len(rows)==n and h==sha(f)
 folder=out/name/t
 dump(folder/'PAGES.tsv','page native_link_count glyphs proposed_pieces unresolved',rows)
 dump(folder/'HITS.tsv','page action_xref owned_index owned_kind owned_char adjacent_index adjacent_kind adjacent_char x0_pt y0_pt x1_pt y1_pt',hits)
 save(folder/'RESULT.json',dict(pdf=str(f.relative_to('run')),sha256=h,summary=dict(totals),inspected=len(rows),contacts=len(hits),pages_sha256=sha(folder/'PAGES.tsv'),hits_sha256=sha(folder/'HITS.tsv')))
 print(name,t,n,'pages',collections.Counter(v[0]for v in hits),flush=True)
def register():
 import checks
 for name in ('slash','mark'):
  for t in BOOKS:
   base=out/name/t
   g=load(base/'RESULT.json')
   assert g['sha256']==sha(Path('run')/g['pdf']) and sha(base/'HITS.tsv')==g['hits_sha256'] and sha(base/'PAGES.tsv')==g['pages_sha256']
   rows=read(base/'PAGES.tsv');counts=collections.Counter(int(x['page'])for x in read(base/'HITS.tsv'))
   assert [int(r['page'])for r in rows]==list(range(1,g['inspected']+1))
   assert counts=={int(r['page']):int(r['unresolved'])for r in rows if int(r['unresolved'])>0}
   assert sum(counts.values())==g['contacts']
   before=name=='slash'and t=='debug'
   assert counts==({148:2,348:6,365:10} if before else {})
   n=g['summary']['native'];z=g['summary']['pieces']
   reason=f"Planned {n} native annotations across {len(rows)} physical pages. "
   if before:reason+="The provisional right-margin anchors create two red and blue glyph contacts on page 148, six on 348 and ten on 365. Projection was withheld."
   elif t=='debug':reason+=f"With calibrated note placements the {z} proposed pieces do not touch adjacent ink. None of the earlier eighteen conflicts recur."
   elif name=='slash':reason+=f"The earlier complete geometry has {z} proposed pieces with no contact at the transverse-stroke trial stage."
   else:reason+=f"The complete reader after the first stroke repair supports {z} pieces with no unresolved tile. This is a preliminary projection test only."
   checks.log('plan-'+name+'-'+t,'preliminary link coverage and contacts',g['pdf'],str(base.relative_to('run'))+'/PAGES.tsv and HITS.tsv, PDF '+g['sha256'],reason,'finding'if before else'pass',checks.auto)
if __name__=='__main__':
 for key in sys.argv[1:]:
  if key=='register':register()
  else:audit(*key.split('-'))
