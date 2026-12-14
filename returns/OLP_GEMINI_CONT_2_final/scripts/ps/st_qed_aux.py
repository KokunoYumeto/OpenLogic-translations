# SPDX-License-Identifier: MIT
"""Compare each left-hand proof ending with its proof sequence from the same build."""
from pathlib import Path as P
from pages import pdfpaths
from st_qed import digest
import csv,re,sys,json
def starts(p):
 text=p.read_text()
 starts=[]
 offset=0
 for line in text.splitlines():
  m=re.match(r'\\HyPL@Entry\{(\d+)<</S/D>>\}',line)
  if m:offset=int(m[1])
  if r'\contentsline {proof}' in line:
   m=re.search(r'\}\{(\d+)\}\{\}\}\{(\d+)\}\{(proof\.\d+)\}',line)
   assert m and int(m[1])==len(starts)+1,line
   starts.append([int(m[1]),int(m[2]),offset+int(m[2]),m[3]])
 return starts
def check(t,loc=P('run/records/ps/structure/qed')):
 p,b,stage=pdfpaths(t)
 f=p.with_suffix('.aux')
 entries=starts(f)
 d=loc/t
 info=json.loads((d/'QED.json').read_text())
 assert digest(stage/p.name)==digest(p)==info['pdf_sha256']
 with (d/'QED.tsv').open() as fh:marks=list(csv.DictReader(fh,delimiter='\t'))
 exact=len(entries)==len(marks)==info['located']
 print(t,'proof starts',len(entries),'squares',len(marks))
 if not exact:return
 marks.sort(key=lambda z:(int(z['page']),float(z['y0_pt'])))
 flags=[]
 with (d/'QED_BINDINGS.tsv').open('w') as fh:
  w=csv.writer(fh,delimiter='\t',lineterminator='\n')
  w.writerow('proof printed_start physical_start anchor physical_end page_marker next_proof_or_last_page start_end_order'.split())
  for j,(e,m) in enumerate(zip(entries,marks)):
   k=int(m['page'])
   end=entries[j+1][2] if j+1<len(entries)else info['pages']
   match='within' if e[2]<=k<=end else 'inspect'
   if match=='inspect':flags.append([e[0],e[2],k,end])
   w.writerow([*e,k,m['marker'],end,match])
 print(t,'page range flags',len(flags),flags[:20])
 info.update(aux_sha256=digest(f),numbered_proofs=len(entries),equal_counts=exact,proof_page_flags=flags)
 (d/'QED.json').write_text(json.dumps(info,ensure_ascii=False,indent=2)+'\n')
if __name__=='__main__':
 for t in sys.argv[1:]:check(t)
