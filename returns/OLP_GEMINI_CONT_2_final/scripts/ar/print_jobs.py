# SPDX-License-Identifier: MIT
"""Monitor one Arabic job without editing its launch script.
Stage only completed job boundaries and successful native PDFs. A checkpoint
lock outside the deliverables prevents a new writing phase during packaging.
"""
from edits import *
from pages import pdfpaths
import time,shutil,subprocess
script=Path('run/scripts/ar')
def blocked():
 while Path('ar_temp/freeze-writing').exists():time.sleep(1)
def call(name,*args):
 blocked()
 print('Running',name,*args,flush=True)
 subprocess.run([sys.executable,'-B',str(script/(name+'.py')),*args],check=True)
def seeds():
 r=read(D/'PRINTING_INPUTS.tsv');assert len(r)==9
 for x in r:
  t=x['target']
  p=Path('ar_temp/passArchived',t,x['seed'])
  b=Path('arfinal',t)
  assert x['sha256']==digest(p) and x['sha256']+'  '+p.name in (b/'starting-aux.sha256').read_text()
  out=R/'records/superseded/ar-initial/builds'/t
  assert x['previous_pdf_sha256']==json.loads((out/'NATIVE.json').read_text())['sha256']
  dest=out/'auxiliary'
  dest.mkdir(exist_ok=True)
  shutil.copyfile(p,dest/p.name)
  assert digest(dest/p.name)==x['sha256']
def go(t):
 p,b,d=pdfpaths(t)
 done=0
 while True:
  s=(b/'console').read_text(errors='replace')
  if any(x in s for x in ['Fatal error occurred','Emergency stop','Errors, so I did not complete']):raise RuntimeError(t)
  n=len(re.findall(r"^Run number [0-9]+ of rule 'lualatex'",s,re.M))
  if n>done+1:
   trial=done+1
   call('reprint_pass',t,str(trial))
   done+=1
   continue
  if 'Latexmk: All targets' in s and (t=='debug' or (b/'COVERAGE_AUDIT.json').exists()):
   assert done+1==n
   break
  time.sleep(2)
 time.sleep(1)
 call('ready',t)
 call('reprint_pass',t,'0')
 call('links_launch',str(b.parent),t)
 call('run_after_links',t)
 call('print_views','index',t)
 call('inspect_detail',t)
 print('Ready for review',t,flush=True)
if __name__=='__main__':
 if sys.argv[1]=='seeds':seeds()
 else:go(sys.argv[1])
