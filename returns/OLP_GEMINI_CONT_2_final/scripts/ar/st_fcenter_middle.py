# SPDX-License-Identifier: MIT
"""Audit the archived intermediate native output before the list and permutation repairs."""
from st_fcenter import TARGETS,PREVIOUS,getpdf,trace,scan,stats,analyze,compare,sha,table
from pathlib import Path
import collections,csv,fitz,json
SRC=Path('run/records/superseded/ar-before-item1')
OUT=Path('run/records/superseded/ar-fcenter/impact')
NOTES={
112:'The two lower negation rules switch truth labels across the bars. Their side labels are clear.',
113:r'The true implication branches read \(F\phi\) then \(T\psi\). The cut label stays to the right.',
208:'The equality elimination diagrams put the equality before the formula and keep both rule names on the right.',
211:'The paired negation bars in the lower box have separate right labels and ample inner spacing.',
212:'Both quantifier panels fit below the connective table. Labels remain clear of the caption and footnote.',
227:'The two signed equality eliminations remain distinct above the worked branching diagrams.',
455:'All three structural rules and the separate cut panel keep their indices and labels on the right.',
456:'The negation, conjunction and disjunction panels have distinct side labels, including the three-premise bars.',
457:'The three implication systems have aligned rows and distinct right-hand annotations.',
506:'The second table preserves both modal prefixes and the new versus used Arabic annotations in the four cells.',
509:'The paired modal columns leave the fourth-row usage conditions clear of the lower rule bars.',
512:'The square and diamond rows have separate world conditions and a clear space before the caption.',
672:'All three long conversion arrows are to the left of their initial proofs and point back towards them. The conversion results are below.',
747:'The signed rules at the top and the wide derivation at the foot keep premises in mathematical order.'}
def check(t):
 with (SRC/t/'PASS.tsv').open()as f:
  row,=csv.DictReader(f,delimiter='\t')
 pdf=SRC/t/row['pdf']
 assert sha(pdf)==row['sha256']
 old=getpdf(PREVIOUS/t)
 info,b=analyze(pdf,OUT/t)
 with fitz.open(old) as prev,fitz.open(pdf) as mid:
  a=scan(prev)
  compare(a,b,probe=True)
  assert info['flagged_pages']==([603] if t=='debug'else [638])
  impact=[];images=[]
  for j,(p,q) in enumerate(zip(prev,mid,strict=True),1):
   x=trace(p);y=trace(q)
   assert collections.Counter(c[0]for c in y)==collections.Counter(c[0]for c in x),(j,t)
   moved=[d for c,d in zip(x,y,strict=True)if c[0]!=d[0]or max(abs(c[1]-d[1]),abs(c[2]-d[2]))>=0.05]
   if not moved:continue
   ys=[z[2]for z in moved]
   impact.append([j,len(moved),len(x),len(y),'equal',round(min(ys),3),round(max(ys),3)])
   if t=='complete'and j in NOTES:
    img=OUT/f'complete-{j}.png'
    q.get_pixmap().save(img)
    images.append([j,sha(pdf),img.name,sha(img),'finding'if j==672 else 'pass',NOTES[j]])
  if t=='complete':
   assert len(images)==len(NOTES)
   table(OUT/'RASTERS.tsv','page pdf_sha256 image image_sha256 status observation',images)
 table(OUT/f'{t}_IMPACT.tsv','page changed_positions total_old total_new glyph_multiset top_pt bottom_pt',impact)
 result=dict(target=t,prior_sha256=sha(old),prior=stats(a),native=info,changed_pages=[r[0] for r in impact],
    status='superseded',numeral_pages=info['flagged_pages'],conversion_pages=[639,640] if t=='debug'else [672],
    note='Native trial only. The list numerals require a separate fix and the conversion arrows still precede their source diagrams.')
 (OUT/(t+'.json')).write_text(json.dumps(result,indent=2)+'\n')
 print(t,info,flush=True)
if __name__=='__main__':
 OUT.mkdir(exist_ok=True,parents=True)
 for t in TARGETS:check(t)
