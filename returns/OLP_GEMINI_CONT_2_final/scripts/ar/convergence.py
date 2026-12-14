# SPDX-License-Identifier: MIT
"""Check all diagnostic placement rows, rendered instruction streams and hyperlink actions across the two last native passes."""
from edits import *
from pages import pdfpaths
import fitz
def check():
 q,_,d=pdfpaths('debug');p=R/'records/superseded/ar-pass4/debug'/q.name
 assert digest(p.with_suffix('.aux'))==digest(q.with_suffix('.aux'))
 n=json.loads((d/'NATIVE.json').read_text())
 assert digest(q)==n['sha256'] and n['passes']==5 and digest(p)==read(p.parent/'PASS.tsv')[0]['sha256']
 rows=[]
 with fitz.open(p) as a,fitz.open(q) as b:
  for u,v in zip(a,b,strict=True):
   h=lambda y:hashlib.sha256(y.read_contents()).hexdigest()
   def dest(pg):return [(k['kind'],k['from'],k.get('page'),k.get('to'),k.get('uri'))for k in pg.get_links()]
   x,y=dest(u),dest(v)
   rows.append([u.number+1,h(u),h(v),len(x),len(y),'yes' if x==y else 'no'])
 count=sum(r[1]!=r[2] for r in rows)
 changes=sum(r[-1]=='no' for r in rows)
 print('content differences',count,'link differences',changes)
 dump(D/'toolchain/DIAGNOSTIC_FLOW.tsv','page fourth_stream_sha256 fifth_stream_sha256 fourth_links fifth_links same_destinations'.split(),rows)
 (D/'toolchain/DIAGNOSTIC_FLOW.json').write_text(json.dumps(dict(pages=len(rows),pass4=digest(p),pass5=digest(q),identical_aux=digest(q.with_suffix('.aux')),aux_lines=len(q.with_suffix('.aux').read_bytes().splitlines()),different_page_streams=count,changed_links=changes),indent=2)+'\n')
if __name__=='__main__':check()
