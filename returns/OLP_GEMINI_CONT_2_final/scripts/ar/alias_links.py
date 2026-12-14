# SPDX-License-Identifier: MIT
"""Check both occurrences of each disjunction citation and the semantic facts link in the actual screen readers."""
from alias import names
from edits import *
from pages import pdfpaths
import fitz,gzip
def links(t,p,aux,log,dest,require_cert=False):
 a=aux.read_text();s=log.read_text()
 assert s.count('OLP Arabic reference ')==3 and not re.search(r'^LaTeX Warning: Reference .*? undefined',s,re.M)
 h=digest(p);out=[];proof=None
 if require_cert:
  with gzip.open(p.with_suffix('.olp-links.json.gz'),'rt') as f:proof=json.load(f)
  assert h==proof['final_pdf_sha256']
 for old,correct in names:assert 'OLP Arabic reference '+old+' -> '+correct in s
 with fitz.open(p) as doc:
  named=doc.resolve_names()
  def find(n):
   return re.search(r'\\newlabel\{'+re.escape(n)+r'\}\{\{(.+?)\}\}\{(\d+)\}\{.*?\}\{([^}]+)\}',a)
  def anchor(n):
   return re.search(r'\\newlabel\{'+re.escape(n)+r'\}.*?\{((?:Item|thm)\.\d+)\}',a)[1]
  for i,(orig,n) in enumerate(names):
   src=anchor('pl:prp:snd:thm:soundness' if i==2 else 'fol:com:mcs:prop:mcs-prov-in')
   _,folio,alias=find(n).groups()
   q=named[src]['page'];r=named[alias]['page'];seen=set()
   for k in range(q,min(q+(2 if i==2 else 5),len(doc))):
    for link in doc[k].get_links():
     if link.get('page')!=r:continue
     x=link['xref'];ref=doc.xref_get_key(x,'A/D')
     if link.get('nameddest')!=alias and ref[1]!=alias:continue
     parent=x
     if proof:
      parent,=[z['xref']for z in proof['pages'][k]['links']if x in z['projected_xrefs']]
     rect=','.join(str(round(v,3))for v in link['from'])
     seen.add((k,parent));out.append([t,h,k+1,src,orig,n,folio,alias,r+1,x,parent,rect])
   assert len(seen)>=(1 if i==2 else 2),(t,orig,alias,q+1,r+1,seen)
 print(t,len(out),'link rectangles',sorted({r[2]for r in out}))
 dump(dest,'target pdf_sha256 page section_origin old_key resolved_key target_folio destination target_page annotation native_parent coordinates'.split(),out)
if __name__=='__main__':
 for t in sys.argv[1:] or ['complete','complete_machrek']:
  p,base,d=pdfpaths(t);g=json.loads((d/'GATES.json').read_text())
  assert g['pdf_sha256']==digest(d/p.name)
  links(t,d/p.name,p.with_suffix('.aux'),p.with_suffix('.log'),D/f'ALIAS_LINKS_{t}.tsv',True)
