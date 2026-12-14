# SPDX-License-Identifier: MIT
"""Reversible link annotations for the native Classical Arabic LuaTeX readers.
Independent pages run in separate processes. The document-wide checks run in one process.
Usage: python -B parallel_links.py INPUT.pdf OUTPUT.pdf
Writes OUTPUT.olp-links.json.gz only after checking coverage, original actions,
unmodified page paint, and both byte inverses. Never rewrites INPUT.
"""
import sys, json, gzip, tempfile, os, shutil
from links_geometry import *
from concurrent.futures import ProcessPoolExecutor
from multiprocessing import get_context
WORKERS=4
def open_worker(paths):
 global DOCS
 DOCS=[F.open(f)for f in paths]
 assert not any(d.needs_pass or d.is_repaired for d in DOCS)
def plan_page(i):
 return i,page_plan(DOCS[0][i-1])
def planning(src,n):
 with ProcessPoolExecutor(max_workers=WORKERS,mp_context=get_context('spawn'),initializer=open_worker,initargs=([src],))as executor:
  for i,(j,data)in enumerate(executor.map(plan_page,range(1,n+1),chunksize=5),1):
   assert i==j
   yield i,data
TAG='OLPLinkScopeID'
def annotate(pdf,by_page):
 with F.open(pdf) as doc:
  assert doc.can_save_incrementally() and not doc.is_repaired
  for groups in by_page:
   for a in groups:
    x=a['xref']
    assert doc.xref_get_key(x,TAG)[0]=='null'
    doc.xref_set_key(x,TAG,str(x))
  doc.saveIncr()
def project(pdf,by_page):
 with F.open(pdf) as doc:
  assert doc.can_save_incrementally()
  for p,groups in zip(doc,by_page,strict=True):
   extras=[];h=p.rect.height
   for a in groups:
    x=a['xref']; assert doc.xref_get_key(x,TAG)==('int',str(x))
    a['projected_xrefs']=[]
    for j,((l,t,r,b),_) in enumerate(a['pieces']):
     if not j:y=x
     else:
      y=doc.get_new_xref()
      doc.update_object(y,doc.xref_object(x))
      extras.append(y)
     a['projected_xrefs'].append(y)
     doc.xref_set_key(y,'Rect','[%.7f %.7f %.7f %.7f]'%(l,h-b,r,h-t))
   if extras:
    k,s=doc.xref_get_key(p.xref,'Annots')
    if k=='xref':s=doc.xref_object(int(s.split()[0]))
    assert s.startswith('[') and s.endswith(']')
    doc.xref_set_key(p.xref,'Annots',s[:-1]+''.join(f' {x} 0 R'for x in extras)+']')
  doc.saveIncr()
def fields(doc,x,ignore):
 return {k:doc.xref_get_key(x,k) for k in doc.xref_get_keys(x) if k not in ignore}
def raster(p):
 pix=p.get_pixmap(matrix=F.Matrix(1.5,1.5),colorspace=F.csRGB,alpha=False,annots=True)
 return dig(pix.samples_mv)
def sig(link):
 return {k:v for k,v in link.items() if k not in ('xref','from')}
def verify_page(item):
  a,b,c=DOCS
  i,gg=item
  p,q,r=a[i-1],b[i-1],c[i-1]
  xx={};changed_pages=set()
  assert p.xref==q.xref==r.xref
  refs=[x['xref'] for x in gg]
  extra=[x for g in gg for x in g['projected_xrefs'][1:]]
  if extra:changed_pages.add(p.xref)
  assert p.annot_xrefs()==q.annot_xrefs()
  assert r.annot_xrefs()==q.annot_xrefs()+[(x,F.PDF_ANNOT_LINK,'') for x in extra],(i,r.annot_xrefs())
  native=p.get_links()
  assert native==q.get_links()
  final=r.get_links()
  assert refs==[x['xref'] for x in native]
  assert refs+extra==[x['xref'] for x in final]
  yy={x['xref']:x for x in final}
  for item,g in zip(native,gg,strict=True):
   x=g['xref']
   assert x==item['xref'] and x==g['projected_xrefs'][0]
   assert dig(a.xref_get_key(x,'A')[1].encode())==g['action_sha256']
   assert set(j for _,js in g['pieces'] for j in js)==set(j for j,_,_ in g['owned'])
   for y,(box,_) in zip(g['projected_xrefs'],g['pieces'],strict=True):
    assert y not in xx
    xx[y]=x
    assert sig(item)==sig(yy[y]) and inside(tuple(r.rect),tuple(yy[y]['from']))
    assert max(abs(l-m) for l,m in zip(box,yy[y]['from']))<.00013,(i,x,y,box,yy[y]['from'])
  # Test the actual reloaded PDF rectangles as well as their ideal geometry.
  # Only tiles created for a single original annotation may share an edge
  # or overlap, since each such tile has the exact same parent action.
  for j,left in enumerate(final):
   for right in final[:j]:
    if xx[left['xref']]!=xx[right['xref']]:
     assert not touch(left['from'],right['from']),(i,left,right)
  # No annotation appearance or text may change between any pair of stages.
  rgb=raster(p)
  assert rgb==raster(q)==raster(r),i
  assert p.read_contents()==q.read_contents()==r.read_contents()
  assert p.get_text()==q.get_text()==r.get_text()
  assert p.get_bboxlog()==q.get_bboxlog()==r.get_bboxlog()
  row=dict(physical_page=i,original_links=len(gg),added_links=len(extra),RGB_sha256=rgb,
   stream_sha256=dig(p.read_contents()),links=gg)
  return row,xx,changed_pages
def verify(a,b,c,groups):
 assert len(a)==len(b)==len(c)==len(groups)
 pages=[];xx={};changed_pages=set()
 with ProcessPoolExecutor(max_workers=WORKERS,mp_context=get_context('spawn'),initializer=open_worker,initargs=([a.name,b.name,c.name],))as executor:
  for i,(row,local,changed)in enumerate(executor.map(verify_page,enumerate(groups,1),chunksize=5),1):
   assert i==row['physical_page'] and xx.keys().isdisjoint(local)
   xx.update(local);changed_pages.update(changed)
   pages.append(row)
   if i%100==0:print('verified',i,flush=True)
 assert len(pages)==len(groups)
 assert a.xref_length()<=b.xref_length()<=c.xref_length()
 for y in range(1,c.xref_length()):
  if y in xx:
   x=xx[y]
   assert b.xref_get_key(x,TAG)==c.xref_get_key(y,TAG)==('int',str(x))
   assert fields(a,x,())==fields(b,x,{TAG})
   assert fields(a,x,{'Rect'})==fields(c,y,{TAG,'Rect'})
  elif y in changed_pages:
   assert a.xref_object(y)==b.xref_object(y)
   assert fields(a,y,{'Annots'})==fields(c,y,{'Annots'})
  elif y<a.xref_length():
   assert a.xref_object(y)==b.xref_object(y)==c.xref_object(y),y
   if a.xref_is_stream(y):assert a.xref_stream_raw(y)==b.xref_stream_raw(y)==c.xref_stream_raw(y)
  else:
   assert c.xref_get_key(y,'Type')[1]=='/XRef',(y,c.xref_object(y))
 return pages
def make(src,out):
 if not __debug__:raise RuntimeError('assertion checks must be enabled')
 cert=out.with_suffix('.olp-links.json.gz')
 assert src.is_file() and src.resolve()!=out.resolve() and not out.exists() and not cert.exists()
 raw=src.read_bytes()
 groups=[];bad=[];counts=collections.Counter()
 with F.open(src) as d:
  assert not d.is_repaired and not d.needs_pass and len(d)
  for i,(plan,problems,stats)in planning(src,len(d)):
   groups.append(plan);bad.extend(problems);counts.update(stats)
   if i%100==0:print('inspected',i,'pending',len(bad),flush=True)
  assert len(groups)==len(d)
 print(dict(counts),flush=True)
 if bad:
  out.with_suffix('.unresolved.json').write_text(json.dumps(bad,ensure_ascii=False,indent=1))
  raise ValueError(f'{len(bad)} unresolved link findings')
 assert counts['native']>0 and counts['pieces']>=counts['native']
 with tempfile.TemporaryDirectory(dir=out.parent) as tmp:
  u=Path(tmp)/'marked.pdf'; v=Path(tmp)/'projected.pdf'
  u.write_bytes(raw);annotate(u,groups)
  marked=u.read_bytes()
  assert len(marked)>len(raw) and marked[:len(raw)]==raw
  shutil.copyfile(u,v);project(v,groups)
  result=v.read_bytes()
  assert len(result)>len(marked) and result[:len(marked)]==marked
  assert result[:len(marked)][:len(raw)]==src.read_bytes()==raw
  with F.open(src) as a,F.open(u) as b,F.open(v) as c:
   assert not b.is_repaired and not c.is_repaired
   pages=verify(a,b,c,groups)
  report=dict(parallel_page_workers=WORKERS,status='pass',all_glyphs_covered_and_foreign_ink_disjoint=True,
    both_complete_byte_inverses_verified=True,link_count=counts['pieces'],page_count=len(pages),
    source_pdf_sha256=dig(raw),marked_pdf_sha256=dig(marked),final_pdf_sha256=dig(result),
    source_bytes=len(raw),marked_bytes=len(marked),final_bytes=len(result),
    inverses='Truncate the final PDF to marked_bytes, then truncate the result to source_bytes. Both prefixes equal their complete original files.',
    summary=dict(counts),unresolved=bad,pages=pages,
    coordinate_system='PDF points, top left, x right and y down. Rendered RGB with annotations at 108 dpi.',
    method='Native hyperref activation order and action continuity, LuaTeX color scope replay including nested glossary terms, MuPDF painted glyph and graphic bounds with recursive Bezier and winding exclusions. Duplicate fragments have identical destinations. Internal author-year punctuation is included only in explicitly enumerated single-citation records.',
    pymupdf=F.VersionBind,script_hashes={p.name:dig(p.read_bytes())for p in [Path(__file__),Path(__file__).with_name('links_geometry.py')]})
  payload=json.dumps(report,ensure_ascii=False,separators=(',',':'),allow_nan=False).encode()
  zipped=gzip.compress(payload,mtime=0)
  assert gzip.decompress(zipped)==payload
  aux=Path(tmp)/'report.gz';aux.write_bytes(zipped)
  assert not out.exists() and not cert.exists()
  os.replace(v,out);os.replace(aux,cert)
 print('pass',report['final_pdf_sha256'],report['link_count'],len(pages),flush=True)
if __name__=='__main__':
 if len(sys.argv)!=3:raise SystemExit(__doc__)
 make(*(Path(p) for p in sys.argv[1:]))
