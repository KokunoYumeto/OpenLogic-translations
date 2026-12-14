# SPDX-License-Identifier: MIT
"""Refresh passage locations in the integrated Pashto working tree. The English reading belongs to the pinned diff. The local testimony belongs to this edition."""
from edits import *
import pr_map as P
P.MR=root
base=P.OUT
sha=lambda t:hashlib.sha256(t.encode()).hexdigest()
def docs():
 facts={};scope={}
 for r in read(D/'hunks/PR_EARLY.tsv'):facts[r['id']]=r['reason']
 for f in base.glob('PR*_notes.txt'):
  for line in f.read_text().splitlines():
   n,msg=line.split(' ',1)
   facts[f.stem[2:5]+'-'+n.zfill(2)]=msg
 for f in base.glob('PR*.tsv'):
  for r in read(f):
   if r.get('ps_lines') and r.get('en_lines'):scope[r['id']]=r
   if 'id' in r:facts[r['id']]=r.get('observation') or r.get('reason')
 for num in (482,483,484):
  for r in read(R/f'records/proposals/PR{num}.tsv'):
   facts[r['id']]=r['reason']
 facts.update({'482-36':'The order comparison in the local midsequent proof counts the propositional inferences below each quantifier. The English spelling change has no separate counterpart.',
  '482-45':'The Pashto proof-search introduction retains the two semantic alternatives and the appeal to validity by induction. The English word-order slip changes neither.',
  '482-83':'Pashto retains the equality of the two sets of eigenvariables and the hypothesis on the term. The additional assertion about identifying variables was removed.',
  '484-49':'The displayed application ends its abstraction immediately before the last argument. The extra prose condition about capture is gone.',
  '484-51':r'The scope clause names \(N\). The following occurrence test names \(M\).',
  '484-54':'The first two numbered representatives are followed by او داسې نور outside the math delimiters. Those Pashto words express the printed continuation.'})
 patches=collections.defaultdict(list)
 for r in read(R/'REPAIR.tsv'):
  if r['edition']!='ps':continue
  for k in re.findall(r'(?<![0-9])4[78][0-9]-[0-9][0-9](?![0-9])',r['passage']):
   if k in P.H and P.H[k]['path']==r['file']:patches[k].append(r)
 decisions=[];spans=[];pending=[]
 for k,h in P.H.items():
  f=h['path'];e=P.read(P.EN,f);p=P.read(P.MR,f)
  a,b,i,j,mode=P.pos(h)
  if k in ['391-02','392-01']:
   assert not e and not p
   result='proposed file absent' if k=='391-02' else 'documentation pointer'
  else:
   assert e and p and a and i,(k,f)
   a=max(1,a-2);b=min(len(e),b+2);i=max(1,i-4);j=min(len(p),j+4)
   if k in scope:
    s=scope[k]
    assert s['file']==f
    aa,bb=map(int,s['en_lines'].split('-'))
    ii,jj=map(int,s['ps_lines'].split('-'))
    a=max(1,min(a,aa));b=min(len(e),max(b,bb))
    i=max(1,min(i,ii));j=min(len(p),max(j,jj))
   if k=='481-52':i=min(32,i);j=min(len(p),max(36,j))
   for patch in patches[k]:
    if len(patch['after'].strip())<6:continue
    doc='\n'.join(p)
    if doc.count(patch['after'])==1:
     first=1+doc[:doc.index(patch['after'])].count('\n')
     last=first+patch['after'].count('\n')
     i=min(first,i);j=min(len(p),max(j,last))
   if k=='482-57':j=max(108,j)
   if k=='482-58':i=min(130,i)
   if k=='471-05':j=min(len(p),j+16)
   result='accepted reading'
  en='\n'.join(e[a-1:b]);ps='\n'.join(p[i-1:j])
  spans.append([k,*[json.dumps(s,ensure_ascii=False)for s in [en,ps,h['old'],h['new']]]])
  if not facts.get(k):
   pending.append([k,f,a,b,i,j,mode]);continue
  msg=facts[k]
  if patches[k]:msg+=' Pashto edits '+', '.join(q['id'] for q in patches[k])+'.'
  assert 'Marathi' not in msg,(k,msg)
  decisions.append([k,f,f'{a}-{b}' if a else '',f'{i}-{j}' if i else '',mode,result,msg,sha(en),sha(ps)])
 assert len(decisions)+len(pending)==921
 dump(base/'OPEN_PR_PASSAGES_ps.tsv','hunk english pashto removed_in_proposal added_in_proposal'.split(),spans)
 dump(base/'OPEN_PR_HUNKS_ps.tsv','hunk file english_lines pashto_lines hunk_context result reason english_sha256 pashto_sha256'.split(),decisions)
 dump(base/'IN_REVIEW.tsv','hunk file en_first en_last ps_first ps_last match'.split(),pending)
 print(len(decisions),'located and reviewed',len(pending),'still under review',collections.Counter(r[0][:3]for r in pending))
if __name__=='__main__':docs()
