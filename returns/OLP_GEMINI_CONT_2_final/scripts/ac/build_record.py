# SPDX-License-Identifier: MIT
"""Bind Classical Arabic reader inputs to each job's final recorder and BibTeX log.
Cache and auxiliary hashes represent end-of-pass bytes. Only source files,
the fixed revision and installed resources are treated as immutable.
"""
from build_check import WORK,PIN,EN,SHARE,RECS,manifest,preflight
from reader_common import *
from build_identity import same
from collections import Counter
from functools import lru_cache
FONT=re.compile(r'\.(?:pf[ab]|ttf|ttc|otf|tfm|vf|map|enc)$',re.I)
OUTLINE=re.compile(r'\.(?:pf[ab]|ttf|ttc|otf)$',re.I)
NUM={'complete':722,'debug':688,'sets':7,'basics':1}
@lru_cache
def originals():
 return {x['path'][5:]:x['sha256']for x in read(Path('depot/en/FILE_LIST.tsv'))if x['path'].startswith('repo/')}
def revision():
 v=load(Path('depot/en/REPO.json'))
 h=v['head_commit']
 assert h=='a699128f273f258ed289b7219c29db3a037c4877'
 return ''.join('\\def\\git'+k+'{'+val+'}\n'for k,val in [('AbbrevHash',h[:8]),('Hash',h),('AuthorDate',v['head_author_date'][:10]),('Describe',h[:8])])
def fontname(q,src):
 if q.is_relative_to(src/'fonts'):return str(q.relative_to(src))
 if q.is_relative_to(PIN):return 'runtime/'+str(q.relative_to(PIN))
 assert q.is_relative_to(SHARE/'fonts'),q.name
 return 'system-share/'+str(q.relative_to(SHARE))
def font_file(name):
 if name.startswith('runtime/'):return PIN/name[8:]
 if name.startswith('system-share/'):return SHARE/name[13:]
 assert name.startswith('fonts/'),name
 return WORK/name
def events(p,fls):
 lines=fls.read_text().splitlines()
 assert lines[0]=='PWD '+str(p.parent.resolve())
 inputs=Counter()
 outputs=set()
 for line in lines[1:]:
  kind,f=line.split(' ',1)
  q=(p.parent/f).resolve()
  if kind=='INPUT':inputs[q]+=1
  else:
   assert kind=='OUTPUT'and q.is_relative_to(p.parent.resolve()),q.name
   outputs.add(q)
 assert {p.resolve(),p.with_suffix('.log').resolve()}<=outputs
 return inputs,outputs
def listed(p,log):
 names=set(re.findall(r'<([^<>\n]+?\.(?:otf|ttf|ttc|pf[ab]))>',log,re.I))
 assert names
 return {(p.parent/name).resolve()for name in names}
def recorder(t,p,b,d,cv,initial,sample=False):
 src=(b/'locale/ar-classical').resolve()
 folder=RECS if not sample else d
 folder.mkdir(exist_ok=True,parents=True)
 raw=p.with_suffix('.fls')
 inputs,outputs=events(p,raw)
 scope={}
 units={r['path']:r for r in cv['units']}
 content=set()
 hashes={}
 for path,n in inputs.items():
  if path==p.parent.resolve()/'tempfile.cff':
   assert not path.exists()and 'tempfile.cff'not in initial and path not in outputs
   scope['transient','tempfile.cff']=('',n)
   continue
  assert path.is_file(),path.name
  h=hashes[path]=sha(path)
  if path.is_relative_to(src):
   name=str(path.relative_to(src))
   if name in initial:
    k='locale'
    assert path not in outputs
    if not sample:assert h==initial[name] and same(name,h),name
    if name.startswith('content/')and name.endswith('.tex'):content.add(name)
   elif path==p.parent.resolve()/'.git/gitHeadInfo.gin':
    k='revision'
    assert path.read_text()==revision()and path not in outputs
   elif path.is_relative_to(p.parent.resolve()/'tex-cache'):k='cache'
   else:
    assert path.parent==p.parent.resolve()and path.name.startswith(p.stem+'.'),name
    assert path.suffix in ('.aux','.toc','.out','.pcr','.prb','.thm','.bbl','.lof','.lot','.idx','.ind'),name
    k='auxiliary'
  elif path.is_relative_to(EN):
   k='accepted'
   name=str(path.relative_to(EN))
   assert not name.startswith(('content/','locale/'))and originals()[name]==h,name
  else:
   k='font'if OUTLINE.search(path.name)else'toolchain'
   if path.is_relative_to(PIN):name='runtime/'+str(path.relative_to(PIN))
   else:
    assert path.is_relative_to(SHARE),path.name
    name='system-share/'+str(path.relative_to(SHARE))
  assert (k,name)not in scope
  scope[k,name]=(h,n)
 assert len(content)==NUM[t]and content<=units.keys(),(t,len(content),content-units.keys())
 assert any(k=='revision'for k,_ in scope)
 assert sum(n for _,n in scope.values())==sum(inputs.values())
 eng=listed(p,p.with_suffix('.log').read_text(errors='replace'))
 fonts=[]
 for q in sorted({path for path in inputs if OUTLINE.search(path.name)}|eng):
  name=fontname(q,src);h=sha(q)
  assert h==sha(font_file(name)),name
  k='engine-font'
  if q not in inputs:scope[k,name]=(h,0)
  else:
   k='locale' if q.is_relative_to(src)else 'font'
   assert scope[k,name]==(h,inputs[q])
  fonts.append([k,name,h,int(q in inputs),int(q in eng)])
 blg=p.with_suffix('.blg')
 bib=re.findall(r'^(?:The style file|Database file #\d+): (\S+)',blg.read_text(),re.M)
 assert len(bib)==2
 for f in bib:
  q=(p.parent/f).resolve()
  name=str(q.relative_to(EN))
  assert name in ('bib/open-logic.bib','bib/natbib-oup.bst')and sha(q)==originals()[name]
  assert ('bibtex',name)not in scope
  scope['bibtex',name]=(sha(q),0)
 bind=folder/f'INPUT_BINDING_{t}.tsv'
 dump(bind,'scope project_path_or_font sha256 recorder_reads',[[k,name,*v]for(k,name),v in sorted(scope.items())])
 ef=folder/f'ENGINE_FONTS_{t}.tsv'
 dump(ef,'scope path sha256 recorder_input engine_output',fonts)
 unitfile=folder/f'READER_UNITS_{t}.tsv'
 dump(unitfile,'unit path edition_sha256 english_sha256 recorder_reads',[[r['id'],name,r['sha256'],cv['upstream_input_sha256'][name],scope['locale',name][1]]for name,r in units.items()if name in content])
 for name in ['build-input.tsv','coverage-input.sha256','starting-aux.sha256']:
  if (b/name).exists():(d/name).write_bytes((b/name).read_bytes())
 record=dict(target=t,pdf=p.name,source_pdf_sha256=sha(p),fls_sha256=sha(raw),log_sha256=sha(p.with_suffix('.log')),bibtex_log_sha256=sha(blg),recorder_reads=sum(inputs.values()),input_files=len(inputs),output_files=len(outputs),coverage_units=len(content),input_binding_sha256=sha(bind),reader_units_sha256=sha(unitfile),engine_font_sha256=sha(ef),engine_output_fonts=len(eng),documented_inputs=dict(Counter(k for k,_ in scope)),cache_and_auxiliary='End-of-pass bytes')
 save(d/'RECORDER.json',record)
 print(t,len(content),'units',len(inputs),'input files',len(eng),'output font files')
if __name__=='__main__':
 assert __debug__
 for t in sys.argv[1:]:
  p,b,d=paths(t);sample=b.parent.name not in ('acproofs','acfinal','acrepair','acresolved')
  if sample:d=b/'test-result'
  cv,initial=preflight(t,b,not sample)
  recorder(t,p,b,d,cv,initial,sample)
