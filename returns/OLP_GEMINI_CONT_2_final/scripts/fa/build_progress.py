# SPDX-License-Identifier: MIT
"""Capture the current Persian LuaLaTeX jobs. The warm starts are optional and not required for replay."""
from build_check import *
from datetime import datetime,timezone
def warm(t,b):
 rows=[]
 start=b/'starting-aux.sha256'
 if not start.is_file():return rows
 digests=manifest(start)
 s=Path('faseed')/t/'locale/fa'
 trial=Path('fatrial')/t
 k=1 if t=='complete'else 4
 old=trial/('locale/fa' if t=='complete'else'passes/4')
 reprint=b.parent.name in ('fafinal','fatables')
 if reprint:
  seq={r['file']:r for r in read(b.parent/'seeds.tsv')if r['target']==t}
  assert set(seq)==set(digests)
  k,={int(q['print'])for q in seq.values()}
  old=Path('faproofs')/t/'passes'/str(k)
  s=Path('fawarm')/t/'locale/fa'
  if b.parent.name=='fatables':
   old=Path('fafinal')/t/'passes'/str(k)
   s=Path('fafinal')/t/'locale/fa'
 assert t in BOOKS
 pdf=old/('open-logic-'+t+'-fa.pdf')
 x=re.findall(r'^Output written on (\S+) \((\d+) pages?, (\d+) bytes',pdf.with_suffix('.log').read_text(errors='replace'),re.M)
 assert len(x)==1 and x[0][0]==pdf.name and int(x[0][2])==pdf.stat().st_size
 with fitz.open(pdf)as doc:assert not doc.is_repaired and int(x[0][1])==len(doc)
 for f,h in sorted(digests.items()):
  assert Path(f).suffix in ('.aux','.bbl','.toc','.out','.pcr','.prb','.thm')and sha(s/f)==h
  if reprint:
   assert seq[f]['pdf_sha256']==sha(pdf) and seq[f]['sha256']==h
   if int(seq[f]['separate_bibtex']):
    assert f.endswith('.bbl')
    rows.append([t,k,sha(pdf),x[0][1],f,(s/f).stat().st_size,h])
    continue
  assert sha(old/f)==h
  rows.append([t,k,sha(pdf),x[0][1],f,(s/f).stat().st_size,h])
 return rows
def progress():
 if Path('fafinal/LAUNCHED').exists():assert os.getenv('BUILD_ROOT') in ('fafinal','fatables')
 when=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
 warmups=[];pre=[];passes=[];state=[];common=set()
 for t in TARGETS:
  p,b,d=paths(t)
  closing='--prior-layout'in sys.argv
  cv,initial=preflight(t,b,not closing)
  if closing:
   assert [name for name,h in initial.items()if sha(WORK/name)!=h]==['open-logic-figure-layout.lua']
  common.add(sha(b/'build-input.tsv'))
  for item in ('build-input.tsv','coverage-input.sha256'):
   (RECS/item).write_bytes((b/item).read_bytes())
  seeds=warm(t,b)
  warmups+=seeds
  pre.append([t,len(initial),sha(b/'build-input.tsv'),sha(b/'coverage-input.sha256'),len(cv['units']),len(seeds),(b/'preflight').read_text().strip()])
  qlog=b.parent/(t+'.log')
  info=qlog.read_text().splitlines()if qlog.is_file()else[]
  assert info
  start=info[0].split()[0]
  reports=re.findall(r'^(\S+Z) '+t+r' (\d+) (\d+) pages$',qlog.read_text(),re.M)
  for i,(dt,num,count)in enumerate(reports,1):
   assert int(num)==i
   snap=b/'passes'/num/p.name
   with fitz.open(snap)as doc:
    assert not doc.is_repaired and len(doc)==int(count)
   passes.append([dt,t,i,count,snap.stat().st_size,sha(snap),sha(snap.with_suffix('.log')),sha(snap.with_suffix('.fls')),sha(snap.with_suffix('.aux'))])
  text=(b/'console').read_text(errors='replace')
  plans=re.split(r"^Run number \d+ of rule 'lualatex'",text,flags=re.M)
  chunks=re.findall(r'^\[(\d+)(?=\]|\{)',plans[-1],re.M)
  active=len(plans)-1
  converged=(b/'CONVERGED').exists()
  certified=(d/'NATIVE.json').exists() and sha(p)==load(d/'NATIVE.json')['sha256']
  if certified:
   assert converged and len(reports)==active
  state.append([when,t,start,active,len(reports),chunks[-1]if chunks else '',int(converged),int(certified)])
 assert len(common)==1
 dump(RECS/'BUILD_PREFLIGHT.tsv','target initial_files initial_manifest_sha256 generated_manifest_sha256 edition_units warm_inputs coverage_preflight',pre)
 dump(RECS/'WARM_START.tsv','target trial_pass trial_pdf_sha256 trial_pages file bytes sha256',warmups)
 dump(RECS/'BUILD_PASSES.tsv','utc target pass pages bytes native_sha256 log_sha256 recorder_sha256 aux_sha256',passes)
 history=RECS/'BUILD_PROGRESS.tsv'
 previous=[list(r.values())for r in read(history)]if history.exists()else[]
 dump(history,'utc target launch_utc current_pass saved_passes latest_console_page_token converged native_gate',previous+state)
 print(len(pre),'preflight inventories coincide,',len(warmups),'warm inputs,',len(passes),'completed passes')
 for row in state:print(*row)
if __name__=='__main__':
 assert __debug__
 progress()
