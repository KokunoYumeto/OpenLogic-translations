# SPDX-License-Identifier: MIT
from events import *
p=D/'ps'
l=R/'releases/ps'
def proofs(t):
 b=l/'builds'/t
 g=obj(b/'GATES.json')
 z=obj(b/'LINK_EVIDENCE.json')
 assert z['unresolved']==0 and z['equal_rgb_and_text'] and z['link_actions_preserved']
 k='releases/ps/builds/'+t+'/'
 add('links-'+t,'ps','links after conversion',t,k+'LINK_EVIDENCE.json '+sha(b/'LINK_EVIDENCE.json'),f"Before and after conversion of {t}, page appearance, text and actions agree. {z['original_links']} original link rectangles, {z['extra_links']} supplementary regions and zero unresolved ownerships.")
 x=obj(b/'FRAMES.json')
 assert not x['empty_segments']
 add('frames-'+t,'ps','frame segments',t,k+'FRAMES.json',f"All {x['frames']} full-width frame segments in {t} were checked. No isolated empty edge remains.")
 if t in ('debug','complete'):
  a=read(b/'ITEM_ARROWS.tsv')
  for i,r in enumerate(a,1):
   assert r['verdict']=='pass' and r['pdf_sha256']==g['pdf_sha256']
   add('order-'+t+str(i),'ps','source order and link destinations',t+' '+r['page'],k+'ITEM_ARROWS.tsv row '+str(i),f"Arrow at {r['arrow_x_pt']} pt on baseline {r['baseline_pt']} has {r['expected_left']} on the left and {r['expected_right']} on the right. The link destinations are physical pages {r['left_page']} and {r['right_page']}.")
  x=read(p/'arrow_input'/f'TABLES_{t}_updated.tsv')
  assert len(x)==(357 if t=='complete' else 221) and all(r['result']=='pass' for r in x)
  add('split-'+t,'ps','sequent direction and spacing',t,f'records/ps/arrow_input/TABLES_{t}_updated.tsv',f"All {len(x)} {t} split sequent lines put the arrow after the preceding edge and before the next formula where present. Empty right sides account for {sum(r['expected_first_code']=='empty' for r in x)} lines.")
  n=read(p/'views'/t/'first.tsv')
  keep=read(p/'views'/t/'identical.tsv')
  assert len(n)+len(keep)==g['pages']
  add('views-'+t,'ps','changed images and prior identities',t,f'records/ps/comparison/{t}.tsv, records/ps/{t}/EARLY_IDENTITY.tsv',f"Of {g['pages']} {t} images, {len(n)} required new observations. Each of {len(keep)} prior observations still applies at the identical physical page number at both 72 and 108 dpi.")
 q=p/'structure/qed'/t
 if (q/'QED_REVIEW.tsv').exists():
  marks=read(q/'QED.tsv');proofs=read(q/'QED_BINDINGS.tsv')
  assert len(proofs)==len(marks)
  flags=[r for r in marks if r['decision']!='left-clear']
  reviews=read(q/'QED_REVIEW.tsv')
  assert len(reviews)==len(flags)
  add('endings-'+t,'ps','proof endings',t,'records/ps/structure/qed/'+t+'/QED_BINDINGS.tsv',f"The {len(marks)} open squares in {t} correspond to {len(proofs)} proofs. The ink test referred {len(flags)} marks for direct inspection.")
  for a,r in zip(flags,reviews):
   assert r['page']==a['page'] and r['marker']==a['marker'] and r['verdict']=='pass'
   add(f"qed-{t}-{r['page']}-{r['marker']}",'ps','proof ending inspected',t+' page '+r['page']+' mark '+r['marker'],'records/ps/structure/qed/'+t+'/QED_REVIEW.tsv',r['observations'],kind=review)
if __name__=='__main__':
 add('five-arrows','ps','enlarged implication review','complete 705','records/ps/complete/implications-705.png and IMPLICATIONS.tsv',r'The first pair begins \( (1)\Rightarrow(2) \). The next three pairs use consecutive labels, and \( (5)\Rightarrow(1) \) closes the cycle immediately above the heading.',kind=review)
 add('two-arrows','ps','enlarged implication review','complete 723','records/ps/complete/implications-723.png and IMPLICATIONS.tsv',r'The proof begins \( (1)\Rightarrow(2) \), and the reverse direction below begins \( (2)\Rightarrow(1) \). Both arrowheads face right between the correct numbers.',kind=review)
 for t in sys.argv[1:]:proofs(t)
