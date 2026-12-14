# SPDX-License-Identifier: MIT
"""Arabic dependency layout. Compare accepted shared inputs and refresh only the five differing copies.
Run --plan before --apply. Without arguments, verify and issue the final ledger.
The locale's nested historical source/locale subtree is not a shared dependency and is never traversed.
"""
from pathlib import Path as P
import hashlib,sys,csv,re
EN=P('trees/en')
BASE=P('baseline/ar')
ROOT=P('work')
TARGET=ROOT/'locale/ar'
DEST=P('run/records/ar/VENDOR.tsv')
REFRESH={
 'open-logic-config.sty':'Use accepted term and formula macros. All optional language arguments in this edition begin with the single base letter, with optional subscript or prime.',
 'open-logic-locale.sty':'The shared English fallback has the current revision notice. The locale title page is selected separately.',
 'sty/open-logic-referencing.sty':'The shared definition is unchanged upstream. The Arabic page layout explicitly supplies its paragraph-permitting conditional after loading the parent.',
 'sty/open-logic.sty':'The parent selects the reference language separately from Babel. Arabic drivers specify English for the reference package.',
 'bib/open-logic.bib':'The shared bibliography carries the accepted hunk changes to dates, pagination, names, titles and entry data.'
}
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def parentfiles():
 for root in ['assets','bib','sty','include']:
  for f in sorted((EN/root).rglob('*')):
   if f.is_file():yield str(f.relative_to(EN))
 yield from ('open-logic-config.sty','open-logic-envs.sty','open-logic-locale.sty','open-logic-complete-config.sty','open-logic-complete.tex','open-logic-debug.tex','LICENSE.md')
def mirrored():
 for root in ['assets','bib','sty']:
  for f in sorted((BASE/'source'/root).rglob('*')):
   if f.is_file():yield str(f.relative_to(BASE/'source'))
 for f in sorted((BASE/'source').glob('*.sty')):yield f.name
def layout():
 files=['open-logic-complete.tex','open-logic-debug.tex']+[f'include/open-logic-{a}.tex' for a in ['part','chapter','section']]
 for path in files:
  t=(TARGET/path).read_text()
  v=re.search(r'(?m)^\\newcommand\*\{\\olpath\}\{([./]+)\}',t)[1]
  depth=4 if 'part.tex' in path else 5 if path.startswith('include/') else 2
  assert v=='/'.join(['..']*depth), (path,v)
  for needle in [r'\ollangid}{ar}',r'\olreferencelanguage}{english}',r'\input{\olpath/sty/open-logic.sty}',r'\input{\olpath/locale/\ollangid/open-logic-page-layout.sty}']:
   assert needle in t,(path,needle)
 assert r'\RenewDocumentCommand\oliflabeldef{m +m +m}' in (TARGET/'open-logic-page-layout.sty').read_text()
 args=set()
 for f in (TARGET/'content').rglob('*.tex'):
  t=f.read_text()
  args.update(re.findall(r'\\(?:Trm|Frm)(?:SOL)?\[([^]]+)\]',t))
  assert not re.search(r'\\(?:input|include|subfile)\s*\{[^}\n]*source/',t),f
 assert args=={'L','L_0',"L'"},args
 assert r'\bibliography{\olpath/bib/open-logic}' in (TARGET/'open-logic-complete.tex').read_text()
 return files
def examine(plan=False,apply=False):
 shared=list(parentfiles());copies=list(mirrored())
 assert len(copies)==22 and set(copies)<=set(shared)
 rows=[];edits={}
 for p in shared:
  e=EN/p;a=ROOT/p
  assert a.is_file() and sha(e)==sha(a),p
  b=BASE/'source'/p;t=TARGET/'source'/p
  if p in copies:
   assert not t.is_symlink() and t.resolve().is_relative_to((TARGET/'source').resolve())
   change=sha(b)!=sha(e)
   assert change==(p in REFRESH),p
   assert sha(t) in {sha(b),sha(e)},p
   if change:edits[p]=(e,t)
  elif p in layout_files or p=='open-logic-complete-config.sty':
   assert (TARGET/p).is_file()
  if p in copies:
   state='refresh' if change else 'identical'
   reason=REFRESH.get(p,f'The bundled copy of {p} is identical to the shared parent before and after this update.')
   row=[p,sha(e),str(a),sha(a),'source/'+p,sha(b),state,sha(t),reason]
  elif p in layout_files or p=='open-logic-complete-config.sty':
   row=[p,sha(e),str(a),sha(a),p,sha(BASE/p),'Arabic adapter',sha(TARGET/p),f'The locale selects its Arabic {p} beside the unmodified shared tree. The localized file is retained.']
  else:
   row=[p,sha(e),str(a),sha(a),'','','parent only','',f'The shared parent supplies {p}. There is no duplicate in the Arabic dependency directory.']
  rows.append(row)
 assert set(edits)==set(REFRESH)
 print('Verified',len(shared),'shared resources and',len(copies),'MSA-side dependency copies,',len(edits),'initial differences.')
 if plan:
  for p,(e,t) in sorted(edits.items()):print(p,sha(t),'=>',sha(e))
  return
 if apply:
  for p,(e,t) in sorted(edits.items()):
   if sha(t)!=sha(e):t.write_bytes(e.read_bytes())
  return examine()
 for p,(e,t) in edits.items():assert sha(e)==sha(t),p
 with DEST.open('w',encoding='utf8',newline='') as f:
  w=csv.writer(f,delimiter='\t',lineterminator='\n')
  w.writerow('english_file english_SHA256 shared_file shared_SHA256 edition_file initial_SHA256 treatment current_SHA256 reason'.split())
  w.writerows(rows)
if __name__=='__main__':
 layout_files=layout()
 examine('--plan' in sys.argv, '--apply' in sys.argv)
