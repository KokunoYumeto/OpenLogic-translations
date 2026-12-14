# SPDX-License-Identifier: MIT
from events import *
import fitz,subprocess
observations={
599:'The four inferences at the top of table 54.2 clear the rules. Two four-line tableaux follow. The eight-line example under 54.3 has two branches with distinct closure marks and intact combined reasons.',
602:'The five rows in table 54.3 now separate the upper diamond tips and lower strokes from the horizontal rules. Both left proof squares remain clear and the lower six-line tableau still ends in a single closure mark.',
604:'The right and left pairs of modal rules in table 54.5 have room above the signs and below the fractions. The two numbered arguments and two proof endings beneath the caption remain separate.'}
d=D/'ps/modal'
b=R/'releases/ps/builds/complete'
def activate():
 data=[]
 g=obj(b/'GATES.json')
 with fitz.open(b/g['pdf']) as doc:
  for n,txt in observations.items():
   h=hashlib.sha256(doc[n-1].get_pixmap(dpi=110).tobytes('png')).hexdigest()
   assert sha(d/f'review-{n:04d}.png')==h
   data.append([n,g['pdf_sha256'],h,sha(b/f'view/{n:04d}.png'),txt,'pass'])
 write(d/'COMPLETE_VISUAL.tsv','page pdf_sha256 png110_sha256 png72_sha256 observations verdict',data)
 def action(name,verb,txt=None):
  subprocess.run([sys.executable,'-B',f'run/scripts/ps_debug_{name}.py',verb,'complete'],text=True,input=txt,check=True)
 action('delta','carry')
 action('review','record',''.join(str(k)+' '+v+'\n' for k,v in observations.items()))
 action('delta','verify')
if __name__=='__main__':activate()
