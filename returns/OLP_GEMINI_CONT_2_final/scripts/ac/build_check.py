# SPDX-License-Identifier: MIT
"""Check each native Classical Arabic job before reversible link certification."""
from reader_common import *
from build_identity import same,unused
import importlib.util,shutil,collections
WORK=Path('work/locale/ar-classical').resolve()
EN=Path('trees/en').resolve()
PIN=Path('runtime/work').resolve()
SHARE=Path('/')/'usr'/'share'
RECS=R/'toolchain'
def redact(s):
 for base,name in [(PIN/'texroot/usr/share','TEXDIST'),(PIN,'TEXRUNTIME'),(Path.cwd(),'WORKROOT'),(SHARE,'SYSTEM_SHARE')]:
  s=s.replace(str(base)+'/',name+'/')
 s=re.sub(r'(?<!\w)/(usr|opt|home|var|etc|tmp|root|mnt|dev|workspace|lib64|lib)/[^\s(){}<>]*',lambda m:'SYSTEM/'+m[0].split('/')[-1],s)
 assert not re.search(r'[\w._+-]+@[\w.-]+\.[A-Za-z]{2,}\b',s)
 assert str(Path.cwd())not in s
 return s
def manifest(f):
 result={}
 for ln in f.read_text().splitlines():
  h,filename=ln.split('  ',1)
  p=Path(filename)
  assert re.fullmatch('[0-9a-f]{64}',h)and not p.is_absolute()and '..'not in p.parts and str(p)not in result
  result[str(p)]=h
 return result
def preflight(t,b,release):
 src=b/'locale/ar-classical'
 initial=manifest(b/'build-input.tsv')
 generated=manifest(b/'coverage-input.sha256')
 assert set(generated)=={'COVERAGE.json','open-logic-coverage.sty','open-logic-coverage-map.tex'}
 for name,h in initial.items():
  assert sha(src/name)==generated.get(name,h),name
  if release:assert unused(t,name,h) or same(name,h),name
 if release:assert generated.items()<=initial.items()
 coverage=load(src/'COVERAGE.json')
 assert coverage['lang']=='ar-classical'and len(coverage['units'])==722
 for i,r in enumerate(coverage['units'],1):
  name=r['path']
  assert r['order']==i and initial[name]==r['sha256']
  assert sha(EN/name)==coverage['upstream_input_sha256'][name]
  assert name.startswith('content/')and name.endswith('.tex')
 return coverage,initial
def logs(t,p,b,d):
 log=p.with_suffix('.log')
 s=log.read_text(errors='replace')
 text=(b/'console').read_text(errors='replace')
 assert (b/'CONVERGED').exists()and 'Latexmk: All targets' in text
 fd=p.with_suffix('.fdb_latexmk')
 statuses=[q for q in fd.read_text().splitlines()if q.startswith(('["bibtex ','["lualatex"'))]
 assert len(statuses)==2 and all(x.endswith(' 0') for x in statuses)
 n=len(re.findall(r"^Run number \d+ of rule 'lualatex'",text,re.M))
 assert n>0
 guards=re.findall(r'OL-LAYOUT-RUNTIME-GUARDS=PASS;count=(\d+)',text)
 assert len(guards)==n
 run=[]
 for i,event in enumerate(guards,1):
  q=b/'passes'/str(i)/p.name
  plain=q.with_suffix('.log').read_text(errors='replace')
  assert plain.rstrip().endswith('OL-LAYOUT-RUNTIME-GUARDS=PASS;count='+event)
  size=q.stat().st_size
  with fitz.open(q)as f:
   assert not f.is_repaired and len(f)>0
   count=len(f)
  run.append([i,count,size,sha(q),sha(q.with_suffix('.log')),sha(q.with_suffix('.fls')),sha(q.with_suffix('.aux'))])
 assert all(sha(q.with_suffix(ext))==sha(p.with_suffix(ext))for ext in ('.pdf','.log','.fls','.aux'))
 dump(d/'PRINT_RUN.tsv','pass pages bytes native_sha256 log_sha256 recorder_sha256 aux_sha256',run)
 a=dict(sha256=sha(p),pdf=p.name,pages=int(count),log_pages=int(count),bytes=int(size),engine_log=sha(log),original_log_sha256=sha(log),recorder_sha256=sha(p.with_suffix('.fls')),passes=n,job_status=statuses,tex_database=sha(fd))
 flags=dict(tex_errors=r'^! |Emergency stop|Fatal error occurred',missing_character=r'Missing character:',undefined_ref=r'Reference .*? undefined|There were undefined references',undefined_citation=r'Citation .*? undefined|There were undefined citations',duplicate_label=r'Label .*? multiply defined|There were multiply-defined labels',need_rerun=r'Rerun to get|Label\(s\) may have changed')
 for k,v in flags.items():a[k]=len(re.findall(v,s,re.M))
 assert not any(a[k]for k in flags),a
 sizes=[float(x)for x in re.findall(r'Overfull \\[hv]box \(([\d.]+)pt too',s)]
 a.update(overfull=len(sizes),max_pt=max(sizes,default=0),over_2pt=sum(x>2 for x in sizes))
 assert a['over_2pt']==0
 a.update(missing_glyphs=a['missing_character'],undefined_references=a['undefined_ref'],undefined_citations=a['undefined_citation'],multiply_defined_labels=a['duplicate_label'],overfull_total=a['overfull'],overfull_max_pt=a['max_pt'],overfull_gt_2pt=a['over_2pt'])
 # Apply the supplied script's parser as an independent cross-check. No script paths or launch code execute.
 import build_lua
 source=build_lua.GIVEN
 env=build_lua.supplied(b/'locale/ar-classical')
 second=env['parse_log'](log,p.with_suffix('.coverage.csv')if t=='complete'else None)
 for k in ('tex_errors','missing_glyphs','undefined_references','undefined_citations','multiply_defined_labels','overfull_gt_2pt'):assert second[k]==a[k]
 assert second['classical_sentinels_ok']and not second['rtl_registry_drift']and not second['lua_input_fix_errors'],second
 a.update(classical_sentinels_ok=True,required_sentinels=env['REQUIRED_SENTINELS'],page_count_source='Closed native PDF after the Lua stop callback')
 a.update(build_lua.verify(t,b,d))
 save(d/'SECOND_PARSE.json',dict(second,original_log_sha256=sha(log),parser_sha256=sha(source)))
 if t in BOOKS:
  assert 'OLP-CREDIT-PATCH-LOCAL=PASS'in s and 'OLP-CREDIT-PATCH-UPSTREAM=PASS'in s
  a.update(credit_patch_local_pass=True,credit_patch_upstream_pass=True)
 if t=='complete':
  assert second['unique_coverage_units']==722 and second['defIff_tag_set']
  cv=load(b/'COVERAGE_AUDIT.json')
  assert cv['status']=='PASS' and cv['job']==p.stem and not any(cv['errors'].values())
  assert cv['included_units']==cv['completed_units']==cv['recorder_units']==cv['expected_units']==722
  assert cv['evidence_sha256']=={'coverage_log':sha(p.with_suffix('.coverage.csv')),'recorder':sha(p.with_suffix('.fls'))}
  a.update(coverage=722,unique_coverage_units=722,defIff=True,defIff_tag_set=True)
  for item in (p.with_suffix('.coverage.csv'),b/'COVERAGE_AUDIT.json'):shutil.copyfile(item,d/item.name)
 with fitz.open(p)as f:
  outlines=f.get_toc()
  a['outlines']=len(outlines)
  assert len(f)==a['pages'] and not f.is_repaired
  assert all(x[1].strip()and 0<x[2]<=len(f)for x in outlines)
  if t in BOOKS:assert len(outlines)>0
 for file,body in [(d/log.name,s),(d/'console.log',text),(d/p.with_suffix('.blg').name,p.with_suffix('.blg').read_text(errors='replace'))]:
  file.write_text(redact(body))
 a.update(saved_log_sha256=sha(d/log.name),saved_console_sha256=sha(d/'console.log'),console_sha256=sha(b/'console'),build_manifest_sha256=sha(b/'build-input.tsv'))
 return a
def native(t):
 p,b,d=paths(t)
 final=b.parent.name in ('acproofs','acfinal','acrepair','acresolved')
 if t in BOOKS and (b/'SUPERSEDED').exists():
  print(t,'first candidate superseded by the corrected discharge pair')
  return
 if not final:d=b/'test-result'
 d.mkdir(exist_ok=True,parents=True)
 cv,initial=preflight(t,b,final)
 info=logs(t,p,b,d)
 if final:
  from build_record import recorder
  recorder(t,p,b,d,cv,initial)
 save(d/'NATIVE.json',dict(info,target=t))
 print(t,info['pages'],'pages',info['passes'],'passes',info['overfull'],'overfull, max',info['max_pt'],'pt',info['sha256'])
if __name__=='__main__':
 assert __debug__
 for t in sys.argv[1:]:native(t)
