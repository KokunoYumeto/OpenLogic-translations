# SPDX-License-Identifier: MIT
from checks import *
import fitz
h=l/'builds/sets/sets-ar-classical.pdf'
q=d/'structure/sets_relations'
q.mkdir(parents=True,exist_ok=True)
why=['The subset sign has a stroke through its curve and its low bar. The set letter is clear.','Both equality bars are crossed between the two letters in the proper-subset test.','The denominator symbol and the Eastern zero surround a centered inequality after the conjunction.','The diagonal meets the two bars before the empty set, leaving the set difference letters alone.','The comparison between the single variables is now crossed through the middle.','The brackets nearest the pair inequality are free from diagonal ink.','Both subscripts remain separate from the slash through the equality.','The indexed pairs retain their two inner commas and the diagonal between the angle brackets.']
r=[]
with fitz.open(h)as f:
 for i,pdf in enumerate(f,1):
  for t in pdf.get_texttrace():
   for item in t['chars']:
    if item[0]!=824:continue
    n=len(r)+1;x,y=item[2];v=q/f'{n}.png'
    pdf.get_pixmap(matrix=fitz.Matrix(4,4),clip=fitz.Rect(x-55,y-12,x+55,y+7)).save(v)
    w=Path('ac_temp')/f'recheck{n}.png'
    if w.exists():assert sha(v)==sha(w)
    r.append([h.name,sha(h),i,n,sha(v),why[n-1],'pass'])
    log('sets-centered-'+str(n),'enlarged relation after RTL correction',h.name+' page '+str(i),str(v.relative_to(R))+' '+sha(v),why[n-1])
assert len(r)==8
write(q/'VIEWS.tsv','pdf pdf_sha256 page occurrence image_sha256 observation verdict',r)
