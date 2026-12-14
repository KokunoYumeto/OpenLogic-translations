# SPDX-License-Identifier: MIT
"""Follow up the book drivers after the final and plain paint match has been checked by pending.sh."""
from edits import *
from pages import pdfpaths
import subprocess,time
def task(t):
 p,b,d=pdfpaths(t)
 wait=Path('ar_temp/freeze-writing')
 def call(*args):
  while wait.exists():time.sleep(2)
  script,*argv=args
  print(script,*argv,flush=True)
  if script=='inclusion':cmd=['bash','run/scripts/ps/inclusion.sh']
  elif script=='inspect':cmd=[sys.executable,'-B','-c','from st_fonts import inspect;inspect("'+t+'")']
  else:cmd=[sys.executable,'-B','run/scripts/ps/'+script+'.py',*argv]
  import os
  subprocess.run(cmd,check=True,env={**os.environ,'PYTHONPATH':'run/scripts/ps:run/scripts'})
 while True:
  s=Path('psfix','pending-'+t+'.log').read_text()
  if 'render pairs matched byte for byte' in s:break
  if 'Error:' in s or 'Traceback' in s:raise RuntimeError(s[-250:])
  time.sleep(2)
 todo=[('arrow_views','index',t),('arrow_check',t),('st_binding',t),('crosscheck',t)]
 if t=='complete':todo.extend([('inclusion',),('alias_links',)])
 todo.extend([(x,t) for x in ['link_evidence','frame_check','st_qed','st_qed_aux']])
 todo.extend([('st_qed_notes',t,'magnify'),('margin_check',t)])
 if t=='debug':todo.append(('margin_metrics',))
 todo.extend([('inspect',),('reader_guard',t),('arrow_identity',t)])
 failures=[]
 for fn in todo:
  try:call(*fn)
  except subprocess.CalledProcessError:failures.append(fn[0])
 print(t,'steps to recheck',failures,flush=True)
 assert not failures
if __name__=='__main__':task(sys.argv[1])
