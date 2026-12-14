# SPDX-License-Identifier: MIT
"""Render the stable XeLaTeX output while link rectangles are audited.
No review transfers unless the final linked PDF reproduces those exact PNG bytes.
"""
from pathlib import Path
import csv,sys,fitz,json
from pages import pdfpaths
from inputs import digest
from edits import dump,read,D
from contact import sheets
def make(t):
 pdf,base,d=pdfpaths(t)
 xdv=pdf.with_suffix('.xdv')
 log=pdf.with_suffix('.log').read_text()
 console=(base/'console').read_text()
 assert "Run number 1 of rule 'xdvipdfmx'" in console
 assert 'Missing character:' not in log and 'There were undefined' not in log and 'multiply defined' not in log
 assert 'OLP negation frame on folio' in log if t=='debug' else ('OLP conjunction frame on folio' in log and 'OLP next conditional frame after folio' in log)
 import subprocess,os
 prior=digest(xdv)
 plain=base/'review-copy.pdf'
 subprocess.run(['xdvipdfmx','-q','-E','-o',str(plain.resolve()),xdv.name],cwd=pdf.parent,check=True)
 assert prior==digest(xdv)
 pdf=plain
 dest=d/'view';dest.mkdir(parents=True,exist_ok=True)
 before=digest(pdf)
 a=[]
 with fitz.open(pdf) as doc:
  for i,pg in enumerate(doc,1):
   target=dest/f'{i:04d}.png'
   pg.get_pixmap(dpi=72,alpha=False).save(target)
   a.append([i,before,digest(target)])
 assert before==digest(pdf)
 (d/'RENDER_INPUT.json').write_text(json.dumps({'plain_pdf_sha256':before,'xdv_sha256':prior,'pages':len(a)},indent=2)+'\n')
 dump(d/'PLAIN_RENDER.tsv','page plain_pdf_sha256 image_sha256'.split(),a)
 sheets(t,1,len(a))
def verify(t):
 p,base,d=pdfpaths(t)
 render=read(d/'PLAIN_RENDER.tsv')
 health=read(d/'PAGE_HEALTH.tsv')
 g=json.loads((d/'GATES.json').read_text())
 assert g['pdf_sha256']==digest(d/p.name) and g['olp_links'] and g['pages']==len(health)
 mismatches=[]
 for r,v in zip(render,health,strict=True):
  assert r['page']==v['page']
  if r['image_sha256']!=v['image_sha256'] or v['image_sha256']!=digest(d/'view'/('%04d.png'%int(r['page']))):mismatches.append(v['page'])
 assert not mismatches,mismatches
 assert json.loads((d/'RENDER_INPUT.json').read_text())['xdv_sha256']==g['xdv_sha256']
 print(t,len(render),'render pairs matched byte for byte')
 out=D/'views'/t
 out.mkdir(exist_ok=True,parents=True)
 for src in sorted((D/'observations'/t).glob('*.tsv')):
  rows=[]
  for r in read(src):
   i=int(r['page'])
   assert r['image_sha256']==health[i-1]['image_sha256'] and render[i-1]['page']==str(i)
   rows.append(['ps',p.name,g['pdf_sha256'],i,r['image_sha256'],r['observations'],r['verdict']])
  dump(out/src.name,'edition pdf pdf_sha256 page image_sha256 observations verdict'.split(),rows)
if __name__=='__main__':
 if sys.argv[1]=='verify':verify(sys.argv[2])
 else:make(sys.argv[1])
