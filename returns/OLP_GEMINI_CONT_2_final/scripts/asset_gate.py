# SPDX-License-Identifier: MIT
"""Scan all files passed as assets and check recursively nested members via disk streams.
Usage: python run/scripts/asset_gate.py FILE_OR_DIR ... --out RESULTS
The output directory must be outside the scanned trees. Temporary members
are stored there one at a time per nesting level. Use --scratch to choose
another disk. Archive names are never used as physical extraction paths. Findings carry the
relative member path, count, category and position only. Sensitive strings
are never written to the records or the console.
"""
import argparse,csv,hashlib,html,io,json,os,re,sys,zipfile,urllib.parse,gzip
import mmap,tempfile
from pathlib import Path
from collections import Counter
import fitz
KINDS=('url','reader_doi','emitter','record_doi')
PRIVATE=('local_path','email')
BLOCK=KINDS[:3]+PRIVATE+('unreadable',)
FIELDS=KINDS+PRIVATE+('noreply_commit','unreadable')
EXT_CODE={'tex','sty','bib','cls','clo','py','ps1','cjs','mjs','js','ts','rb','sh','lua','toml','mk','bat','cmd','yml','yaml','xmpdata','pl','bst','tikz','php','ini','r','rs','go','xsl','cfg','def','jsonnet','ipynb','jinja','j2'}
PUBLIC_NAMES=re.compile(r'^(?:readme|leeme|leia[-_ ]?me|baca[-_ ]?saya|liesmich|lisez[-_ ]?moi|publication|citation|release[-_]?(?:notes|dossier)|changelog|news|license)(?:[._ -]|$)',re.I)
PRIVATE_NAMES=re.compile(r'(?:^|[!/_\-.])(?:evidence|provenance|audit|record[s]?|qa|internal|log[s]?|ledger|history|receipt|receipts|trace|manifests?|report[s]?|check[s]?|review)(?:[!/_\-.]|$)',re.I)
COMMIT=re.compile(r'(?:^|[!/_\-.])(?:commit[s]?|commit[_-]message|commit[_-]record[s]?)(?:[!/_\-.]|$)',re.I)
ZURL=re.compile(r'(?:\b(?:https?|ftp):/{1,2}|(?<![\w.-])//)?(?:[\w-]+\.)*zenodo\.org\b|(?:\bhttps?:/{1,2}|(?<![\w.-])//)?(?:[\w-]+\.)*doi\.org/+10\.5281/+zenodo\b',re.I)
ZDOI=re.compile(r'10\.5281/+zenodo(?:\.[0-9]+)?\b',re.I)
MAIL=re.compile(r'(?<![\w.!#$%&\x27*+/=?^_\x7c~-])[A-Za-z0-9.!#$%&\x27*+/=?^_\x7c~-]{1,128}@(?:[a-zA-Z0-9_-]+\.)+[a-zA-Z]{2,63}\b')
# Common machine locations, drives, network shares and file URIs. Never copy
# a matched location into the scan report.
LOCAL=re.compile(r'''(?ix)
 (?<![a-z0-9_:/.-])(?:
     [a-z]:(?:\\{1,2}|/)(?=[\w.-])
    |file:(?://|\\)
    |~/(?=[\w.-])
    |(?:\\{2}|//)[\w.-]+[/\\](?:users|home|shared|[a-z]\$|documents)(?:[/\\]|\b)
    |/(?:home|users|root|tmp|mnt|media|private|var|opt|volumes|workspace|workspaces|usr|app|data|builds|scratch|srv|storage|etc|run/user|content/drive|interlanguage-task-state|windows|program\ files)(?:[/\\]|(?=["'\x60\s]))
 )''')
TEXT_EXT={'txt','md','json','jsonl','xml','tsv','csv','htm','html','xhtml','svg','css','cff','log','bib','tex','py','ps1','sty','opf','ncx','yaml','yml'}
# Restrict the expensive regexes to lines that could actually match.
CAND=re.compile(rb'zenodo|10\.5281|@|%(?:40|2f|5c|2e|7a|5a)|&(?:#|commat;)|:[\\/]|/(?:home|users|root|tmp|mnt|media|private|var|opt|volumes|workspaces?|usr|app|data|builds|scratch|srv|storage|etc|run/user|content/drive|interlanguage-task-state|windows|program files)[\\/]|~/|\\\\[a-z0-9.-]+\\(?:users|shared|home|documents)|\\u00(?:40|2f|5c|2e|7a|5a)')
PERCENT=re.compile(r'%[a-fA-F0-9]{2}')
UCODE=re.compile(r'\\u00([a-fA-F0-9]{2})')
SEQ=re.compile(r'''(?i)(?:\s|\\(?:allowbreak|[-/]|discretionary\{\}\{\}\{\})|[\u00ad\u200b\u200c\u200d\ufeff\ufffe])+''')
def sha(b):return hashlib.sha256(b).hexdigest()
def ext(name):return name.rsplit('.',1)[-1].lower()
def classify(name):
 base=name.split('!')[-1].split('/')[-1]
 e=ext(base)
 if e in EXT_CODE or base.lower().startswith(('makefile','dockerfile')):return 'emitter'
 if e in ('json','jsonl','tsv','csv','log') and PRIVATE_NAMES.search(name):return 'record_doi'
 if PUBLIC_NAMES.match(base) or e in {'pdf','html','xhtml','htm','epub','opf','ncx','cff'}:return 'reader_doi'
 if PRIVATE_NAMES.search(name):return 'record_doi'
 return 'reader_doi'
def normalize(s):
 if '\\u00' in s:s=UCODE.sub(lambda m:chr(int(m[1],16)),s)
 if '&' in s:s=html.unescape(s)
 if '%' in s and PERCENT.search(s):s=urllib.parse.unquote(s,errors='replace')
 if '\\/' in s:s=s.replace('\\/','/')
 return s
def locate(s):
 for m in LOCAL.finditer(s):
  lead=s[max(0,m.start()-200):m.start()]
  if m[0].startswith(chr(92)*2) and re.match(r'\\\\[a-zA-Z]+\\[nrt]\$\\',m[0]):continue
  if lead=='#!' and s[m.start():].startswith('/'+'usr/bin/env '):continue
  if re.search(r'(?i)\b(?:https?|ftp)://\S*$',lead):continue
  if re.match('(?i)[a-z]:',m.group()):
   tail=s[m.end():]
   if len(m.group())==3 and m.group().endswith(chr(92)) and re.match(r"[nrt](?:\s|\\\\[a-zA-Z])",tail):continue
   if re.match(r'(?i)(?:lfalse|ltrue|phi|varphi|psi|lnot|alpha|beta|gamma|typeof|lambd|mathcal|log|Setabs|lfloor|ldots|mathsf|leq|Nat|ll|DeclareMathOperator|Atom|Var|FV|Forall|Prop|lang|subst|sigma|struct|mSat|operatorname|tuple|text|dom|emptyset|exists|forall|ord|Pi|Delta|mathbb|lambda|Xvec|xi|vec|tau|fn|Obj|epsilon|theta|mid|Val|rel|fcenter|ident|cases|in|mathit|rightarrow|subset|quad|begin|sequent|notin|mathfrak)\b',tail):continue
   if len(m.group())==3 and not re.match(r'[\w.-]{1,}(?:[/\\\s]|$|[\x22\x27,])',tail):continue
  yield m
def scan_text(s,name,force=None):
 c=Counter()
 s=normalize(s)
 if '@' in s:
  for m in MAIL.finditer(s):
   if m[0].lower()=='git'+'@'+'github.com' and s[m.end():].startswith(':'):continue
   if m[0].lower().partition('@')[2]=='users.noreply.github.com' and COMMIT.search(name):c['noreply_commit']+=1
   else:c['email']+=1
 if '/' in s or '\\' in s:c['local_path']+=sum(1 for _ in locate(s))
 if 'zenodo' in s.lower() or '10.5281' in s or force=='reader_doi' and 'zeno' in s.lower():
  t=SEQ.sub('',s) if force=='reader_doi' else re.sub(r"['\x22]\s*\+\s*['\x22]",'',s)
  t=re.sub(r'(?i)(?:https?|ftp):\\/+','https://',t)
  sites=list(ZURL.finditer(t))
  c['url']+=len(sites)
  for m in ZDOI.finditer(t):
   if not any(v.start()<=m.start()<v.end() for v in sites):
    c[force or classify(name)]+=1
 return c
def risky_name(name):
 q=scan_text(name,'name')
 return any(q.get(k) for k in ('local_path','email','url','reader_doi'))
def safe(name):
 return '[redacted-name-'+sha(name.encode('utf8','replace'))[:12]+']' if risky_name(name) else name
CHUNK=1<<20
ZIP_EXT={'zip','epub','jar','docx','xlsx','pptx','odt','ods','odp'}
ZIP_MAGIC=(b'PK\x03\x04',b'PK\x05\x06',b'PK\x07\x08')
def blocks(src):
 while True:
  chunk=src.read(CHUNK)
  if not chunk:break
  yield chunk
def transfer(chunks,out=None):
 """Hash the exact input and, for a member, spool the same bytes to disk."""
 h=hashlib.sha256();size=0
 for piece in chunks:
  h.update(piece);size+=len(piece)
  if out is not None:out.write(piece)
 return size,h.hexdigest()
def encoding(data):
 if data[:2] in (b'\xff\xfe',b'\xfe\xff'):return 'utf-16'
 data=data[:1024]
 if data.count(0)>max(16,len(data)//4):
  return 'utf-16-le' if data[1::2].count(0)>data[::2].count(0) else 'utf-16-be'
 return None
def dotext(data):
 codec=encoding(data)
 return data.decode(codec,errors='replace').encode() if codec else data
def text_lines(src,header):
 codec=encoding(header)
 if codec:
  # Only a line feed advances the original line number, including in UTF-16.
  with io.TextIOWrapper(src,encoding=codec,errors='replace',newline='\n') as stream:
   for line in stream:yield line.removesuffix('\n').encode()
 else:
  for line in src:yield line.removesuffix(b'\n')
def strings(src):
 # This mapping is only used for non-archive binary leaves. Two passes
 # preserve the positions in the original single-byte then UTF-16 search.
 with mmap.mmap(src.fileno(),0,access=mmap.ACCESS_READ) as data:
  for m in re.finditer(rb'[\x20-\x7e]{6,}',data):yield m[0]
  for m in re.finditer(rb'(?:[\x20-\x7e]\x00){6,}|(?:\x00[\x20-\x7e]){6,}',data):
   yield m[0].replace(b'\x00',b'')
def attachment(doc,xref):
 # The high-level accessor returns all attachment bytes in a single call.
 # Stream the decoded PDF object in bounded chunks instead.
 mu=fitz.mupdf
 pdf=mu.pdf_document_from_fz_document(doc.this)
 if not xref:raise ValueError('missing attachment')
 obj=mu.pdf_open_stream_number(pdf,xref)
 buf=bytearray(CHUNK);ptr=mu.python_mutable_buffer_data(buf)
 while True:
  n=mu.fz_read(obj,ptr,len(buf))
  if not n:break
  yield memoryview(buf)[:n]
def gzip_name(src,head):
 if len(head)>10 and head[3]&8:
  off=10
  if head[3]&4:off+=int.from_bytes(head[10:12],'little')+2
  src.seek(off)
  field=bytearray()
  for chunk in blocks(src):
   before,sep,_=chunk.partition(b'\0')
   field.extend(before)
   if sep:return field
  raise ValueError('unterminated gzip name')
 return b''
def tsv(path,fields,rows):
 with path.open('w',encoding='utf8',newline='') as f:
  w=csv.DictWriter(f,fieldnames=fields,delimiter='\t',lineterminator='\n',extrasaction='ignore',restval=0)
  w.writeheader();w.writerows(rows)
class Scanner:
 def __init__(self,scratch=None):
  self.scratch=Path(scratch) if scratch is not None else Path.cwd()
  self.hits=[];self.rows=[];self.assets=[];self.total=Counter()
 def visit(self,name,b,kind='file',depth=0,comment=b''):
  """Accept disk paths and keep compatibility with callers passing bytes."""
  if isinstance(b,(bytes,bytearray,memoryview)):
   return self.spool(name,(b,),kind,depth,comment)
  path=Path(b)
  with path.open('rb') as src:size,digest=transfer(blocks(src))
  return self.inspect(name,path,size,digest,kind,depth,comment)
 def spool(self,name,chunks,kind,depth,comment,expected=None):
  # Private random names also isolate duplicate member names, absolute paths
  # and parent references. Always remove each temporary file on return.
  with tempfile.TemporaryDirectory(dir=self.scratch,prefix='scan-') as folder:
   path=Path(folder)/'member'
   with path.open('xb') as out:size,digest=transfer(chunks,out)
   if expected is not None and size!=expected:raise ValueError('size')
   return self.inspect(name,path,size,digest,kind,depth,comment)
 def inspect(self,name,path,size,digest,kind,depth,comment):
  clean=safe(name)
  ct=Counter();own=Counter();measures=Counter()
  row={'member':clean,'kind':kind,'bytes':size,'sha256':digest,'depth':depth}
  index=len(self.rows);self.rows.append(row)
  def note(c,source,loc=''):
   if not any(c.values()):return
   for k,num in c.items():
    if num:self.hits.append(dict(member=clean,source=source,position=loc,category=k,count=num))
   own.update(c)
  def text(s,source,loc='',force=None):
   note(scan_text(s,name,force),source,loc)
  def lines(items,source):
   for n,line in enumerate(items,1):
    if CAND.search(line.lower()):text(line.decode('utf8','replace'),source,n)
  def content(data,source):
   if data:lines(dotext(data).split(b'\n'),source)
  def child(n,chunks,k='file',c=b'',expected=None):
   summary=self.spool(name+'!'+n,chunks,k,depth+1,c,expected)
   measures['children']+=1
   ct.update(summary)
  text(name.split('!')[-1],'name')
  if comment:content(comment,'archive comment')
  try:
   with path.open('rb') as src:
    head=src.read(8192)
    src.seek(max(0,size-65558))
    zip_end=b'PK\x05\x06' in src.read(65558)
   if head.startswith(ZIP_MAGIC) or ext(name) in ZIP_EXT or (zip_end and zipfile.is_zipfile(path)):
    row['kind']='epub' if ext(name)=='epub' else 'zip'
    with zipfile.ZipFile(path) as z:
     content(z.comment,'zip comment')
     for i,m in enumerate(z.infolist(),1):
      try:
       with z.open(m,'r') as src:
        child(m.filename,blocks(src),'directory' if m.is_dir() else 'file',m.comment,m.file_size)
      except Exception as exc:
       note({'unreadable':1},'archive member '+type(exc).__name__,i)
   elif head.startswith(b'\x1f\x8b') or ext(name) in {'gz','gzip'}:
    row['kind']='gzip'
    with path.open('rb') as src:content(gzip_name(src,head),'gzip name')
    with gzip.open(path,'rb') as src:
     child(name.split('!')[-1].rsplit('/',1)[-1].rsplit('.',1)[0],blocks(src))
   elif b'%PDF-' in head[:1024] or ext(name)=='pdf':
    row['kind']='pdf'
    with fitz.open(filename=str(path),filetype='pdf') as doc:
     if doc.needs_pass:raise ValueError('encrypted')
     text(str(doc.metadata),'metadata',force='reader_doi')
     xml=doc.get_xml_metadata()
     if xml:text(xml,'XMP',force='reader_doi')
     for num,key in enumerate(doc.embfile_names()):
      child(key,attachment(doc,doc._embfile_info(num,{})),'attachment')
     for n,page in enumerate(doc,1):
      measures['pdf_pages']+=1
      plain=page.get_text('text')
      text(plain,'page text',n,'reader_doi')
      links=page.get_links()
      measures['pdf_links']+=len(links)
      for l in links:
       for k in ('uri','file','nameddest'):
        if isinstance(l.get(k),str):
         text(l[k],'link '+k,n,'reader_doi')
      for obj in page.annots() or ():
       text(str(obj.info),'annotation',n,'reader_doi')
       if obj.type[0]==fitz.PDF_ANNOT_FILE_ATTACHMENT:
        ref=doc.xref_get_key(obj.xref,'FS/EF/F')[1]
        child(obj.file_info['filename'],attachment(doc,int(ref.split()[0])),'attachment')
     # Non-page objects include action dictionaries, destinations and hidden
     # object metadata. Link annotations and Info/XMP were handled above.
     info=doc.xref_get_key(-1,'Info')[1].split(' ',1)[0]
     for idx in range(1,doc.xref_length()):
      if str(idx)==info:continue
      body=doc.xref_object(idx,compressed=True)
      if '/Subtype/Link' in body:continue
      if '@' in body or 'zenodo' in body.lower() or re.search(r'/(?:URI|FileSpec|Filespec|JS|Launch)\b',body):
       text(body,'object',idx,'reader_doi')
   else:
    binary=(b'\0' in head and ext(name) not in TEXT_EXT)
    if binary:row['kind']='binary'
    with path.open('rb') as src:
     if binary:lines(strings(src),'binary strings')
     else:lines(text_lines(src,head),'line')
  except Exception as exc:
   note({'unreadable':1},type(exc).__name__)
  ct.update(own)
  row.update(own);row.update(measures)
  row['result']='fail' if any(ct[k] for k in BLOCK) else 'pass'
  if depth==0:
   self.assets.append(dict(row,**ct,descendants=len(self.rows)-index-1))
   self.total.update(ct)
  return ct
 def write(self,out):
  out.mkdir(exist_ok=True,parents=True)
  cols=['member','kind','bytes','sha256','depth','children','pdf_pages','pdf_links',*FIELDS,'result']
  tsv(out/'ASSETS.tsv',cols+['descendants'],self.assets)
  tsv(out/'MEMBERS.tsv',cols,self.rows)
  tsv(out/'HITS.tsv',['member','source','position','category','count'],self.hits)
  tsv(out/'RECORD_DOI.tsv',['member','count'],[{'member':r['member'],'count':r['record_doi']} for r in self.rows if r.get('record_doi',0)])
  summary={k:self.total[k] for k in FIELDS}
  summary.update(assets=len(self.assets),members=len(self.rows)-len(self.assets),pdf_pages=sum(r.get('pdf_pages',0) for r in self.rows),pdf_links=sum(r.get('pdf_links',0) for r in self.rows),failed_assets=sum(r['result']=='fail' for r in self.assets))
  summary['result']='fail' if summary['failed_assets'] or not self.assets else 'pass'
  (out/'SUMMARY.json').write_text(json.dumps(summary,indent=2)+'\n')
  return summary
def main():
 p=argparse.ArgumentParser(description=__doc__)
 p.add_argument('assets',nargs='+',type=Path);p.add_argument('--out',type=Path,required=True)
 p.add_argument('--scratch',type=Path,help='Directory on disk for temporary member files')
 args=p.parse_args()
 jobs=[]
 for a in args.assets:
  if not a.exists():raise FileNotFoundError(a.name)
  if a.is_dir():
   if args.out.resolve().is_relative_to(a.resolve()):p.error('Keep results outside the scanned tree.')
   for base,folders,files in os.walk(a):
    folders[:]=sorted(x for x in folders if x!='.git')
    for f in sorted(files):
     v=Path(base)/f
     if f!='.git':jobs.append((v.relative_to(a).as_posix(),v))
  else:jobs.append((a.name,a))
 if not jobs:p.error('No assets found.')
 if len(jobs)!=len(set(k for k,_ in jobs)):p.error('Duplicate relative names. Scan each root separately.')
 scratch=args.scratch or args.out
 scratch.mkdir(exist_ok=True,parents=True)
 scanner=Scanner(scratch)
 for name,v in jobs:
  if v.is_symlink():scanner.visit(name,os.readlink(v).encode(),'symlink')
  else:scanner.visit(name,v)
 summary=scanner.write(args.out)
 print(json.dumps(summary,indent=2))
 return 0 if summary['result']=='pass' else 1
if __name__=='__main__':sys.exit(main())
