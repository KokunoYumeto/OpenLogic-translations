# SPDX-License-Identifier: MIT
"""Record isolated ruled-table and tape-label clearances, activate only the verified layout."""
from build_rim import *
from reader_common import dump,read,R,sha
import fitz
TRIAL=R/'toolchain/rims'
def record():
 TRIAL.mkdir(parents=True,exist_ok=True)
 prior=Path('acfinal/complete/locale/ar-classical')/RIM
 target=LOCALE/RIM
 after=prior.read_text()+TEST
 assert target.read_text()in(prior.read_text(),after)
 rows=[]
 for name in ('ctrl','fixed'):
  src=Path('ac_temp/reader')/('rim1' if name=='ctrl' else 'rim4')/name/'locale/ar-classical'
  assert (src/RIM).read_text()==(prior.read_text()if name=='ctrl'else after)
  proof=src/'proofs.pdf'
  d=fitz.open(proof)
  assert len(d)==4
  assert 'OL-LAYOUT-RUNTIME-GUARDS=PASS;count=35' in proof.with_suffix('.log').read_text()
  shutil.copy2(proof,TRIAL/(name+'.pdf'))
  for i,view in enumerate(('Operator table','Tape state labels','Program table')):
   pg=d[[0,1,3][i]]
   if i==1:box=fitz.Rect(241,66,325,185)
   else:
    r=next(v['rect']for v in pg.get_drawings()if v['rect'].width>95)
    box=fitz.Rect(r.x0,r.y0-20,r.x1,r.y0+7)
   dest=TRIAL/(name+str(i+1)+'.png')
   pg.get_pixmap(matrix=fitz.Matrix(5,5),clip=box).save(dest)
   desc=('The terminal curve in the middle heading comes almost down to the rule.','The dots on all three gray state names meet the blue ring above.','The descender in the left heading touches the horizontal line.')if name=='ctrl'else('White space separates the middle heading from the rule and the parenthesis below it remains clear.','All three dotted marks are below the blue rings and even the first subscript now clears the next ring.','A strip of white remains under the final letter and above the first body row.')
   rows.append([name,view,pg.number+1,sha(src/RIM),sha(proof),dest.name,sha(dest),desc[i]])
 dump(TRIAL/'VIEWS.tsv','variant subject physical style_sha256 pdf_sha256 image sha256 observation',rows)
 target.write_text(after)
 path=R/'toolchain/TYPESETTING.tsv'
 data=read(path)
 vals=[list(r.values())for r in data if r['file']!=RIM]
 assert prior.read_text()==(Path('trees/ar-classical')/RIM).read_text()
 vals.append([RIM,sha(prior),sha(target),'rims/VIEWS.tsv','Allow one point more depth at the two tables with descenders against the rule. Fit the three state labels between the tape heads without touching either ring.'])
 dump(path,' '.join(data[0]),vals)
if __name__=='__main__':record()
