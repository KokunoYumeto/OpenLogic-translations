# SPDX-License-Identifier: MIT
"""Physical pass receipts for the superseded reader searches, including later redundant passes."""
from build_check import *
from datetime import datetime,timezone
def archive(root,reason):
 when=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
 out=Path('run/records/superseded')/('ar-classical-'+reason)
 rows=[];timings=[];closures=[]
 for t in BOOKS:
  p,b,d=paths(t,root)
  assert (b/'SUPERSEDED').is_file()
  source=b/'locale/ar-classical'
  preflight(t,b,False)
  console=(b/'console').read_text(errors='replace')
  progress=(b.parent/(t+'.log')).read_text()
  reports=re.findall(r'^(\S+Z) '+t+r' (\d+) (\d+) pages$',progress,re.M)
  for pos,(dt,i,n)in enumerate(reports,1):
   q=b/'passes'/i/p.name
   assert pos==int(i)
   lg=q.with_suffix('.log')
   text=lg.read_text(errors='replace')
   assert 'OL-LAYOUT-RUNTIME-GUARDS=PASS;'in text
   if pos==1 and (out/t/'PROOF.json').exists():
    proof=load(out/t/'PROOF.json')
    assert proof['pdf_sha256']==sha(q)==sha(out/t/q.name)and proof['log_sha256']==sha(lg)
    assert proof['saved_log_sha256']==sha(out/t/lg.name)
   with fitz.open(q)as pdf:
    assert not pdf.is_repaired and len(pdf)==int(n)
   logfolder=out/t/'other_passes'/i
   if pos>1:
    logfolder.mkdir(parents=True,exist_ok=True)
    safe=redact(text)
    if (logfolder/lg.name).exists():assert (logfolder/lg.name).read_text()==safe
    else:(logfolder/lg.name).write_text(safe)
   cp=(out/t if pos==1 else logfolder)/lg.name
   rows.append([dt,t,i,n,sha(q),sha(lg),sha(cp)if cp.exists()else'',sha(q.with_suffix('.fls')),sha(q.with_suffix('.aux')),sha(b/'build-input.tsv'),int(pos==1 and (out/t/'PROOF.json').exists())])
  active=re.split(r"^Run number \d+ of rule 'lualatex'",console,flags=re.M)
  pages=re.findall(r'^\[(\d+)(?=\]|\{)',active[-1],re.M)
  timings.append([when,t,len(active)-1,len(reports),pages[-1]if pages else '',int((b/'CONVERGED').is_file())])
  if (b/'SUPERSEDED').exists()and len(active)-1>len(reports):
   change=read(out/t/'CHANGE.tsv')
   assert not (b/'CONVERGED').exists()and reports and change
   last_write=datetime.fromtimestamp((b/'console').stat().st_mtime,timezone.utc).isoformat()
   closures.append([t,last_write,len(reports),len(active)-1,sha(b/'console'),sha(out/t/'CHANGE.tsv'),', '.join(x['path']for x in change),
      'Cancelled after preserving the first print and the replay inputs. The unfinished pass was excluded.'])
 if closures:dump(out/'STOPPED.tsv','target last_console_utc completed_prints interrupted_pass raw_console_sha256 change_sha256 superseding_changes outcome',closures)
 dump(out/'PASSES.tsv','utc target pass pages native_sha256 log_sha256 saved_log_sha256 recorder_sha256 aux_sha256 inputs_sha256 retained_as_seed',rows)
 f=out/'TIMINGS.tsv'
 former=[list(r.values())for r in read(f)]if f.is_file()else[]
 dump(f,'utc target started saved_passes latest_console_page_token latexmk_closed',former+timings)
 print(reason,len(rows),'passes checked',timings)
if __name__=='__main__':
 assert __debug__
 for root,reason in (('acproofs','discharge'),('acfinal','slash'),('acrepair','mark')):
  archive(root,reason)
