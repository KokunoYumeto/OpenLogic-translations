# SPDX-License-Identifier: MIT
"""Preserve the superseded tests against the exact reader impressions supplied to the review."""
from reader_common import *
import shutil,figures,relations
M=Path('run/records/superseded/ar-classical-mark')
def retain(t):
 h=paths(t,'acrepair')[0].name
 src=Path('acrepair',t,'passes/1',h)
 out=M/t/'reader'
 out.mkdir(exist_ok=True,parents=True)
 assert sha(src)==sha(M/t/h)
 tmp=Path('ac_temp/reader')/f'repair-{t}-1'
 save_out=Path('ac_temp/reader/initial/acrepair')/t/'1'
 if not (tmp/'rel/SUMMARY.json').is_file():
  relations.inspect(t,src,tmp/'rel','initial')
 if not (tmp/'fig/EDGES.json').is_file():
  figures.audit(t,src,tmp/'fig')
 for sub in ('rel','fig'):
  shutil.copytree(tmp/sub,out/sub,dirs_exist_ok=True)
 for name in ['SUMMARY.json','MAPPING.tsv','TAG.tsv','HEALTH.tsv','OTHER.tsv','CONVERSIONS.tsv',*[t+'_'+x+'.tsv' for x in ('ARROWS','PAGES','LINKED','ITEMS','PREMISES')]]:
  shutil.copyfile(save_out/name,out/name)
 (out/'marks').mkdir(exist_ok=True)
 for fn in ['QED.json','QED.tsv','QED_BINDINGS.tsv','CLEARANCE.tsv','CLEARANCE.json','OTHER_PAIRS.tsv']:
  shutil.copyfile(save_out/'marks'/fn,out/'marks'/fn)
 m=load(out/'marks/QED.json')
 assert sha(src)==m['pdf_sha256']==load(out/'rel/SUMMARY.json')['pdf_sha256']==load(out/'fig/EDGES.json')['pdf_sha256']==load(out/'SUMMARY.json')['sha256']
 # The interim aux already has the current proof anchors. All mismatches are retained.
 assert sha(src.with_suffix('.aux'))==m['aux_sha256']
 # Capture each shifted overlay at exactly the indicated height.
 bad=[r for r in read(out/'rel/PAIRS.tsv')if r['verdict']=='finding']
 assert len(bad)==1
 r=bad[0]
 with fitz.open(src)as doc:
  x,y=float(r['mark_x_pt']),float(r['baseline_pt'])
  clip=fitz.Rect(x-50,y-16,x+52,y+13)
  pic=out/'rel'/'MISS.png'
  doc[int(r['page'])-1].get_pixmap(dpi=360,clip=clip).save(pic)
  save(out/'rel'/'MISS.json',dict(pdf_sha256=m['pdf_sha256'],screen_index=r['index'],page=r['page'],clip=list(clip),dpi=360,crop_sha256=sha(pic)))
 if t=='complete':
  w=Path('run/records/superseded/ar-classical-warm/complete/1')/h
  assert sha(src)==sha(w)
  if not w.samefile(M/t/h):
   w.unlink()
   os.link(M/t/h,w)
if __name__=='__main__':
 if sys.argv[1]=='record':
  figures.R=M/sys.argv[2]/'reader'
  figures.review(sys.argv[2],figures.R/'fig')
 else:retain(sys.argv[1])
