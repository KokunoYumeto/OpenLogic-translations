# SPDX-License-Identifier: MIT
"""Record the two matched Persian grid probes and the page-worker equivalence check."""
from reader_common import *
import shutil,gzip,subprocess
from table_value import cells
from order_probe import STYLE
BASE=R/'table_trials'/'probe'
TRIAL=Path('fa_temp/reader')
def register(name):
 images=[]
 values=cells()
 for v,hk in [('ctrl','old_sha256'),('fixed','new_sha256')]:
  root=TRIAL/name/v
  src=root/'locale/fa'
  output=BASE/v;output.mkdir(exist_ok=True,parents=True)
  style=sha(src/STYLE)
  assert style==read(BASE.parent/'CHANGES.tsv')[0][hk]
  logs=[]
  for k in (1,2):
   log=root/f'pass-{k}.log'
   data=log.read_text()
   assert 'Output written on proofs.pdf (3 pages,' in data
   assert not re.findall('Missing character:|Overfull |^!',data,re.M)
   matched=data.count('OLP-FA-TRUTH-HEADING=source-order')
   assert matched==(1 if v=='fixed' else 0)
   logs.append([k,sha(log),3,matched,0,0])
  dump(output/'PASSES.tsv','pass log_sha256 pages matched overfull missing_character',logs)
  for f in ('proofs.tex','proofs.pdf','proofs.coverage.csv'):shutil.copyfile(src/f,output/f)
  with fitz.open(output/'proofs.pdf')as doc:
   assert len(doc)==3
   p=doc[1]
   rule,=[z['rect']for z in p.get_drawings()if 90<z['rect'].width<180 and z['rect'].height<.02]
   x,y=rule.x0,rule.y0
   crop=output/'grid.png'
   p.get_pixmap(dpi=200,clip=fitz.Rect(x-20,y-18,x+192,y+120)).save(crop)
   if (root/'grid.png').exists():assert sha(crop)==sha(root/'grid.png')
   tx=[(c[2][1],c[2][0],c[0])for s in p.get_texttrace()for c in s['chars']if x<c[2][0]<rule.x1 and y-12<c[2][1]<y+114]
   header=[c for b,a,c in sorted(tx,key=lambda x:x[1])if b<y]
   wanted=[112,113,172,112,8594,40,112,8594,113,41]
   assert sorted(wanted)==sorted(header) and (wanted==header)==(v=='fixed')
   body=[''.join(chr(c) for s,a,c in sorted(tx)if round(s,1)==b)for b in sorted(set(round(b,1)for b,a,c in tx if b>y))]
   assert body==([s[::-1]for s in values] if v=='ctrl' else values),body
   observation=('The final closing parenthesis appears at the physical left before the two arrows, with the inputs on the right.' if v=='ctrl' else 'The two input columns are leftmost, with one negation, two right-pointing arrows and the inner conditional enclosed in parentheses.')
   images.append([v,style,sha(output/'proofs.tex'),sha(output/'proofs.pdf'),2,sha(crop),' '.join(f'{c:04X}'for c in header),' '.join(f'{z:.3f}'for z in tuple(rule)),observation,'finding'if v=='ctrl'else'pass'])
 assert images[0][2]==images[1][2]and images[0][7]==images[1][7] and images[0][5]!=images[1][5]
 dump(BASE/'DETAILS.tsv','variant layout_sha256 driver_sha256 pdf_sha256 page png_sha256 header_codepoints_hex rule_rectangle_bp observations verdict',images)
def workers():
 source,_,dest=paths('sets','fatables')
 parallel=TRIAL/'check_parallel.pdf'
 if not parallel.exists():
  subprocess.run([sys.executable,'-B','run/scripts/fa/parallel_links.py',source,parallel],check=True)
 serial=dest/source.name
 a,b=[json.load(gzip.open(p.with_suffix('.olp-links.json.gz')))for p in (serial,parallel)]
 assert a['pages']==b['pages'] and a['summary']==b['summary'] and a['source_pdf_sha256']==b['source_pdf_sha256']==sha(source)
 assert a['final_pdf_sha256']==sha(serial)and b['final_pdf_sha256']==sha(parallel)
 assert a['status']==b['status']=='pass'and b['parallel_page_workers']==4
 save(R/'toolchain'/'LINK_DISPATCH.json',dict(target='sets',source_pdf_sha256=sha(source),serial_sha256=sha(serial),parallel_sha256=sha(parallel),serial_scripts=a['script_hashes'],parallel_scripts=b['script_hashes'],identical_page_reports=len(a['pages']),identical_summary=a['summary'],geometry_match=True,parallel_workers=b['parallel_page_workers']))
if __name__=='__main__':
 register(sys.argv[1])
 workers()
