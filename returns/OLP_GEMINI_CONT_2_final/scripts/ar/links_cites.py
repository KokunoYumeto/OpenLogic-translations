# SPDX-License-Identifier: MIT
"""Render any documented internal citation separator for separate visual review.
Usage: python -B links_cites.py FINAL.pdf OUTDIR
The original evidence is the PDF and its adjacent olp-links certificate.
"""
import sys, gzip, csv, json
from links_geometry import *
from PIL import Image,ImageDraw
def details(pdf:Path,out:Path):
 out.mkdir(exist_ok=True,parents=True)
 cert=pdf.with_suffix('.olp-links.json.gz')
 loaded=json.loads(gzip.decompress(cert.read_bytes()))
 sha=dig(pdf.read_bytes())
 assert loaded['status']=='pass' and loaded['final_pdf_sha256']==sha
 n=0
 with F.open(pdf) as doc,(out/'CITATION_SEPARATORS.tsv').open('w') as f:
  fields=['pdf_sha256','page','author_xref','year_xref','action','separator_ordinal','separator_box','crop','crop_sha256','check']
  wr=csv.writer(f,delimiter='\t',lineterminator='\n')
  wr.writerow(fields)
  for p,row in zip(doc,loaded['pages'],strict=True):
   assert row['physical_page']==p.number+1
   index={g['xref']:g for g in row['links']}
   for x,g in index.items():
    if not ('citation_separator' in g or 'citation_gap' in g):continue
    joined='citation_separator' in g
    special=g.get('citation_separator') or g['citation_gap'];assert x==special['author_xref']
    assert joined==bool(special['contact_witness'])==(special['ordinal'] in [r[0]for r in g['owned']])
    y=special['year_xref']
    assert doc.xref_get_key(x,'A')==doc.xref_get_key(y,'A')
    assert doc.xref_get_key(x,'A/D')[1]==special['action']=='cite.Hausdorff1914'
    assert doc.xref_get_key(x,'A/S')[1]=='/GoTo'
    scale=16
    pix=p.get_pixmap(matrix=F.Matrix(scale,scale),clip=F.Rect(special['clip']),alpha=False)
    base=Image.frombytes('RGB',(pix.width,pix.height),pix.samples)
    full=Image.new('RGB',(base.width,2*base.height+3),'#c5c5c5')
    full.paste(base,(0,0))
    draw=ImageDraw.Draw(base)
    ids={l['xref']:l for l in p.get_links()}
    for v,col in [(x,'#93429f'),(y,'#1556d8')]:
     for ref in index[v]['projected_xrefs']:
      rect=ids[ref]['from']
      assert doc.xref_get_key(ref,'A')==doc.xref_get_key(x,'A')
      draw.rectangle([round(k*scale)-[pix.x,pix.y][i%2] for i,k in enumerate(rect)],outline=col,width=2)
    full.paste(base,(0,base.height+3))
    file=out/f'citation-{p.number+1:04d}-{x}.png';full.save(file)
    wr.writerow([sha,p.number+1,x,y,special['action'],special['ordinal'],special['box'],file.name,dig(file.read_bytes()),
      ('The final letter and separator have a common interior ink witness. The violet author region includes the joined separator.' if joined else
       'The letter and low comma have overlapping bounds but their ink is separate. The violet author rectangles exclude the comma.')+' The blue year action is identical. Upper image unmarked.'])
    n+=1
 assert n==sum(loaded['summary'].get(k,0)for k in ['citation_separators','citation_gaps'])
 print(n,'citation separator reviews')
if __name__=='__main__':
 if len(sys.argv)!=3:raise SystemExit(__doc__)
 details(*(Path(s) for s in sys.argv[1:]))
