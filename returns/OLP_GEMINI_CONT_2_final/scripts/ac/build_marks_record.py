# SPDX-License-Identifier: MIT
"""Bind direct checks of the vertical proof endings to reduced, two-pass printings."""
from build_marks import *
import fitz
OUT=R/'toolchain/ending_trials'
def collect():
 rows=[];views=[]
 original=Path('acrepair/complete/locale/ar-classical')/STYLE
 assert (LOCALE/STYLE).read_text()==original.read_text()+TEST
 comments={
 'pl':{
 1:"Single central closed branch above, with the left edge unobstructed.",
 6:"The two terminal crosses remain to the right of and above the square.",
 7:"The final cross stands above the clear left square, the next label lower right.",
 8:"Wide horizontal break after the lone terminal cross with all four corners clear.",
 13:"Second numbered paragraph ends well to the right and above the lower edge of the box.",
 15:"The test-only unresolved reference in the short extract stops before the left rim. The last body line and square are separate.",
 17:"Last right-aligned formula and exercise note leave room across the rest of the line."},
 'fol':{
 1:"The single crossed circle ends above the clear left marker.",
 6:"Forked terminal crosses stop above the marker and the following heading stays below.",
 7:"No adjacent strokes around the left square after the closed branch.",
 8:"Terminal cross near the centre leaves the box clear at the lower left.",
 10:"One closed branch above the marker with the next text just below the crop.",
 15:"Second numbered item and entailment sign stop before the middle. Marker at left isolated.",
 16:"Last numbered exercise ends far right of the marker with a clear strip below."}}
 for label,tag in [('pl','pl2'),('fol','3')]:
  for v in ('ctrl','fixed'):
   t=Path('ac_temp/reader/proofmarks'+tag)/v
   prefix=t/'locale/ar-classical'
   pdf=prefix/'proofs.pdf'
   q=t/'marks';q.mkdir(exist_ok=True)
   st_qed.check(pdf,q)
   try: st_qed_aux.check(pdf,pdf,q)
   except ValueError:
    if v!='ctrl':raise
   m=load(q/'QED.json')
   fixed=v=='fixed'
   assert m['equal_counts']==fixed and m['numbered_proofs']-m['located']==(0 if fixed else 7)
   if fixed:assert not m['proof_page_flags']
   dest=OUT/label/v;dest.mkdir(parents=True,exist_ok=True)
   for item in ('proofs.tex','proofs.aux','proofs.pdf',STYLE):shutil.copyfile(prefix/item,dest/item)
   for f in q.glob('QED*'):shutil.copyfile(f,dest/f.name)
   traces=[s for s in (t/'pass-2.log').read_text().splitlines()if s.startswith(('OLP-END=','OLP-AC-PROOF-END='))]
   (dest/'ENDINGS.txt').write_text('\n'.join(traces)+'\n')
   ends=[int(s.split('=')[1])for s in traces if s.startswith('OLP-AC-PROOF-END=')]
   assert ends==(list(comments[label])if fixed else[])
   rows.append([label,v,sha(pdf),m['pages'],m['numbered_proofs'],m['located'],m['decision_counts']['left-clear'],len(ends),sha(prefix/STYLE),sha(dest/'ENDINGS.txt')])
   z=sorted(read(q/'QED.tsv'),key=lambda r:(int(r['page']),float(r['y0_pt'])))
   with fitz.open(pdf) as d:
    for j in ends:
     r=z[j-1];a,y=int(r['page']),float(r['y0_pt'])
     assert r['decision']=='left-clear'
     f=dest/f'q{j}.png'
     d[a-1].get_pixmap(clip=fitz.Rect(60,y-24,545,y+23),matrix=fitz.Matrix(1.7,1.7)).save(f)
     assert sha(f)==sha(t/f.name)
     views.append([label,j,a,r['x0_pt'],r['y0_pt'],f.relative_to(OUT),sha(f),comments[label][j],'clear'])
 dump(OUT/'TRIALS.tsv','context version pdf_sha256 pages proof_starts squares left_clear vertical_additions test_style_sha256 trace_sha256',rows)
 dump(OUT/'VIEWS.tsv','context proof page x0_pt y0_pt crop crop_sha256 observation verdict',views)
 print('paired views',len(views))
if __name__=='__main__':collect()
