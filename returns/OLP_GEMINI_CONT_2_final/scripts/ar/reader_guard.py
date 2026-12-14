# SPDX-License-Identifier: MIT
"""Inspect the actual project inputs for raised overflow thresholds. Cross-check every rendered page of the final PDF."""
from st_binding import RELEASE as L, DATA as TOOL, dump, read, sha as digest
D=TOOL.parent
from pathlib import Path
from pages import pdfpaths
import re,fitz,json,sys,hashlib
def check(t):
 p,base,d=pdfpaths(t)
 g=json.loads((d/'GATES.json').read_text())
 assert g['automatic_gate'] and digest(p)==g['source_pdf_sha256'] and digest(d/g['pdf'])==g['pdf_sha256']
 inputs=D/'toolchain'/('INPUT_BINDING_'+t+'.tsv')
 inspected=0
 for r in read(inputs):
  if r['scope'] not in ('accepted','locale'):continue
  q=Path('work/locale/ar' if r['scope']=='locale' else 'trees/en')/r['project_path_or_font']
  assert digest(q)==r['sha256'],q
  if q.suffix not in ('.tex','.sty','.def','.cfg','.cls','.clo','.tikz'):continue
  inspected+=1
  for i,line in enumerate(q.read_text(errors='replace').splitlines(),1):
   assert not re.search(r'\\(?:[hv]fuzz|[hv]badness|overfullrule)\b',line.split('%')[0]),(q,i)
 assert inspected
 a=[];links=0
 with fitz.open(d/g['pdf']) as doc:
  assert len(doc)==g['pages']
  for i,(pg,row) in enumerate(zip(doc,read(d/'PAGE_HEALTH.tsv'),strict=True),1):
   assert i==int(row['page']) and pg.number+1==i and int(row['links'])==len(pg.get_links())
   rgb=pg.get_pixmap(dpi=108,alpha=False)
   assert hashlib.sha256(rgb.samples).hexdigest()==row['plain_rgb108_sha256']
   whole=pg.rect
   chars=[c for s in pg.get_texttrace() for c in s['chars']]
   outside=[c for c in chars if not whole.contains(fitz.Point(*c[2]))]
   unresolved=[];geo=[]
   for k in pg.get_links():
    links+=1
    if k['kind']==fitz.LINK_GOTO and not 0<=k['page']<len(doc):unresolved.append(k['xref'])
    if not whole.intersects(k['from']):geo.append(k['xref'])
   if outside or unresolved or geo:a.append([i,len(outside),','.join(map(str,unresolved)),','.join(map(str,geo))])
 dump(d/'POSITION_FLAGS.tsv','page glyph_origins_beyond_page unresolved_target_xrefs nonintersecting_link_xrefs',a)
 report={'project_files_inspected':inspected,'overflow_threshold_commands':0,'bound_inputs_sha256':digest(inputs),'pdf_sha256':g['pdf_sha256'],'pages_compared_at_108dpi':g['pages'],'links':links,'flagged_pages':len(a)}
 (d/'RENDER_GUARD.json').write_text(json.dumps(report,indent=2)+'\n')
 print(t,inspected,len(a),links,a[:5],flush=True)
 assert not a,(t,'See POSITION_FLAGS.tsv') 
if __name__=='__main__':
 for t in sys.argv[1:]:check(t)
