# SPDX-License-Identifier: MIT
"""Compare embedded streams with the native reader and join PostScript names to the actual engine inventory."""
from st_binding import DATA, RUNTIME, LOCALE
from edits import *
from pages import pdfpaths
import fitz
from fontTools.ttLib import TTFont
def ps_name(p):
 if p.suffix=='.pfb':
  m=re.search(br'/FontName\s*/([^\s]+)',p.read_bytes());assert m,p.name
  return m[1].decode('ascii')
 with TTFont(p,lazy=True) as f:
  r=f['name'].getDebugName(6)
  assert r
  return r
def source(name):
 if name.startswith('runtime/'):return RUNTIME/name[8:]
 if name.startswith('system-share/'):return Path('/')/'usr'/'share'/name[13:]
 return LOCALE/name
def inspect(p,eng):
 sources={}
 for r in read(eng):
  if r['engine_output']!='1':continue
  q=source(r['path'])
  assert digest(q)==r['sha256']
  n=ps_name(q);assert n not in sources
  sources[n]=r
 rows=[]
 with fitz.open(p) as doc:
  fonts={};usage=collections.Counter()
  for pg in doc:
   fs=set()
   for k,ext,typ,n,_,*rest in pg.get_fonts(full=True):
    assert k and fonts.setdefault(k,(ext,typ,n))==(ext,typ,n)
    fs.add(k)
   usage.update(fs)
  for k,(ext,typ,n) in sorted(fonts.items()):
   ps=re.sub('^[A-Z]{6}[+]','',n)
   if ps not in sources:print('unknown',ps, sorted(set(sources)-set(re.sub('^[A-Z]{6}[+]','',v[-1]) for v in fonts.values())))
   r=sources[ps];b=doc.extract_font(k)[-1]
   assert b
   kind,v=doc.xref_get_key(k,'ToUnicode')
   h=''
   if kind=='xref':
    data=doc.xref_stream(int(v.split()[0]))
    assert data and b'begincmap' in data
    h=hashlib.sha256(data).hexdigest()
   if typ!='Type1':assert h
   rows.append([k,n,ps,typ,ext,len(b),hashlib.sha256(b).hexdigest(),usage[k],int(bool(h)),h,r['path'],r['sha256']])
 assert set(r[2] for r in rows)==set(sources),set(sources)-set(r[2] for r in rows)
 print(p.name,len(rows),'subsets',sum(row[8] for row in rows),'mapped')
 return rows
def bind(t):
 p,b,d=pdfpaths(t);g=json.loads((d/'GATES.json').read_text());file=DATA/f'ENGINE_FONTS_{t}.tsv'
 assert digest(p)==g['source_pdf_sha256'] and digest(d/p.name)==g['pdf_sha256']
 a=inspect(p,file);w=inspect(d/p.name,file)
 assert a==w
 dump(d/'FONTS.tsv','object full_name source_name type format embedded_bytes embedded_sha256 pages ToUnicode map_sha256 input_file input_sha256'.split(),a)
if __name__=='__main__':
 for t in sys.argv[1:]:bind(t)
