# SPDX-License-Identifier: MIT
"""Additional comparisons at stable job boundaries. Respect the packaging lock."""
from print_jobs import *
def job(t):
 p,b,d=pdfpaths(t)
 n=2
 while True:
  u=R/'records/superseded'/('ar-reprint'+str(n))/t/'PRINT.json'
  v=D/'toolchain/print'/t/'PRINT.json'
  if u.exists() and u.stat().st_size:
   call('photo_print',t,str(n))
   if n==2:call('pagination',t,'pass2')
   n+=1
  elif v.exists() and v.stat().st_size:
   assert json.loads(v.read_text())['pass_number']==n
   call('photo_print',t,'native')
   call('print_flow',t)
   break
  else:time.sleep(1)
 while not (d/'GATES.json').exists():time.sleep(1)
 call('photo_print',t,'final')
 call('pagination',t,'final')
 print('Verified to linked stage',t,flush=True)
if __name__=='__main__':job(sys.argv[1])
