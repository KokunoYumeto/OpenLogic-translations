# SPDX-License-Identifier: MIT
from letters import *
def atoms(p):
 t=native(p.read_text())
 t=re.sub(r'\\(begin|end)\{(gathered|aligned)\}|\\\\(\[.*?\])?|\\(quad|,|!|;)|[ $&\n\t]','',t)
 ret=[]
 for m in re.finditer(r'\\(AxiomC|\w+InfC|RightLabel)\{',t):
  d=1
  for j in range(m.end(),len(t)):
   d+=(t[j]=='{')-(t[j]=='}')
   if not d:break
  ret.append((m[1],t[m.end():j]))
 return ret
out=[]
for f in ['propositional-rules','structural-rules']:
 fp=P('content/many-valued-logic/sequent-calculus/'+f+'.tex')
 a,b=(atoms(P(p)/fp)for p in ['trees/en','work/locale/ar-classical'])
 print(f,len(a),len(b));print([(x,y) for x,y in zip(a,b) if x!=y][:8])
 for ii,(x,y) in enumerate(zip(a,b,strict=True),1):
  out.append([str(fp),ii,*x,*y,int(x==y)])
with open('run/records/ar-classical/structure/current/SEQUENT_ARGUMENTS.tsv','w')as o:
 w=csv.writer(o,delimiter='\t');w.writerow('file ordinal en_command en_argument ar_command ar_argument equal'.split());w.writerows(out)
assert all(z[-1]for z in out)
