# SPDX-License-Identifier: MIT
"""Inspect the current LuaLaTeX pass in each Arabic console log. Supply optional seconds to wait for flags."""
import os,pathlib,re,sys,time
def allstat():
 summary=[]
 for target in ['complete','complete_machrek','debug']:
  console=pathlib.Path(os.environ.get("BUILD_ROOT","arfinal"))/target/"console"
  if not console.exists(): continue
  source=console.read_text(errors='replace')
  runs=list(re.finditer(r"^Run number (\d+) of rule 'lualatex'",source,re.M))
  if not runs:continue
  t=runs[-1]
  s=source[t.end():]
  tracker=re.compile(r"\(\./(content/[^ ()\n]*\.tex)|\[(\d{1,4})[\]\{]|^([!] |Overfull \\[hv]box \(([\d.]+)pt too|Missing character:|Error: |Fatal error|[\w.]+\.tex:\d+: |latexmk: Errors|.*multiply defined|.*TeX capacity exceeded|.*Output written on|.*Emergency stop)[^\n]*",re.M|re.I)
  file=''
  page='-'
  flags=[];over=0;maxover=0.
  for m in tracker.finditer(s):
   if m[1]:file=m[1]
   elif m[2]:page=m[2]
   else:
    if m[4]:
     over+=1
     maxover=max(maxover,float(m[4]))
     if float(m[4])<=2:continue
    ctx=s[m.end():][:500] if m[4] or m[0].startswith('! ') else ''
    flags.append((file,page,m[0][:200],ctx.strip()[:280]))
  if int(t[1])>1:
   for m in re.finditer(r"^LaTeX Warning: Reference .*undefined.*$",s,re.M):
    flags.append(('',page,m[0][:180],''))
  if int(t[1])>2:
   for m in re.finditer(r"^Package natbib Warning: Citation .*undefined.*$",s,re.M):
    flags.append(('',page,m[0][:180],''))
  summary.append([str(console.parent),t[1],page,file,over,maxover,flags])
 return summary
def main():
 duration=int(sys.argv[1]) if len(sys.argv)>1 else 0
 until=time.monotonic()+duration
 while True:
  s=allstat()
  if any(z[-1] for z in s) or time.monotonic()>=until:break
  time.sleep(4)
 print(time.strftime('%T UTC',time.gmtime()))
 for target,n,page,file,no,mo,flags in s:
  print(target,'pass',n,'printed',page,file,'#over',no,'max',mo,'flags',len(flags))
  for f,p,why,c in flags[:6]:print(' ',f,p,why,c)
if __name__=='__main__':main()
