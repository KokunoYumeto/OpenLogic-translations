# SPDX-License-Identifier: MIT
"""Second navigation audit on the bound, annotated readers. No network dependency."""
from pathlib import Path
import csv,fitz,json,re,hashlib,collections,sys,urllib.parse
L=Path('run/releases/ar')
out=Path('run/records/ar/navigation')
out.mkdir(exist_ok=True)
def sha(p):
 with p.open('rb')as f:return hashlib.file_digest(f,'sha256').hexdigest()
def audit(t):
 d=L/'builds'/t
 g=json.loads((d/'GATES.json').read_text())
 pdf=d/g['pdf']; ident=sha(pdf)
 assert g['pdf_sha256']==ident and g['automatic_gate']
 with fitz.open(pdf) as doc,(out/(t+'.tsv')).open('w',newline='')as f:
  names=doc.resolve_names()
  for name,ref in names.items():assert name and 0<=ref['page']<len(doc)
  w=csv.writer(f,delimiter='\t');w.writerow('source physical_page_or_index xref kind target_identifier_sha256 target_page result'.split())
  sizes=collections.Counter()
  def verify(act,source,index):
   kind=act['kind']; pg=act.get('page',-1)
   if kind==fitz.LINK_NAMED:
    name=act['nameddest']
    assert names[name]['page']==pg and 0<=pg<len(doc)
    typ='named'
   elif kind==fitz.LINK_GOTO:
    assert 0<=pg<len(doc);name=str(pg+1);typ='page'
   else:
    assert kind==fitz.LINK_URI and source=='link'
    name=act['uri'];u=urllib.parse.urlsplit(name)
    assert u.scheme in ('http','https') and u.netloc and not u.username and not u.password
    typ='uri'
   sizes[source+'_'+typ]+=1
   w.writerow([source,index,act['xref'],typ,hashlib.sha256(name.encode()).hexdigest(),pg+1 if pg!=-1 else '','pass'])
  for i,page in enumerate(doc,1):
   for a in page.get_links():
    rect=a['from']
    assert not rect.is_empty and rect.intersects(page.rect),(i,rect)
    verify(a,'link',i)
  bookmarks=doc.get_toc(simple=False)
  for i,(level,title,pg,a) in enumerate(bookmarks,1):
   assert title.strip() and pg==a['page']+1
   verify(a,'bookmark',i)
  assert sizes.total()-len(bookmarks)==g['rectangles']
  result=dict(target=t,pdf_sha256=ident,pages=len(doc),destinations=len(names),bookmarks=len(bookmarks),links=g['rectangles'],categories=dict(sizes),external_scope='URI syntax only. Remote retrieval is outside this local stage.',result='pass')
 result['table_sha256']=sha(out/(t+'.tsv'))
 (out/(t+'.json')).write_text(json.dumps(result,indent=2)+'\n')
 print(t,result['destinations'],result['bookmarks'],dict(sizes),flush=True)
if __name__=='__main__':
 for t in sys.argv[1:]:audit(t)
