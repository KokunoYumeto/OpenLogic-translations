# SPDX-License-Identifier: MIT
"""Replay and emit line-anchored Pashto edits against the first sync batch."""
from st_repair import *
from sync_apply import apply
def emit():
 dst=B/'candidate'
 shutil.copytree(B/'content',dst/'content',dirs_exist_ok=True)
 shutil.copy(B/'COVERAGE.json',dst/'COVERAGE.json')
 by=collections.defaultdict(list);rows=[]
 assert len(set(q['reason'] for q in edits))==len(edits)
 for i,r in enumerate(edits,1):by[r['file']].append((i,r))
 for file,items in by.items():
  t=pick(file)[2];limit=len(t)
  for i,r in sorted(items,key=lambda z:-z[1]['start']):
   a,b=r['start'],r['end'];u,v=a,b
   assert 0<=a<b<=limit and t[a:b]==r['before'],(file,i,a,b,limit)
   while t.count(t[u:v])!=1:
    u=t.rfind('\n',0,max(0,u-1))+1
    end=t.find('\n',v+1)
    v=end if end!=-1 else len(t)
   before=t[u:v];after=t[u:a]+r['after']+t[b:v]
   rows.append(['ps',file,1+t[:u].count('\n'),*[json.dumps(x,ensure_ascii=False) for x in [r['english'],before,after]],r['case'],r['reason'],f"structure-{i:04} EN {r['en_start']}-{r['en_end']}"])
   t=t[:a]+r['after']+t[b:];limit=a
 (R/'CANDIDATES.json').write_text(json.dumps(edits,ensure_ascii=False,indent=1)+'\n')
 write(R/'REPAIR.tsv','edition file line english before after case reason hunk',rows)
 write(R/'INTERPRETATIONS.tsv','file test reason',[(f,k,v)for (f,k),v in remarks.items()])
 apply(dst,R/'REPAIR.tsv')
if __name__=='__main__':emit()
