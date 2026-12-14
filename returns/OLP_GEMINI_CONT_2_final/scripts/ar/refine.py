# SPDX-License-Identifier: MIT
"""Attach detailed direction and outline findings to the specific initial pages, preserving the existing observations."""
from edits import *
L=R/'releases/ar'
def refine(t):
 notes=collections.defaultdict(list)
 version=dict(complete='International',complete_machrek='Machrek',debug='Diagnostic')[t]
 names=collections.defaultdict(list)
 for r in read(D/'structure/latin_order/before'/f'{t}.tsv'):
  if 'reverse' in r['features']:names[int(r['physical_page'])].append(r)
 assert sum(map(len,names.values()))==30
 for i,rows in names.items():
  words=collections.Counter(x['word_in_x_order'] for x in rows)
  if len(words)==2:
   v='The birth name and university are split at two font changes below the Péter photograph. Their faulty visual sequences are '+', '.join(words)+'.'
  else:
   assert set(words)=={'ukasiewiczŁ'}
   x=rows[0]
   v=f"At height {x['baseline_pt']} pt the first visible run begins with u at {x['left_pt']} pt and puts Ł at the far end. The reading order scan found {len(rows)} such occurrence"+('s' if len(rows)>1 else '')+' here.'
  notes[i].append(v)
 shapes=read(D/'links/figures/before'/t/'MEASURE.tsv')
 assert len(shapes)==11
 for r in shapes:
  assert r['status']=='finding'
  i=int(r['page'])
  what={'main operator':'The lower loop in the operator heading reaches the rule.',
        'two nested domains':'The straight portion above both nested domains meets the dot pairs in the preceding line.',
        'first frame heading':'The first frame table leaves no practical clearance below the heading.',
        'second frame heading':'The second frame comparison has the same narrow separation on its own header line.',
        'frame completeness':'The lowest dots above the rule in the frame completeness table almost coincide with the stroke.',
        'temporal heading':'In the temporal table the header dots sit almost flush with the first rule.',
        'epistemic heading':'The knowledge table needs more space below the title row.',
        'positive introspection':'The positive introspection label nearly touches its baseline rule.',
        'negative introspection':'The negative introspection dots are level with the lowest rule.',
        'logic and program':'The program column heading extends into the first separator.',
        'empty type':'The last type label has insufficient clearance below its dots.'}[r['location']]
  notes[i].append(what+f" Measured gap {r['upper_gap']} PDF pt at drawing {r['drawing']}.")
 more=D/'INITIAL_DIRECTION.tsv'
 if more.exists():
  for r in read(more):
   if r['target']==t:notes[int(r['page'])].append(r['observations'])
 pages=set()
 for f in sorted((D/'views'/t).glob('*.tsv')):
  a=read(f)
  for r in a:
   i=int(r['page'])
   if i not in notes:continue
   pages.add(i)
   for z in notes[i]:
    if z not in r['observations']:r['observations']+=' '+z
   r['verdict']='fail' if i in names or (t!='debug' and (i==503 or (i==504 and t=='complete_machrek'))) or any('revers' in z for z in notes[i]) else 'finding'
  dump(f,list(a[0]),[list(x.values())for x in a])
 assert pages==set(notes)
 print(version,len(pages),sorted(pages))
if __name__=='__main__':
 for t in ('complete','complete_machrek','debug'):refine(t)
