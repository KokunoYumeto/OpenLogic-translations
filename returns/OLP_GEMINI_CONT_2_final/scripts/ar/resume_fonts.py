# SPDX-License-Identifier: MIT
"""Audit native and linked LuaLaTeX font inventories for all five jobs.
The first pass can open additional outlines while priming a fresh cache.
Associate those with their true pass and keep PDF object links separate.
"""
from pathlib import Path as P
from collections import Counter,defaultdict
import sys,csv,json,hashlib,re,fitz
from font_check import inspect
from pages import digest
RUN=P('run')
OUT=RUN/'records/toolchain'
AR=RUN/'records/ar/toolchain'
TEX=P('runtime/work').resolve()
SRC=P('work/locale/ar').resolve()
SHARE=P('/')/'usr'/'share'
OLD=P('cp/records/superseded/ar-tables/records/toolchain')
FIRST=P('cp/records/ar/toolchain/first_pass')
PAT=re.compile(r'\.(?:pfa|pfb|ttf|ttc|otf|tfm|vf|map|enc)$',re.I)
JOBS=('complete','complete_machrek','debug')
EXAMPLES=('sets','basics')
def rows(p):
 with p.open(newline='')as f:return list(csv.DictReader(f,delimiter='\t'))
def table(p,head,data):
 with p.open('w',newline='') as f:
  w=csv.writer(f,delimiter='\t',lineterminator='\n')
  w.writerow(head.split()if isinstance(head,str)else head)
  w.writerows(data)
def readj(p):return json.loads(p.read_text())
def sha(data):return hashlib.sha256(data).hexdigest()
def origins(name):
 if name.startswith('runtime/texroot/usr/share/'):
  return 'supplied TeX distribution',name[len('runtime/texroot/usr/share/'):],TEX/name[8:]
 if name.startswith('runtime/texmf-var/'):
  return 'generated TeX maps',name[len('runtime/texmf-var/'):],TEX/name[8:]
 if name.startswith('system-share/'):
  return 'host system fonts',name[13:],SHARE/name[13:]
 assert name.startswith('fonts/'),name
 return 'Modern Standard Arabic source',name,SRC/name
def baseline(t):
 original={}
 for folder in (OLD,FIRST):
  for j in (JOBS if t in EXAMPLES else [t]):
   for r in rows(folder/f'INPUT_BINDING_{j}.tsv'):
    name,h=r['project_path_or_font'],r['sha256']
    if PAT.search(name):
     assert original.setdefault(name,h)==h,name
 return original
def verify_inputs(t):
 original=baseline(t)
 maps={q['path']:q for q in rows(OUT/'MAP_REPLAY.tsv')}
 for name,h in original.items():
  src,rel,p=origins(name)
  if src=='generated TeX maps':
   m=maps[rel]
   assert m['result']=='pass'and digest(p)==m['active_sha256'] and m['active_commands_sha256']==m['second_root_commands_sha256']
  else:assert digest(p)==h,name
 return original
def normalize(path,src):
 path=path.resolve()
 if path.is_relative_to(src):name=str(path.relative_to(src))
 elif path.is_relative_to(TEX):name='runtime/'+str(path.relative_to(TEX))
 else:
  assert path.is_relative_to(SHARE/'fonts')
  name='system-share/'+str(path.relative_to(SHARE))
 assert digest(path)==digest(origins(name)[2])
 return name
def read_pass(fls,src):
 lines=fls.read_text().splitlines()
 cwd=P(lines[0].removeprefix('PWD '))
 assert cwd.is_relative_to(src)
 return Counter(normalize(cwd/line[6:],src) for line in lines if line.startswith('INPUT ')and PAT.search(line))
def output_fonts(text,src,cwd):
 return {normalize(cwd/name,src)for name in re.findall(r'<([^<>\n]+?\.(?:ttf|otf|pfb|ttc))>',text,re.I)}
def sources(t,n,trial,cwd,seen,emitted,console):
 data=[t,n,digest(trial),digest(trial.with_suffix('.log')),digest(trial.with_suffix('.fls')),digest(console),len(seen),len(emitted)]
 folder=AR/'font_passes'
 folder.mkdir(exist_ok=True)
 f=folder/f'{t}-{n}.tsv'
 table(f,'path sha256 input_count engine_output',[[p,digest(origins(p)[2]),seen[p],int(p in emitted)]for p in sorted(set(seen)|emitted)])
 return [*data,digest(f)]
def record(t,reports):
 table(AR/'font_passes'/f'{t}.tsv','target pass native_pdf_sha256 log_sha256 recorder_sha256 console_sha256 recorder_paths output_paths table_sha256',reports)
def standalone(t,old):
 base=P('ar_standalone')/t
 src=(base/'locale/ar').resolve()
 release=RUN/'releases/ar/builds'/t
 g=readj(release/'GATES.json')
 native=src/'content/sets-functions-relations/sets'/g['pdf']
 final=release/g['pdf']
 assert g['olp_links'] and g['automatic_gate']
 assert digest(final)==g['pdf_sha256'] and digest(native)==g['source_pdf_sha256']
 log=native.with_suffix('.log')
 assert digest(log)==g['original_log_sha256']
 console=(base/'console').read_text()
 passes=re.split(r"^Run number \d+ of rule 'lualatex'",console,flags=re.M)[1:]
 emitted=output_fonts(log.read_text(),src,native.parent)
 assert passes and 'Latexmk: All targets' in passes[-1]
 assert all(output_fonts(s,src,native.parent)==emitted for s in passes)
 recorder=read_pass(native.with_suffix('.fls'),src)
 record(t,[sources(t,len(passes),native,native.parent,recorder,emitted,base/'console')])
 seen={name:[len(passes)] for name in recorder}
 launched={name:digest(origins(name)[2])for name in set(recorder)|emitted}
 eng=AR/f'ENGINE_FONTS_{t}.tsv'
 table(eng,'scope path sha256 recorder_input engine_output',[
  ['engine-font'if k not in recorder else 'font',k,h,int(k in recorder),int(k in emitted)]for k,h in sorted(launched.items())if k.endswith(('.pfb','.ttf','.otf','.ttc'))])
 obj=inspect(native,eng)
 assert obj==inspect(final,eng)
 table(release/'FONTS.tsv','object full_name source_name type format embedded_bytes embedded_sha256 pages ToUnicode map_sha256 input_file input_sha256',obj)
 return audit(t,native,final,g,old,launched,emitted,seen,len(passes))
def bind(t):
 old=verify_inputs(t)
 if t in EXAMPLES:return standalone(t,old)
 b=P('arproofs')/t
 src=(b/'locale/ar').resolve()
 release=RUN/'releases/ar/builds'/t
 g=readj(release/'GATES.json')
 native=src/g['pdf']
 final=release/g['pdf']
 assert g['olp_links'] and g['automatic_gate']
 assert digest(final)==g['pdf_sha256'] and digest(native)==g['source_pdf_sha256']
 files=rows(AR/f'INPUT_BINDING_{t}.tsv')
 launched={r['project_path_or_font']:r['sha256']for r in files if PAT.search(r['project_path_or_font'])}
 engines={r['path']:r for r in rows(AR/f'ENGINE_FONTS_{t}.tsv')}
 emitted={k for k,r in engines.items() if r['engine_output']=='1'}
 assert all(launched[k]==r['sha256']for k,r in engines.items())
 assert {r['path']:r['sha256']for r in rows(OLD/f'ENGINE_FONTS_{t}.tsv') if r['engine_output']=='1'}=={k:launched[k]for k in emitted}
 assert ('fonts/OpenLogicMachrekDigits-Regular.otf' in emitted)==(t=='complete_machrek')
 seen=defaultdict(list)
 reports=[]
 runs=rows(RUN/'records/ar/proof_tables'/t/'PRINT_RUN.tsv')
 for i,r in enumerate(runs,1):
  assert i==int(r['pass']) and r['target']==t
  trial=native if i==len(runs) else P('ar_temp')/f'proof{i}'/t/g['pdf']
  assert r['pdf_sha256']==digest(trial) and r['log_sha256']==digest(trial.with_suffix('.log'))
  assert output_fonts(trial.with_suffix('.log').read_text(),src,src)==emitted
  recorder=read_pass(trial.with_suffix('.fls'),src)
  reports.append(sources(t,i,trial,src,recorder,emitted,b/'console'))
  for name in recorder:seen[name].append(i)
 record(t,reports)
 assert {k for k,v in seen.items() if len(runs) in v}|emitted==set(launched)
 return audit(t,native,final,g,old,launched,emitted,seen,len(runs))
def audit(t,native,final,g,old,launched,emitted,seen,npasses):
 inventory=rows(final.parent/'FONTS.tsv')
 objects=defaultdict(list)
 no_unicode=[]
 ids=set()
 for v in inventory:
  name=v['input_file'];k=int(v['object'])
  assert name in emitted and launched[name]==v['input_sha256']
  assert k not in ids
  ids.add(k)
  objects[name].append((k,v['full_name']))
  if v['ToUnicode']!='1':
   assert v['type']=='Type1'
   no_unicode.append(v['source_name'])
 assert set(objects)==emitted
 for pdf in [native,final]:
  with fitz.open(pdf)as d:
   used=Counter()
   for page in d:used.update({f[0] for f in page.get_fonts(full=True)})
   assert set(used)==ids
   for v in inventory:
    k=int(v['object'])
    assert used[k]==int(v['pages'])
    full,ext,kind,data=d.extract_font(k)
    assert data and len(data)==int(v['embedded_bytes'])and sha(data)==v['embedded_sha256']
    mode,ref=d.xref_get_key(k,'ToUnicode')
    if ref!='null':
     assert mode=='xref'and sha(d.xref_stream(int(ref.split()[0])))==v['map_sha256']
    else:assert v['ToUnicode']=='0'
 result=[];evidence=[]
 for name in sorted(set(seen)|emitted):
  source,rel,f=origins(name)
  h=digest(f)
  if name in launched:assert h==launched[name]
  assert name in old,name
  if f.suffix!='.map':assert h==old[name]
  used=sorted(objects[name])
  role={'.tfm':'metrics','.vf':'virtual font','.map':'map','.enc':'encoding'}.get(f.suffix.lower(),'embedded outline' if used else 'outline opened without embedded subset')
  notes=[]
  passes=','.join(map(str,seen.get(name,[])))
  if passes:notes.append('LuaHBTeX recorder, passes '+passes)
  if used:notes.append('LuaHBTeX output logs, passes 1 to '+str(npasses))
  result.append([t,source,rel,role,f.stat().st_size,h,', '.join(notes),','.join(str(q)for q,_ in used),','.join(q for _,q in used)])
  evidence.append([t,g['pdf_sha256'],name,h,old[name],passes,len(used)])
 summary=[t,g['pdf_sha256'],npasses,len(result),len(launched),len(emitted),len(ids),len(no_unicode),','.join(no_unicode)]
 print('Verified',summary,flush=True)
 return result,evidence,summary
def merge():
 bundle=[bind(j)for j in JOBS+EXAMPLES]
 data=[r for job,_,_ in bundle for r in job]
 ps=rows(OUT/'FONTS_ps.tsv')
 fields=list(ps[0])
 assert len(ps)==298 and len(fields)==9
 table(OUT/'FONTS_ar.tsv',fields,data)
 table(AR/'FONT_BINDINGS.tsv','target pdf_sha256 path input_sha256 cp09_sha256 recorder_passes embedded_objects',[r for _,e,_ in bundle for r in e])
 table(AR/'FONT_SUMMARY.tsv','target pdf_sha256 passes inputs final_inputs embedded_sources embedded_objects no_to_unicode fonts_without_explicit_unicode_map',[v for _,_,v in bundle])
 allrows=[['ps',*r.values()]for r in ps]+[['ar',*r]for r in data]
 for item in rows(OUT/'FONTS.tsv'):
  if item['edition']not in ('ps','ar'):allrows.append(list(item.values()))
 table(OUT/'FONTS.tsv',['edition',*fields],allrows)
 print(len(data),'Modern Standard Arabic font inputs in',len(allrows),'edition/target/file rows')
if __name__=='__main__':
 if len(sys.argv)>1 and sys.argv[1]=='restore':
  for t in JOBS:print(t,len(verify_inputs(t)))
 elif len(sys.argv)>1:
  for t in sys.argv[1:]:bind(t)
 else:merge()
