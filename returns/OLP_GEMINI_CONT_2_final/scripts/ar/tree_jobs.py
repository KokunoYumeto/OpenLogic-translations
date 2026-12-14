# SPDX-License-Identifier: MIT
"""Process the proof-order printing, preserving the earlier converged input and every further trial."""
from print_jobs import *
from pass_notes import copy_trial
import os
def resume(t,step='ready'):
 p,b,d=pdfpaths(t)
 assert b.parent.name=='arproofs'
 while True:
  s=(b/'console').read_text(errors='replace')
  if any(x in s for x in ['Fatal error occurred','Emergency stop','Errors, so I did not complete']):raise RuntimeError(t)
  n=len(re.findall(r"^Run number [0-9]+ of rule 'lualatex'",s,re.M))
  if 'Latexmk: All targets' in s and (t=='debug' or (b/'COVERAGE_AUDIT.json').exists()):break
  time.sleep(2)
 blocked()
 for j in range(1,n):
  hold=R/'records/superseded'/('ar-tree'+str(j))/t
  trial=Path('ar_temp','proof'+str(j),t,p.name)
  info=copy_trial(hold,trial,['.aux'])
  dump(hold/'PASS.tsv','pdf sha256 pages log_sha256 saved_log_sha256'.split(),[info])
 proofs=D/'proof_tables';rows=[]
 for r in read(proofs/'INPUTS.tsv'):
  if r['target']!=t:continue
  assert r['native_seed_pdf_sha256']==json.loads((R/'records/superseded/ar-tables/builds'/t/'NATIVE.json').read_text())['sha256']
  name=r['auxiliary']
  assert digest(proofs/t/name)==r['sha256'] and r['sha256']+'  '+name in (b/'starting-aux.sha256').read_text()
  h=digest(p.parent/name)
  rows.append([t,n,name,r['sha256'],h,'identical'if r['sha256']==h else 'changed'])
 dump(proofs/t/'CONVERGENCE.tsv','target passes file supplied_sha256 resulting_sha256 comparison'.split(),rows)
 print('Auxiliary differences',[r[2]for r in rows if r[-1]!='identical'],flush=True)
 steps=[('ready',t),('links_launch',str(b.parent),t),('run_after_links',t),('tree_views','index',t),('inspect_detail',t),('arrow_check',t),('st_fcenter',t),('photo_print',t,'final'),('pagination',t,'final'),('st_qed',t),('st_qed_aux',t),('st_qed_notes','magnify',t),('margin_check',t)]
 if t=='debug':steps+=[('margin_metrics',)]
 steps+=[(key,'after',t) for key in ['st_tag_audit','st_tag_views','st_direction','eh_rtl','eh_delimiters','links_edges','links_figures']]
 steps+=[('tree_identity',t)]
 i=[x[0] for x in steps].index(step)
 bad=[]
 for j,cmd in enumerate(steps[i:],i):
  try:call(*cmd)
  except subprocess.CalledProcessError:
   if j<4:raise
   bad.append(cmd[0])
 print('Finished',t,'unresolved steps',bad,flush=True)
 assert not bad
if __name__=='__main__':resume(*sys.argv[1:])
