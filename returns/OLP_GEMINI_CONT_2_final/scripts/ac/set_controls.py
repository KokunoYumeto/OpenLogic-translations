# SPDX-License-Identifier: MIT
from checks import *
import fitz
q=d/'proof_trials/sets-control'
q.mkdir(parents=True,exist_ok=True)
b=l/'builds/sets'
if not (b/'sets-ar-classical.pdf').exists() or sha(b/'sets-ar-classical.pdf')!='22f672ad89f8cf6474a45cb48f6c93c2a50b5a8e6ec8dac820edd35745552f6e':
 b=D/'superseded/ar-classical-slash/builds/sets'
p=b/'sets-ar-classical.pdf'
assert sha(p)=='22f672ad89f8cf6474a45cb48f6c93c2a50b5a8e6ec8dac820edd35745552f6e'
with fitz.open(p)as f:
 results=[]
 for i,page in enumerate(f,1):
  for block in page.get_text('rawdict')['blocks']:
   for line in block.get('lines',[]):
    for span in line['spans']:
     for g in span['chars']:
      if g['c']!='\u0338':continue
      x,y,_,z=g['bbox']
      r=fitz.Rect(x-45,y-7,x+45,z+7)
      v=q/f'{len(results)+1}.png'
      page.get_pixmap(matrix=fitz.Matrix(5,5),clip=r,alpha=False).save(v)
      results.append([p.name,sha(p),i,v.name,sha(v),x,y])
 assert len(results)==8
 if 'record' in sys.argv:
  obs=(q/'READINGS.txt').read_text().splitlines()
  assert len(obs)==len(results)
  for j,(r,note)in enumerate(zip(results,obs),1):
   r.extend([note,'fail'])
   log('sets-combining-'+str(j),'standalone enlarged relation',p.name+' p. '+str(r[2]),str((q/r[3]).relative_to(R))+' '+r[4],note,'fail')
  write(q/'READINGS.tsv','pdf pdf_sha256 page crop image_sha256 left top observation verdict',results)
