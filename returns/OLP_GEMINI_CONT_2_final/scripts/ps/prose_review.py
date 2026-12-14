# SPDX-License-Identifier: MIT
"""Account for every high-disparity prose span, in original file coordinates, once."""
from edits import *
p=D/'prose'
def compile_review():
 table=list(csv.reader((p/'ST_FOCUSED.tsv').open(),delimiter='\t'))
 assert len(table)==302
 notes={}
 for name in ('REVIEW_ST','PR_REVIEW','REVIEW_EH'):
  for r in read(p/(name+'.tsv')):
   i=int(r['span']);z=table[i-1]
   assert i not in notes and [r[k] for k in ['file','en_start','en_end','ps_start','ps_end']]==z[2:7],(i,z[:7],r)
   notes[i]=[name,r.get('decision',r.get('disposition')),r['reason']]
 extra=read(p/'REVIEW_SET.tsv')
 indexes=[i for i,z in enumerate(table,1) if z[2].split('/')[1] in ('second-order-logic','set-theory')]
 assert len(indexes)==102
 for i,r in zip(indexes,extra[:len(indexes)],strict=True):
  z=table[i-1]
  assert r['file']==z[2] and r['english_lines']=='-'.join(z[3:5]) and r['original_pashto_lines']=='-'.join(z[5:7])
  assert i not in notes
  notes[i]=['REVIEW_SET',r['action'],r['reason']]
 assert len(notes)==len(set(n[-1] for n in notes.values()))==302
 out=[]
 for i,z in enumerate(table,1):
  f=z[2]
  out.append([i,f,'-'.join(z[3:5]),'-'.join(z[5:7]),z[0],*notes[i],digest(EN/f),digest(root/f)])
 dump(p/'FOCUSED_DECISIONS.tsv','span file english_lines before_pashto_lines score review action reason english_sha256 current_pashto_sha256'.split(),out)
 print(collections.Counter(r[6] for r in out))
if __name__=='__main__':compile_review()
