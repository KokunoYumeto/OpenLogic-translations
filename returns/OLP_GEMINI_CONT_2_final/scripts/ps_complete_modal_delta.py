# SPDX-License-Identifier: MIT
"""Check exactly what moved in each modal table. Compare full-page image
identities separately so every original page is accounted for."""
from ps_complete_modal import M,D,S,P,fitz,read,write,pages,sys,json,sha,digest
from PIL import Image,ImageChops
def glyphs(page):
 return [(s['font'],s['size'],s['color'],u,g,o[0],o[1]) for s in page.get_texttrace() for u,g,o,r in s['chars']]
def im(p):
 t=p.get_pixmap(dpi=144,alpha=False)
 return Image.frombytes("RGB",(t.width,t.height),t.samples)
def font_sha(d,p):
 result={}
 for f in p.get_fonts():
  data=d.extract_font(f[0])[-1]
  name=f[3]
  short=name.split('+')[-1]
  if f[1]=='cff' and '+' in name and data[9:9+len(name)]==name.encode():
   assert name[6]=='+' and name[:6].isupper()
   data=data[:9]+b'XXXXXX'+data[15:]
  result[short]=sha(data)
 return result
def compare(job,stage):
 ids=pages[job]
 before=S/f'unlinked-{job}.pdf'
 if stage=='after':after=M/f'{job}-after.pdf'
 elif stage=='final':
  z=P('run/releases/ps/builds')/job
  g=json.loads((z/'GATES.json').read_text())
  after=z/g['pdf']
  assert digest(after)==g['pdf_sha256']and g['olp_links']and g['automatic_gate']
  for early,late in zip(read(M/f'{job}-preview.tsv'),read(z/'PAGE_HEALTH.tsv'),strict=True):
   assert early['page']==late['page'] and early['image_sha256']==late['image_sha256'] and early['xdv_sha256']==g['xdv_sha256']
 else:raise ValueError(stage)
 rows=[]
 beforehash=digest(before)
 afterhash=digest(after)
 with fitz.open(before)as a,fitz.open(after) as b:
  for n,expected in zip(ids,[36,88,28],strict=True):
   f=read(D/f'{job}-{stage}-bars.tsv')
   bars=[q for q in f if int(q['page'])==n]
   x0,x1,y0,y1=float(bars[0]['x0_pt']),float(bars[0]['x1_pt']),float(bars[0]['y_pt']),float(bars[-1]['y_pt'])
   p=a[n-1];q=b[n-1]
   assert font_sha(a,p)==font_sha(b,q)
   aa,bb=glyphs(p),glyphs(q)
   moved=[]
   for x,y in zip(aa,bb,strict=True):
    assert x[:-1]==y[:-1]
    if x[-1]==y[-1]:continue
    assert x0<x[-2]<x1 and y0<x[-1]<y1
    delta=y[-1]-x[-1]
    assert .994<abs(delta)<.999
    moved.append(delta)
   assert len(moved)==expected
   rect=ImageChops.difference(im(p),im(q)).getbbox()
   assert rect[0]/2>x0 and rect[1]/2>=y0-.5 and rect[2]/2<x1 and rect[3]/2<=y1+.5
   rows.append([job,n,beforehash,afterhash,len(aa),len(moved),sum(v<0 for v in moved),sum(v>0 for v in moved),round(max(map(abs,moved)),6),','.join(map(str,rect)),'pass'])
 write(D/f'{job}-{stage}-delta.tsv','target page before_pdf_sha256 pdf_sha256 glyphs_in_original_order vertical_changes upward downward largest_shift_pt rgb144_changed_pixels_bbox check',rows)
 print(job,stage,len(rows),'pages. Identical fonts after CFF subset tag normalization, characters, glyph order and horizontal coordinates. Raster changes contained in table.')
if __name__=='__main__':compare(sys.argv[2],sys.argv[1])
