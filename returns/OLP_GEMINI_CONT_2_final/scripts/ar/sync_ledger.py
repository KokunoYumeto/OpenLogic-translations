# SPDX-License-Identifier: MIT
"""Locate the English evidence printed alongside each reverse edit."""
from sync_map import *
def quote(s):return json.dumps(s,ensure_ascii=False)
def unit(s):return re.sub(r'\s+',' ',s.strip())
def local(f,x,y):
 lines=readfile(EN/f).splitlines()
 return '\n'.join(lines[max(0,x-1):min(len(lines),y)])
def evidence(f,i,b,a,ln):
 start=ar2en(f,max(1,ln));end=ar2en(f,max(1,ln)+b.count('\n'))
 h=nearest(P,f,start)
 if h[0] <= end+6 and h[1]>=start-6:start=min(start,h[0]);end=max(end,h[1])
 # Include both adjacent anchors and the surrounding claim in the accepted text.
 left=max(1,start-4);right=min(len(readfile(EN/f).splitlines()),end+4)
 return left,right,local(f,left,right)
def change(f,ln,en,b,a,reason,hunk,case=None):
 if not case:
  case='missing or divergent passage' if re.search(r'[\u0600-\u06ff]',b+a) else ('formula differs' if any(t in b+a for t in ('$','\\[','\\fn','\\Inf','\\Deduce','\\land','\\lor','\\Sequent')) else 'missing or divergent passage')
 assert en.strip() and b!=a
 return dict(edition='ar',file=f,line=ln,english=quote(en),before=quote(b),after=quote(a),case=case,reason=reason,hunk=hunk)
def initial():
 result=[]
 for x in read(WORK/'fragments.tsv'):
  i,j,ln,m=[int(x[k]) for k in ('row','part','line','anchor')]
  f,b,a=x['file'],x['before'],x['after']
  left,right,en=evidence(f,i,b,a,m or ln)
  source=rows[i-1]['change_id']
  key='PROPAGATION '+str(i)+'.'+str(j)
  why=f'The original Arabic fragment of {source}, part {j}, restores the text at English lines {left}–{right}. The corresponding November replacement goes beyond the accepted passage.'
  if i>=1549:why=f'Undo dependent wrapping in {source}, part {j}, before restoring the preceding expression to the wording at English lines {left}–{right}.'
  result.append(change(f,ln,en,b,a,why,key))
 write(OUT/'REPAIR_A.tsv',result)
if __name__=='__main__':initial()
