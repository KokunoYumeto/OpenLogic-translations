# SPDX-License-Identifier: MIT
"""Trace each missing proof end through re-pagination using the published PDF's own proof destinations."""
from checks import *
import fitz,re
q=D/'superseded/ar-classical-mark'
out=d/'structure/reinspection'
proof_locations={85:115,94:118,95:118,96:119,105:125,116:128,120:131,183:216,192:219,193:219,194:220,196:221,206:230,519:493}
def ends(t,pdf,root):
 anchors=pdf.resolve_names()
 marks=read(root/'QED.tsv')
 starts=read(root/'QED_BINDINGS.tsv')
 events=[]
 for i,e in enumerate(starts,1):
  a=anchors[e['anchor']]
  p=int(e['physical_start'])
  assert a['page']==p-1 and i==int(e['proof'])
  events.append((p,pdf[p-1].rect.height-a['to'][1],i))
 for r in marks:events.append((int(r['page']),float(r['y0_pt']),0))
 seq=sorted(events)
 gaps=[]
 for (p,y,i),(m,z,j) in zip(seq,seq[1:]):
  if i and j:gaps.append(i)
  if i==j==0:raise ValueError((t,p,y,z))
 assert seq[0][-1]==1 and seq[-1][-1]==0
 assert len(starts)-len(marks)==len(gaps)
 return gaps,starts,sorted(marks,key=lambda r:(int(r['page']),float(r['y0_pt'])))
def prior(t):
 p=q/t
 f=next(p.glob('*.pdf'))
 assert sha(f)==obj(p/'PROOF.json')['pdf_sha256']
 with fitz.open(f)as pdf:
  gaps,starts,marks=ends(t,pdf,p/'reader/marks')
 assert gaps==[i for i in proof_locations if t=='complete'or i!=519]
 print(t,'missing end ordinals',gaps)
 return gaps,starts
def review(t):
 gaps,starts=prior(t)
 folder=l/'builds'/t
 z=obj(folder/'READER_CHECKS.json');f=folder/z['pdf']
 h=sha(f);assert h==z['pdf_sha256']
 report=read(l/f'PAGE_RECORDS_{t}.tsv')
 assert len(report)==z['pages'] and all(x['verdict']=='pass' and x['pdf_sha256']==h for x in report)
 with fitz.open(f)as pdf:
  miss,current,marks=ends(t,pdf,d/'structure/qed'/t)
  assert not miss and len(starts)==len(current)==len(marks)
  ids=[int(v)for v in re.findall(r'OLP-AC-PROOF-END=(\d+)',f.with_suffix('.log').read_text())]
  assert ids==gaps,(ids,gaps)
  data=[]
  for i in gaps:
   a,b,m=starts[i-1],current[i-1],marks[i-1]
   assert a['anchor']==b['anchor'] and m['page']==b['physical_end'] and m['marker']==b['page_marker']
   j=int(m['page']);r=report[j-1]
   assert int(r['page'])==j and r['image_sha256']==sha(folder/'view'/f'{j:04d}.png')
   data.append([i,a['anchor'],a['physical_start'],b['physical_start'],j,m['marker'],m['x0_pt'],m['y0_pt'],r['image_sha256'],r['observations']])
  write(out/(t+'-ends.tsv'),'proof anchor trial_start reprint_start reprint_end marker left_pt top_pt image_sha256 page_observation',data)
  for i,anchor,p,start,j,n,x,y,image,obs in data:
   log(f'close-{t}-ending-{i}','missing square restored',f.name+' p. '+str(j),f'records/ar-classical/structure/reinspection/{t}-ends.tsv, {anchor}, image '+image,f'Proof {i} started on trial page {p} with no closing square. In the reprint it starts on page {start} and closes with mark {n} at ({x}, {y}) pt on page {j}. The next proof starts after this mark. '+obs,kind=carry)
  old,=[r for r in read(q/t/'reader/rel/PAIRS.tsv')if r['verdict']!='pass']
  fresh=read(d/'structure/relations'/t/'PAIRS.tsv')[int(old['index'])-1]
  assert fresh['index']==old['index']and fresh['relation_code']==old['relation_code']=='U+22A8'
  assert fresh['verdict']=='pass'and fresh['witness_y_pt']and fresh['witness_x_pt']
  j=int(fresh['page'])
  log(f'close-{t}-boxed','boxed entailment repaired',f.name+' p. '+str(j),f"records/ar-classical/structure/relations/{t}/PAIRS.tsv row {fresh['index']}, page image "+report[j-1]['image_sha256'],f"Trial page {old['page']} had no ink shared between the stroke and tack. The reprinted sign on page {j} shares ink at ({fresh['witness_x_pt']}, {fresh['witness_y_pt']}) pt. "+report[j-1]['observations'],kind=carry)
  if t=='complete':citations(pdf,report,f)
def citations(pdf,report,f):
 names=pdf.resolve_names()
 data=[]
 for start,dest,previous in [('Frege1884','Frege1953',759),('Peter1951','Peter1967',761)]:
  a=names['cite.'+start];b=names['cite.'+dest]
  page=pdf[a['page']];j=a['page']+1
  body=' '.join(page.get_text().split())
  x=re.search('(?i)translation in [^?]{0,35}?'+dest[-4:],body)
  assert x,(start,body[-350:])
  links=[(r['xref'],r.get('page')) for r in page.get_links() if 'cite.'+dest in pdf.xref_object(r['xref'])]
  assert links,(start,dest,j)
  data.append([start,dest,previous,j,b['page']+1,x[0],','.join(str(r[0])for r in links),report[j-1]['image_sha256']])
 write(out/'citations.tsv','source_entry cited_edition trial_page physical_page target_page text linked_objects image_sha256',data)
 for a,b,before,j,p,words,links,im in data:
  log('cite-'+a,'resolved translation reference',f.name+' p. '+str(j),'records/ar-classical/structure/reinspection/citations.tsv, image '+im,f'Trial page {before} had a question mark at {a}. The final reference reads “{words}” and link object {links} resolves to {b} on page {p}. '+report[j-1]['observations'],kind=carry)
if __name__=='__main__':
 out.mkdir(exist_ok=True)
 if 'prior' in sys.argv:
  for t in ['complete','debug']:prior(t)
 else:
  for t in sys.argv[1:]:review(t)
