# SPDX-License-Identifier: MIT
"""Follow the source bibliography line, not just any matching link elsewhere on the page."""
from final_crosswalk import *
def inspect(final,record):
 t='debug' if 'debug'in sys.argv else 'complete'
 dest=(out/t if final else D/'superseded/ar-classical-terminal'/t)/'references'
 dest.mkdir(exist_ok=True,parents=True)
 f=(l/'builds'/t if final else dest.parent)/('open-logic-'+t+'-ar-classical.pdf')
 rows=[]
 with fitz.open(f)as pdf:
  names=pdf.resolve_names()
  for key,ref in [('Frege1884','Frege1953'),('Peter1951','Peter1967')]:
   a=names['cite.'+key];b=names['cite.'+ref]
   p=pdf[a['page']];y=p.rect.height-a['to'][1]
   blocks=[r for r in p.get_text('blocks') if 0<=r[1]-y<=9 and 'translation in ' in r[4].lower()]
   if len(blocks)!=1:
    print(key,y,[(r[1],r[3])for r in p.get_text('blocks')if 'translation in ' in r[4].lower()])
   x,=blocks
   line=' '.join(x[4].split())
   assert key[-4:] in line
   tail=re.search('(?i)translation in .{0,35}',line)[0]
   zone=fitz.Rect(*x[:4])+(-2,-2,2,2)
   refs=[r for r in p.get_links() if r['from'].intersects(zone) and 'cite.'+ref in pdf.xref_object(r['xref'])]
   if final:
    assert '?' not in tail and ref[-4:] in tail and refs
    assert all(int(r.get('page',b['page']))==b['page'] for r in refs)
   else:assert '?'in tail and not refs
   pic=dest/(key+'.png')
   if not record:p.get_pixmap(dpi=144,clip=zone,alpha=False).save(pic)
   links=','.join(str(r['xref']) for r in refs)
   rows.append([key,a['page']+1,ref,b['page']+1,tail,links,sha(f),sha(pic)])
   print(rows[-1][:6])
   if record:
    note=f'The addition of the bibliography record on page {b["page"]+1} leaves a question mark at the source reference on page {a["page"]+1}. The mark has no link to {ref}.'
    if final:note=f'The source line on page {a["page"]+1} reads “{tail}”. Its link objects {links} lead to {ref} on page {b["page"]+1}.'
    log(('linked-' if final else 'first-')+('translation-' if t=='complete' else 'debugreference-')+key,'printed translation reference and link geometry',key,str(pic.relative_to(R))+' '+sha(pic),note,'pass'if final else'finding',kind=review)
 write(dest/'REFERENCES.tsv','entry page translation destination printed_text links pdf_sha256 image_sha256',rows)
if __name__=='__main__':inspect('linked'in sys.argv,'record'in sys.argv)
