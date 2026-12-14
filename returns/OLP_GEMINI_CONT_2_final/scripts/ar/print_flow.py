# SPDX-License-Identifier: MIT
"""Compare each job's last two real passes and preserve the measured differences, including any changes to page references."""
from edits import *
from pages import pdfpaths
import fitz
from itertools import zip_longest
def inspect(t):
 q,b,d=pdfpaths(t)
 record=json.loads((d/'NATIVE.json').read_text())
 n=record['passes']
 out=D/'toolchain/print'/t
 p=R/'records/superseded'/('ar-reprint'+str(n-1))/t/q.name
 assert n>=2 and record['sha256']==digest(q)
 assert digest(p)==read(p.parent/'PASS.tsv')[0]['sha256']
 def sha(b):return hashlib.sha256(b).hexdigest()
 aux=[x.with_suffix('.aux').read_bytes().splitlines() for x in (p,q)]
 lines=[]
 for i,(a,b)in enumerate(zip_longest(*aux,fillvalue=b''),1):
  if a!=b:lines.append([i,sha(a),sha(b),a.split(b'{',1)[0][:40].decode(errors='replace')])
 dump(out/'AUX_CHANGES.tsv','line earlier_sha256 final_sha256 command'.split(),lines)
 rows=[]
 with fitz.open(p)as a,fitz.open(q)as b:
  for i in range(max(len(a),len(b))):
   def extract(doc):
    if i>=len(doc):return '',[]
    pg=doc[i]
    actions=[(k['kind'],k['from'],k.get('page'),k.get('nameddest'),k.get('to'),k.get('uri')) for k in pg.get_links()]
    return sha(pg.read_contents()),actions
   hx,x=extract(a);hy,y=extract(b)
   rows.append([i+1,hx,hy,len(x),len(y),'yes' if x==y else 'no'])
 count=sum(r[1]!=r[2]for r in rows);changes=sum(r[-1]=='no'for r in rows)
 dump(out/'FLOW.tsv','page prior_stream_sha256 final_stream_sha256 prior_links final_links same_destinations'.split(),rows)
 stats=dict(target=t,prior_pass=n-1,final_pass=n,prior_sha256=digest(p),final_sha256=digest(q),prior_aux=digest(p.with_suffix('.aux')),final_aux=digest(q.with_suffix('.aux')),aux_lines=list(map(len,aux)),changed_lines=len(lines),pages=len(rows),different_page_streams=count,changed_links=changes)
 (out/'FLOW.json').write_text(json.dumps(stats,indent=2)+'\n')
 print(stats)
if __name__=='__main__':inspect(sys.argv[1])
