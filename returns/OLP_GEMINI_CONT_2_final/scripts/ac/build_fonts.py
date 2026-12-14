# SPDX-License-Identifier: MIT
"""Bind actual published PDF subsets to the native output log and fonts opened in every pass."""
from build_record import *
from collections import defaultdict
from fontTools.ttLib import TTFont
OUT=Path('run/records/toolchain')
TEX='supplied TeX distribution'
MAP='generated TeX maps'
SYSTEM='host system fonts'
ED='Classical Arabic source'
def origins(name):
 if name.startswith('runtime/texroot/usr/share/'):return TEX,name[len('runtime/texroot/usr/share/'):]
 if name.startswith('runtime/texmf-var/'):return MAP,name[len('runtime/texmf-var/'):]
 if name.startswith('system-share/'):return SYSTEM,name[len('system-share/'):]
 assert name.startswith('fonts/'),name
 return ED,name
@lru_cache
def prior():
 old={}
 for r in read(Path('cp/records/toolchain/FONTS.tsv')):
  old.setdefault((r['source'],r['path']),set()).add(r['sha256'])
 for folder in ('superseded/ar-tables/records/toolchain','ar/toolchain/first_pass'):
  for f in (Path('cp/records')/folder).glob('INPUT_BINDING_*.tsv'):
   for r in read(f):
    name=r['project_path_or_font']
    if FONT.search(name):old.setdefault(origins(name),set()).add(r['sha256'])
 for r in read(Path('cp/records/ar/asset_preflight/ASSETS.tsv')):
  if r['member'].startswith('fonts/')and OUTLINE.search(r['member']):old.setdefault((ED,r['member']),set()).add(r['sha256'])
 for r in read(Path('run/records/fa/toolchain/LATIN_MODERN_MONO.tsv')):
  old.setdefault(origins(r['path']),set()).add(r['member_sha256'])
 for r in read(RECS/'CM_EXTENSION.tsv'):
  old.setdefault(origins(r['path']),set()).add(r['member_sha256'])
 return old
@lru_cache
def verified(name):
 where,rel=origins(name)
 path=font_file(name);h=sha(path)
 old=prior()[where,rel]
 if where==MAP:
  row,=[r for r in read(OUT/'MAP_REPLAY.tsv')if r['path']==rel]
  assert row['result']=='pass'and h==row['active_sha256'] and row['active_commands_sha256']==row['second_root_commands_sha256']
  why='CP09 generated map. Fresh replay matched every active command.'
 else:
  assert old=={h},(name,h,old)
  why='CP09 reader input'
  if where==ED:
   assert h==sha(Path('trees/ar-classical')/name)
   why='CP09 outline and original Classical Arabic tree'
  if path.name.startswith('cmex') and path.suffix=='.pfb' and name in {v['path'] for v in read(RECS/'CM_EXTENSION.tsv')}:why='Verified member of CP09 texlive-base archive'
  if path.name.startswith('lmmono'):why='Verified member of CP09 Latin Modern archive'
 return where,rel,h,','.join(sorted(old)),why
def ps_name(path):
 if path.suffix.lower()=='.pfb':
  return re.search(br'/FontName\s*/([^\s]+)',path.read_bytes())[1].decode()
 with TTFont(path,lazy=True)as font:
  name=font['name'].getDebugName(6)
  assert name
  return name
def inventory(p,fonts):
 source={ps_name(font_file(k)):k for k in fonts}
 assert len(source)==len(fonts)
 details=[]
 with fitz.open(p)as doc:
  objects={};freq=Counter()
  for page in doc:
   on_page=set()
   for obj,ext,kind,name,*_ in page.get_fonts(full=True):
    assert obj and objects.setdefault(obj,(ext,kind,name))==(ext,kind,name)
    on_page.add(obj)
   freq.update(on_page)
  for obj,(ext,kind,full)in sorted(objects.items()):
   psn=re.sub('^[A-Z]{6}[+]','',full)
   k=source.get(psn)or next(t for nn,t in source.items()if nn.lower()==psn.lower());h=verified(k)[2]
   embedded=doc.extract_font(obj)[-1];assert embedded
   tag,ref=doc.xref_get_key(obj,'ToUnicode')
   cmap=''
   if tag=='xref':
    data=doc.xref_stream(int(ref.split()[0]));assert data and b'begincmap'in data
    cmap=hashlib.sha256(data).hexdigest()
   assert cmap or kind=='Type1'
   details.append([obj,full,psn,kind,ext,len(embedded),hashlib.sha256(embedded).hexdigest(),freq[obj],int(bool(cmap)),cmap,k,h])
 assert {r[-2]for r in details}==set(fonts)
 return details
def bind(t):
 p,b,d=paths(t)
 final=b.parent.name in ('acproofs','acfinal','acrepair','acresolved')
 src=(b/'locale/ar-classical').resolve()
 if not final:d=b/'test-result'
 rec=RECS if final else d
 if final:
  g=load(d/'GATES.json')
  pdf=d/p.name
  assert sha(pdf)==g['pdf_sha256']and sha(p)==g['source_pdf_sha256']
 else:pdf=p
 run=read(d/'PRINT_RUN.tsv')
 opens=defaultdict(list);outputs=defaultdict(list)
 passes=[];raw=[]
 for i,row in enumerate(run,1):
  assert i==int(row['pass'])
  trial=b/'passes'/str(i)/p.name
  log=trial.with_suffix('.log');fls=trial.with_suffix('.fls')
  assert sha(log)==row['log_sha256']and sha(fls)==row['recorder_sha256']and sha(trial)==row['native_sha256']
  emitted={fontname(q,src)for q in listed(p,log.read_text(errors='replace'))}
  recorded={fontname(q,src):n for q,n in events(p,fls)[0].items()if FONT.search(q.name)}
  keys=set(recorded)|emitted
  for k in sorted(keys):
   where,rel,h,expect,why=verified(k)
   if k in recorded:opens[k].append(i)
   if k in emitted:outputs[k].append(i)
   raw.append([i,k,h,recorded.get(k,0),int(k in emitted),expect,why])
  passes.append([i,sha(trial),sha(log),sha(fls),len(recorded),len(emitted)])
 assert i==len(run)and sha(p)==sha(trial)
 engine={v['path']:v for v in read(rec/f'ENGINE_FONTS_{t}.tsv')}
 assert {k for k,v in engine.items()if v['engine_output']=='1'}==emitted
 launch={x['project_path_or_font']:x['sha256']for x in read(rec/f'INPUT_BINDING_{t}.tsv')if FONT.search(x['project_path_or_font'])}
 assert {k:verified(k)[2]for k in keys}==launch
 inv=inventory(p,emitted)
 if final:assert inv==inventory(pdf,emitted)
 dump(d/'FONTS.tsv','object full_name source_name type format embedded_bytes embedded_sha256 pages ToUnicode map_sha256 input_file input_sha256',inv)
 dump(rec/f'FONT_PASSES_{t}.tsv','pass native_pdf_sha256 log_sha256 recorder_sha256 input_paths output_paths',passes)
 dump(rec/f'FONT_EVIDENCE_{t}.tsv','pass path sha256 recorder_reads engine_output cp09_or_member_sha256 comparison',raw)
 files=[]
 for k in sorted(set(opens)|set(outputs)):
  where,rel,h,_,_=verified(k)
  used=[r for r in inv if r[-2]==k]
  evidence=[]
  if k in opens:evidence.append('LuaHBTeX recorder, passes '+','.join(map(str,opens[k])))
  if k in outputs:evidence.append('LuaHBTeX output log, passes '+','.join(map(str,outputs[k])))
  path=font_file(k)
  role={'.tfm':'metrics','.vf':'virtual font','.map':'map','.enc':'encoding'}.get(path.suffix.lower(),'embedded outline'if used else'outline opened without final subset')
  files.append([t,where,rel,role,path.stat().st_size,h,', '.join(evidence),','.join(str(r[0])for r in used),','.join(r[1]for r in used)])
 no_map=[r[2]for r in inv if not r[8]]
 summary=[t,sha(pdf),i,len(files),len(launch),len(emitted),len(inv),len(no_map),','.join(no_map)]
 print(t,len(files),'font inputs',len(inv),'embedded subsets',len(no_map),'without Unicode maps')
 return files,summary
def merge():
 result=[bind(t)for t in TARGETS]
 data=[r for files,_ in result for r in files]
 fields='target source path role bytes sha256 evidence pdf_objects pdf_names'
 dump(OUT/'FONTS_ar-classical.tsv',fields,data)
 dump(RECS/'FONT_SUMMARY.tsv','target pdf_sha256 passes inputs final_inputs embedded_sources embedded_objects no_to_unicode fonts_without_explicit_unicode_map',[r for _,r in result])
 rest=read(OUT/'FONTS.tsv')
 left=[list(r.values())for r in rest if r['edition']!='ar-classical']
 assert Counter(r[0]for r in left)['ps']==298 and Counter(r[0]for r in left)['ar']==398 and Counter(r[0]for r in left)['fa']==338
 dump(OUT/'FONTS.tsv','edition '+fields,left+[['ar-classical',*r]for r in data])
if __name__=='__main__':
 assert __debug__
 if len(sys.argv)>1:
  for t in sys.argv[1:]:bind(t)
 else:
  assert not os.getenv('BUILD_ROOT')or os.getenv('BUILD_ROOT')in ('acproofs','acfinal','acrepair','acresolved')
  merge()
