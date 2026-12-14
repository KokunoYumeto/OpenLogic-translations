# SPDX-License-Identifier: MIT
"""Resolve the supplied exact Lua witnesses against the Classical Arabic working copy."""
from pathlib import Path as P
import re,ast,csv,collections,functools,difflib,hashlib,sys
from reader_common import sha,dump,save
BASE=P('trees/ar-classical')
WORK=P('work/locale/ar-classical')
EN=P('trees/en')
REC=P('run/records/ar-classical/toolchain')
LUA='open-logic-layout-input-fixes.lua'
GIVEN=P('src/ar-classical/build_ar_classical.py')
PARSER=re.compile(r'^  \{id=\[=\[(.*?)\]=\], suffix=\[=\[/(.*?)\]=\], line=(\d+), before=\[=\[(.*?)\]=\], after=\[=\[(.*?)\]=\], buffer_before=\[=\[(.*?)\]=\], buffer_after=\[=\[(.*?)\]=\], seen=0, opened=0\},?$')
def code_sha(s):return hashlib.sha256(s.encode()).hexdigest()
def supplied(locale):
 nodes=[n for n in ast.parse(GIVEN.read_text()).body if (
  isinstance(n,ast.FunctionDef) and n.name in ('verify_lua_input_fixes','parse_log') or
  isinstance(n,ast.Assign) and any(getattr(t,'id',None)=='REQUIRED_SENTINELS' for t in n.targets))]
 assert len(nodes)==3
 values={'re':re,'pathlib':__import__('pathlib'),'OL_DIR':EN,'AR_DIR':locale}
 exec(compile(ast.Module(nodes,[]),'supplied_parser','exec'),values)
 return values
def file(locale,name):
 assert not P(name).is_absolute()and '..'not in P(name).parts
 folder=EN if name.startswith('assets/')else locale
 return folder/name
@functools.lru_cache(None)
def lines(f):return f.read_text().splitlines()
def bindings(locale):
 data={};seen=set()
 for n,s in enumerate(lines(locale/LUA),1):
  if 'id=[=[' not in s:continue
  key,path,j,a,b,c,d=PARSER.fullmatch(s).groups()
  i=int(j)
  raw=lines(file(locale,path))
  assert raw[i-1]==a and a.rstrip(' ')==c and b.rstrip(' ')==d,key
  assert key not in data and (path,i)not in seen
  data[key]=(path,i,a,b,c,d,n)
  seen.add((path,i))
 assert len(data)==1853==supplied(locale)['verify_lua_input_fixes']()
 return data
def update():
 source=bindings(BASE)
 rebuilt=(BASE/LUA).read_bytes().decode().splitlines(keepends=True)
 delta=[]
 for k,(name,i,a,b,c,d,n)in source.items():
  f=file(WORK,name);before=lines(file(BASE,name));after=lines(f)
  if before==after:continue
  row=rebuilt[n-1]
  if k=='OLP-0286-rowbreak-math-carrier-272':
   assert row.count(r'\fn{EndSeq}')==4
   row=row.replace(r'\fn{EndSeq}',r'\fn{EndSequent}')
   a=a.replace(r'\fn{EndSeq}',r'\fn{EndSequent}')
  if k in ('OLP-0201-language-index-carrier-189','OLP-0201-language-index-carrier-190'):
   assert row.count(r'\Lang{L_')==2 and row.count(r'\Lang{L}_')==2
   row=row.replace(r'\Lang{L_',r"\Lang{L'_").replace(r'\Lang{L}_',r"\Lang{L}'_")
   a=a.replace(r'\Lang{L_',r"\Lang{L'_")
  if k=='OLP-0653-explicit-numeric-index-169':
   added=r'ويمكن تعريف تماثل~${\OLId{latin-ordinary}{h}}$ على الوجه الآتي. '
   assert row.count(a)==2 and row.count(b)==2
   row=row.replace(a,added+a).replace(b,added+b)
   a=added+a
  if i<=len(after)and a==after[i-1]:j=i
  else:
   v=[p+1 for p,x in enumerate(after)if x==a]
   if len(v)!=1:
    v=[t+i-s for s,t,l in difflib.SequenceMatcher(None,before,after,autojunk=False).get_matching_blocks()if s<i<=s+l]
   assert len(v)==1 and a==after[v[0]-1],(k,v)
   j,=v
   row=row.replace(f', line={i},',f', line={j},')
  if row!=rebuilt[n-1]:
   why='The last line of the quantifier rule remains verbatim after removal of an unsupported earlier paragraph.'if name.endswith('/axioms-rules-quantifiers.tex')else ('Use the restored full end-sequent identifier on both sides of the unchanged numeral and letter styling operation.'if k.endswith('carrier-272')else 'The earlier text correction moves the still identical layout witness to its new source line.')
   if k.startswith('OLP-0201-language-index-carrier-'):why='Preserve the restored language prime on the input and the styled side of this subscript placement.'
   if k=='OLP-0653-explicit-numeric-index-169':why='Preserve the restored introduction of the isomorphism before both indexed model names, with the original numeral treatment.'
   delta.append([k,name,i,j,code_sha(rebuilt[n-1]),code_sha(row),why])
   rebuilt[n-1]=row
 target=WORK/LUA
 adjusted=''.join(rebuilt).encode()
 assert target.read_bytes() in [(BASE/LUA).read_bytes(),adjusted]or '--extend'in sys.argv
 if target.read_bytes()!=adjusted:target.write_bytes(adjusted)
 lines.cache_clear()
 dest=REC/'TYPESETTING.tsv'
 data=[r for r in csv.reader(dest.open(),delimiter='\t') if r[0]!=LUA]
 data.append([LUA,sha(BASE/LUA),sha(target),'RUNTIME_ADJUSTMENTS.tsv and RUNTIME_INPUTS.tsv','Rebind the proven presentation edits to restored text without applying changes to that text in the callback.'])
 with dest.open('w',newline='')as stream:csv.writer(stream,delimiter='\t',lineterminator='\n').writerows(data)
 dump(REC/'RUNTIME_ADJUSTMENTS.tsv','id path base_line current_line original_row_sha256 current_row_sha256 reason',delta)
 return len(delta)
def check(locale,output=False):
 data=bindings(locale)
 if output:
  paths={r[0]for r in data.values()}
  files={name:sha(file(locale,name))for name in paths}
  rows=[[k,name,i,files[name],*[code_sha(t)for t in (a,b,c,d)],n]for k,(name,i,a,b,c,d,n)in data.items()]
  dest=REC/'RUNTIME_INPUTS.tsv'
  dump(dest,'id path line source_sha256 before_sha256 after_sha256 buffer_before_sha256 buffer_after_sha256 callback_line',rows)
  save(REC/'RUNTIME_CHECK.json',dict(callback=LUA,callback_sha256=sha(locale/LUA),input_sha256=sha(dest),supplied_script_sha256=sha(GIVEN),supplied_checked=len(data),separate_raw_and_buffer_checks=len(data),distinct_paths=len(paths),distinct_locations=len(data),duplicate_ids=0,duplicate_locations=0))
 return data
def verify(t,folder,directory):
 locale=folder/'locale/ar-classical'
 bound=check(locale)
 rows=[];expected=collections.Counter()
 for i in range(1,1+len(list((folder/'passes').iterdir()))):
  sub=folder/'passes'/str(i)
  log,=sub.glob('*.log')
  fls=log.with_suffix('.fls').read_text().splitlines()
  wd=P(fls[0][4:])
  inputs={(wd/s[6:]).resolve()for s in fls if s.startswith('INPUT ')}
  s=log.read_text(errors='replace')
  mark,=re.findall(r'OL-LAYOUT-RUNTIME-GUARDS=PASS;count=(\d+)',s)
  seen=collections.Counter()
  for k,v,fn in re.findall(r'OL-BUILD-FIX=([^\s;]+);line=(\d+);filename=([^\n]+)',s):
   name,j,*_=bound[k];path=file(locale,name).resolve()
   printed=(folder.resolve()/name if name.startswith('assets/')else path)
   assert printed.resolve()==path and int(v)==j and fn.startswith(str(printed))and path in inputs,(k,v,name)
   seen[k]+=1
  assert sum(seen.values())==int(mark)
  for k,(name,j,*_)in bound.items():
   p=file(locale,name).resolve()
   assert (p in inputs)==bool(seen[k]),(t,i,k,name,seen[k])
   if seen[k]:rows.append([i,k,name,j,seen[k]])
  if i>1:assert seen==expected
  expected=seen
 dump(directory/'RUNTIME_APPLIED.tsv','pass id path line applications',rows)
 return dict(lua_count=sum(expected.values()),lua_distinct=len(expected),lua_admitted=len(bound),lua_sha256=sha(locale/LUA),lua_applications_sha256=sha(directory/'RUNTIME_APPLIED.tsv'))
if __name__=='__main__':
 assert __debug__
 if '--update'in sys.argv:print('refreshed',update())
 p=P(sys.argv[1])if len(sys.argv)>1 and not sys.argv[1].startswith('--')else WORK
 print('Bound',len(check(p,p==WORK)))
