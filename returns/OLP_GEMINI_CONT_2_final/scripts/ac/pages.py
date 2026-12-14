# SPDX-License-Identifier: MIT
"""Classical Arabic page-health and link certificate checks. Bind human observations to exact numbered PNGs."""
from reader_common import *
import gzip,links,shutil
from PIL import Image,ImageDraw,ImageFont
DPI=72
def native(t):
 p,b,d=paths(t)
 a=load(d/'NATIVE.json')
 assert a['target']==t and a['pdf']==p.name and a['sha256']==sha(p)
 assert sha(p.with_suffix('.log'))==a['original_log_sha256']==a['engine_log']
 assert sha(d/p.with_suffix('.log').name)==a['saved_log_sha256']
 assert a['pages']==a['log_pages'] and a['bytes']==p.stat().st_size
 assert not any(a[k] for k in ('tex_errors','missing_character','undefined_ref','undefined_citation','duplicate_label','over_2pt','need_rerun'))
 return p,b,d,a
def project(t):
 p,b,d,a=native(t)
 if (d/p.name).exists():
  assert (d/p.with_suffix('.olp-links.json.gz').name).is_file()
 else:
  if t in BOOKS and b.parent in (Path('acproofs'),Path('acfinal'),Path('acrepair'),Path('acresolved')):
   import parallel_links
   parallel_links.make(p,d/p.name)
  else:links.make(p,d/p.name)
def grid(root,start,end):
 folder=root/'sheets'; folder.mkdir(exist_ok=True)
 # Each cell includes a white gutter and the unambiguous physical page number.
 w,h=369,486
 cols=min(4,end-start+1);rows=(end-start+cols)//cols
 sheet=Image.new('RGB',(w*cols,h*rows),(218,218,218))
 draw=ImageDraw.Draw(sheet);label=ImageFont.load_default(size=13)
 for i in range(start,end+1):
  x,y=((i-start)%cols)*w,((i-start)//cols)*h
  with Image.open(root/'view'/f'{i:04d}.png') as orig:
   q=orig.convert('RGB')
   q.thumbnail((w-5,h-22),Image.Resampling.LANCZOS)
   sheet.paste(q,(x+2,y+19))
  draw.text((x+6,y+2),str(i),font=label,fill=(12,21,50))
 f=folder/f'{start:04d}.png';sheet.save(f,compress_level=4)
 return (start,end,f.name,sha(f))
def share_if_identical(f,prior):
 for parent in prior:
  other=parent/f.parent.name/f.name
  if other.is_file()and not f.samefile(other)and f.stat().st_size==other.stat().st_size and sha(f)==sha(other):
   f.unlink()
   os.link(other,f)
   return
def preview(t,trial=None):
 p,b,d=paths(t)
 if trial:p=Path(trial);b=p.parent
 else:assert (b/'CONVERGED').exists()
 prior=[] if trial else sorted(b.glob('passes/*/review'))
 if not trial and t=='complete' and b.parent==Path('acresolved'):prior.extend(sorted(Path('acrepair/complete').glob('passes/*/review')))
 root=b/'review';root.mkdir(exist_ok=bool(trial))
 (root/'view').mkdir(exist_ok=bool(trial))
 pages=[];mx=[];h=sha(p)
 with fitz.open(p)as doc:
  assert not doc.is_repaired
  for i,pg in enumerate(doc,1):
   f=root/'view'/f'{i:04d}.png'
   if f.exists():assert trial and pg.get_pixmap(dpi=DPI,alpha=False).tobytes("png")==f.read_bytes()
   else:pg.get_pixmap(dpi=DPI,alpha=False).save(f)
   share_if_identical(f,prior)
   pages.append([i,h,DPI,sha(f)])
   if i%12==0 or i==len(doc):
    j=(i-1)//12*12+1
    mx.append(grid(root,j,i))
    share_if_identical(root/'sheets'/mx[-1][2],prior)
    if i%120==0 or i==len(doc):print(t,i,'pages ready',flush=True)
 assert h==sha(p)
 dump(root/'SOURCE.tsv','page native_pdf_sha256 dpi image_sha256',pages)
 dump(root/'SHEETS.tsv','start end file sha256',mx)
 if not trial and t in BOOKS:publish_preview(t)
def publish_preview(t):
 p,b,d=paths(t)
 d.mkdir(parents=True,exist_ok=True)
 root=b/'review'
 assert (b/'CONVERGED').exists()
 h=sha(p)
 for name in ['SOURCE.tsv','SHEETS.tsv']:
  shutil.copyfile(root/name,d/name)
 for sub in ['view','sheets']:
  (d/sub).mkdir(exist_ok=True)
  for z in read(d/('SOURCE.tsv'if sub=='view'else'SHEETS.tsv')):
   if sub=='view':
    assert z['native_pdf_sha256']==h
    name=z['page'].zfill(4)+'.png'
    expected=z['image_sha256']
   else:
    name=z['file'];expected=z['sha256']
   src=root/sub/name
   target=d/sub/name
   assert sha(src)==expected
   if not target.exists():
    try:os.link(src,target)
    except FileExistsError:pass
   assert sha(target)==expected
def health_block(args):
 # Workers own their MuPDF handles. Each receives a disjoint set of physical pages.
 pdf,v,h,start,proofs=args
 a=dict(pdf_sha256=h,ascii_udf=0,words_scanned=0,notdef=0,raw_markers=0,empty_pages=0)
 rows=[];udf=[];flags=[];sources=[]
 with fitz.open(pdf)as doc:
  assert not doc.is_repaired
  for number,proof in enumerate(proofs,start):
   pg=doc[number]
   i=pg.number+1
   assert proof['physical_page']==i
   ll=pg.get_links()
   assert len(ll)==proof['original_links']+proof['added_links']
   bad=[k['xref']for k in ll if k['kind']==fitz.LINK_GOTO and not 0<=k['page']<len(doc)]
   rect=[k['xref']for k in ll if not pg.rect.contains(k['from']) or k['from'].is_empty]
   for k in ll:
    uri=k.get('uri','')
    if 'github.com/OpenLogicProject/OpenLogic/blob/master/' in uri:
     if '/content/' not in uri or '/locale/ar-classical/' in uri:bad.append(k['xref'])
     sources.append([i,k['xref'],hashlib.sha256(uri.encode()).hexdigest(),k['xref']not in bad])
   traces=[c for s in pg.get_texttrace()for c in s['chars']]
   box=pg.rect
   outside=sum(not box.contains(fitz.Point(*c[2]))for c in traces)
   if bad or rect or outside:flags.append([i,outside,','.join(map(str,bad)),','.join(map(str,rect))])
   wc,nd,hits=inspect_page(pg)
   count,m=ascii_udf(pg);assert wc==count
   a['ascii_udf']+=len(m);a['words_scanned']+=wc
   udf.append([a['pdf_sha256'],i,wc,len(m),' '.join(m)])
   a['notdef']+=nd;a['raw_markers']+=len(hits)
   png=v/f'{i:04d}.png'
   im=pg.get_pixmap(dpi=DPI,alpha=False)
   rawpng=im.tobytes('png')
   if png.exists():assert png.read_bytes()==rawpng
   else:
    origin=Path(os.getenv('BUILD_ROOT','acresolved'))/pdf.parent.name/'review'/'view'/png.name
    if origin.is_file() and origin.read_bytes()==rawpng:
     try:os.link(origin,png)
     except FileExistsError:assert png.read_bytes()==rawpng
    else:png.write_bytes(rawpng)
   ink=im.width*im.height-im.samples.count(b'\xff\xff\xff')
   a['empty_pages']+=ink==0 or (not pg.get_text().strip() and not pg.get_images() and not pg.get_drawings())
   rgb=pg.get_pixmap(dpi=108,alpha=False)
   assert hashlib.sha256(rgb.samples_mv).hexdigest()==proof['RGB_sha256']
   assert hashlib.sha256(pg.read_contents()).hexdigest()==proof['stream_sha256']
   rows.append([i,len(traces),nd,len(hits),len(ll),ink,DPI,sha(png),proof['RGB_sha256']])
 assert len(rows)==len(udf)==len(proofs)
 return a,rows,udf,flags,sources
def health_groups(pdf,v,h,proofs):
 jobs=[(pdf,v,h,k,proofs[k:k+32])for k in range(0,len(proofs),32)]
 if len(jobs)<2:
  yield health_block(jobs[0])
  return
 from multiprocessing import get_context
 from concurrent.futures import ProcessPoolExecutor
 with ProcessPoolExecutor(max_workers=3,mp_context=get_context('spawn'))as pool:
  yield from pool.map(health_block,jobs)
def health(t):
 p,b,d,a=native(t)
 pdf=d/p.name
 lk=pdf.with_suffix('.olp-links.json.gz')
 with gzip.open(lk,'rt')as f:j=json.load(f)
 a.update(source_pdf_sha256=a.pop('sha256'),pdf_sha256=sha(pdf),native_bytes=a['bytes'],bytes=pdf.stat().st_size,audit_sha256=sha(lk),native_record_sha256=sha(d/'NATIVE.json'))
 assert j['source_pdf_sha256']==a['source_pdf_sha256'] and j['final_pdf_sha256']==a['pdf_sha256']
 assert j['source_bytes']==a['native_bytes']<j['marked_bytes']<j['final_bytes']==a['bytes']
 with pdf.open('rb')as f:
  raw=f.read(j['source_bytes']);assert raw==p.read_bytes()
  marked=raw+f.read(j['marked_bytes']-len(raw))
  assert hashlib.sha256(marked).hexdigest()==j['marked_pdf_sha256']
 assert j['status']=='pass' and j['all_glyphs_covered_and_foreign_ink_disjoint'] and j['both_complete_byte_inverses_verified'] and not j['unresolved']
 a.update(olp_links=True,rectangles=j['link_count'],olp_links_pass=True,native_rectangles=j['summary']['native'],notdef=0,raw_markers=0,empty_pages=0,ascii_udf=0,words_scanned=0,position_flags=0,outline_flags=0)
 assert a['rectangles']==j['summary']['pieces']
 v=d/'view';v.mkdir(exist_ok=True)
 rows=[];udf=[];flags=[];outlines=[];sources=[]
 with fitz.open(pdf)as doc:
  assert len(j['pages'])==j['page_count']==len(doc)==a['pages'] and not doc.is_repaired
  for i,rec in enumerate(doc.get_toc(),1):
   lvl,name,dst=rec
   if re.search(r'(?a:\budf\b)|-NoValue-|\\(?:olimport|ollabel|olref|printtoken)|\ufffd|!![a-zA-Z]*\{',name,re.I)or not 0<dst<=len(doc):outlines.append([i,lvl,dst])
  assert a['outlines']==i if a['outlines'] else not doc.get_toc()
 for totals,chunk,words,problems,targets in health_groups(pdf,v,a['pdf_sha256'],j['pages']):
  assert totals['pdf_sha256']==a['pdf_sha256']
  for key in ('ascii_udf','words_scanned','notdef','raw_markers','empty_pages'):a[key]+=totals[key]
  rows.extend(chunk);udf.extend(words);flags.extend(problems);sources.extend(targets)
  if len(rows)%128==0 or len(rows)==a['pages']:print(t,'checked',len(rows),flush=True)
 assert sha(pdf)==a['pdf_sha256'] and [r[0] for r in rows]==list(range(1,a['pages']+1))
 assert sum(r[4]for r in rows)==a['rectangles'] and len(rows)==a['pages']
 dump(d/'PAGE_HEALTH.tsv','page glyphs notdef raw_markers links ink_pixels render_dpi image_sha256 plain_rgb108_sha256',rows)
 dump(d/'ASCII_UDF.tsv','pdf_sha256 page words ascii_udf flagged_words',udf)
 dump(d/'POSITION_FLAGS.tsv','page glyph_origins_beyond_page unresolved_target_xrefs nonintersecting_link_xrefs',flags)
 dump(d/'OUTLINE_FLAGS.tsv','ordinal level physical_page',outlines)
 dump(d/'SOURCE_URLS.tsv','page xref uri_sha256 path_ok',sources)
 a.update(position_flags=len(flags),outline_flags=len(outlines),source_rectangles=len(sources),health_sha256=sha(d/'PAGE_HEALTH.tsv'))
 a['automatic_gate']=a['olp_links'] and not any(a[k]for k in ('notdef','raw_markers','empty_pages','ascii_udf','position_flags','outline_flags'))
 save(d/'GATES.json',a)
 print(t,a['pages'],a['rectangles'],'links. Automatic gate',a['automatic_gate'])
 assert a['automatic_gate'],a
def guard(t):
 p,b,d=paths(t)
 a=load(d/'GATES.json')
 assert a['automatic_gate'] and a['pdf_sha256']==sha(d/p.name) and a['health_sha256']==sha(d/'PAGE_HEALTH.tsv')
 tab=R/'toolchain'/f'INPUT_BINDING_{t}.tsv'
 assert sha(tab)==load(d/'RECORDER.json')['input_binding_sha256']
 n=0;issues=[]
 for r in read(tab):
  scope=r['scope']
  if scope not in ('accepted','locale'):continue
  part=r['project_path_or_font']
  q=(b/'locale/ar-classical' if scope=='locale' else Path('trees/en'))/part
  assert sha(q)==r['sha256']
  if q.suffix not in ('.tex','.sty','.def','.cfg','.cls','.clo','.tikz','.lua'):continue
  n+=1
  for i,line in enumerate(q.read_text(errors='replace').splitlines(),1):
   for hit in re.finditer(r'(?:\\|tex\.)(?:[hv]fuzz|[hv]badness|overfullrule)\b',line.split('--' if q.suffix=='.lua'else'%')[0]):
    issues.append([scope,part,i,hit[0]])
 assert n
 dump(d/'OVERFLOW_CONTROLS.tsv','scope path line command',issues)
 report=dict(project_files_inspected=n,overflow_threshold_commands=len(issues),bound_inputs_sha256=sha(tab),pdf_sha256=a['pdf_sha256'],pages_compared_at_108dpi=a['pages'],links=a['rectangles'],flagged_pages=a['position_flags'])
 save(d/'RENDER_GUARD.json',report)
 assert not issues,issues
 print(t,'guard',n,'project sources checked.')
def identity(t):
 p,b,d=paths(t)
 a=load(d/'GATES.json');h=a['pdf_sha256'];root=b/'review'
 assert a['automatic_gate'] and sha(d/p.name)==h and sha(p)==a['source_pdf_sha256']
 rows=[];sheets=read(root/'SHEETS.tsv')
 for row in sheets:
  assert sha(root/'sheets'/row['file'])==row['sha256']
 for i,(v,w) in enumerate(zip(read(root/'SOURCE.tsv'),read(d/'PAGE_HEALTH.tsv'),strict=True),1):
  f=f'{i:04d}.png'
  assert int(v['page'])==int(w['page'])==i and v['native_pdf_sha256']==a['source_pdf_sha256']
  assert v['image_sha256']==w['image_sha256']==sha(root/'view'/f)==sha(d/'view'/f)
  assert v['dpi']==w['render_dpi']==str(DPI)
  sheet=sheets[(i-1)//12];assert int(sheet['start'])<=i<=int(sheet['end'])
  rows.append([i,a['source_pdf_sha256'],h,v['image_sha256'],w['plain_rgb108_sha256'],sheet['sha256']])
 assert len(rows)==a['pages']
 shutil.copyfile(root/'SHEETS.tsv',d/'SHEETS.tsv')
 for i in range(1,len(rows)+1):
  file=f'{i:04d}.png';f=root/'view'/file;g=d/'view'/file
  if not f.samefile(g):
   assert sha(f)==sha(g)
   f.unlink()
   os.link(g,f)
 dump(d/'IDENTITY.tsv','page native_pdf_sha256 pdf_sha256 image_sha256 rgb108_sha256 sheet_sha256',rows)
 print(t,len(rows),'identical review images')
def bind(t,expected_findings=()):
 p,b,d=paths(t)
 identity(t)
 im=read(d/'IDENTITY.tsv')
 notes={}
 for f in sorted((b/'review').glob('notes*.txt')):
  for line in f.read_text().splitlines():
   if not line.strip():continue
   fields=line.split(None,1)
   i=int(fields[0]);assert 1<=i<=len(im) and i not in notes,(f,i)
   text=fields[1].strip()
   outcome='pass'
   found=re.match(r'(?i)^(pass|fail|finding)\b[. ]*',text)
   if found:outcome,text=found[1].lower(),text[found.end():]
   assert len(text)>12 and '\t' not in text,(i,text)
   notes[i]=(text,outcome)
 assert notes
 assert sorted(notes)==list(range(1,len(im)+1)),(t,len(notes),len(im))
 assert len(set(z[0]for z in notes.values()))==len(notes),'Check for repeated observations.'
 rows=[['ar-classical',p.name,im[i-1]['pdf_sha256'],i,im[i-1]['image_sha256'],*notes[i]]for i in sorted(notes)]
 file=L/f'PAGE_RECORDS_{t}.tsv'
 dump(file,'edition pdf pdf_sha256 page image_sha256 observations verdict',rows)
 print(t,len(rows),'page records',file)
 assert [x[3] for x in rows if x[-1]=='finding']==list(expected_findings) and all(x[-1]in('pass','finding')for x in rows)
if __name__=='__main__':
 fn=globals()[sys.argv[1]]
 assert __debug__ and fn in (project,preview,health,guard,identity,bind)
 for t in sys.argv[2:]:fn(t)
