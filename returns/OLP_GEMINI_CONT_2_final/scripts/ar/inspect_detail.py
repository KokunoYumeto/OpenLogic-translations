# SPDX-License-Identifier: MIT
"""Extra full-size inspection renderings for tableau and width warnings on the accepted PDF."""
from pages import *
from edits import D,dump
def focus(t,idx):
 p,base,d=pdfpaths(t)
 f=d/p.name
 with gzip.open(f.with_suffix('.olp-links.json.gz'),'rt') as stream:j=json.load(stream)
 assert digest(f)==j['final_pdf_sha256'] and j['status']=='pass'
 dest=d/'detail';dest.mkdir(exist_ok=True)
 rows=[]
 with fitz.open(f) as doc:
  for n in idx:
   image=dest/('%04d.png'%n)
   doc[n-1].get_pixmap(dpi=132,alpha=False).save(image)
   rows.append([t,j['final_pdf_sha256'],n,image.name,digest(image),132])
 dump(dest/'DETAILS.tsv','target pdf_sha256 page image image_sha256 dpi'.split(),rows)
if __name__=='__main__':
 for t in sys.argv[1:]:
  focus(t,[208,209,486,487,501,505,506] if t=='debug' else [219,220,507,508,524,528,529])
