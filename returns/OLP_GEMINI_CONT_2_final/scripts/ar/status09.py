# SPDX-License-Identifier: MIT
"""Pashto direction correction takes precedence over further Arabic release work."""
from edits import *
from release_index import index
from datetime import datetime,timezone
def status():
 assert not (R/'releases/ps/RELEASE_DOSSIER.md').exists()
 standalones=sum(len(read(R/'releases/ps'/('PAGE_RECORDS_'+t+'.tsv')))for t in ('sets','basics'))
 assert standalones==11
 held=R/'records/superseded'
 prior=bad=0;table=[];accepted=0
 for t in ['complete','complete_machrek','debug']:
  records=read(held/'ar-tables'/('PAGE_RECORDS_'+t+'.tsv'))
  prior+=len(records);bad+=sum(a['verdict']!='pass'for a in records)
 assert prior==2228 and bad==85
 for t in ['complete','debug']:
  d=R/'releases/ps/builds'/t
  v=read(d/'PLAIN_RENDER.tsv');new=read(R/'records/ps/arrow_input'/(t+'_PREVIEW.tsv'))
  assert len(new)==2 and len(v)==(905 if t=='complete' else 830)
  assert all(i['image_sha256']==v[int(i['page'])-1]['image_sha256'] for i in new)
  f=R/'releases/ps'/('PAGE_RECORDS_'+t+'.tsv')
  ready=len(read(f))if f.exists()else 0
  accepted+=ready
  if (d/'ITEM_ARROWS.tsv').exists():state='The seven linked pairs passed the destination check.'
  elif (d/'GATES.json').exists():state='The linked file exists. Secondary checks continue.'
  else:state='The linked-file checks are in progress.'
  table.append(f"| {t} | {len(v)} | "+', '.join(x['page']for x in new)+f" | {ready} | {state} |")
 first='Pashto is reopened for the direction of seven implications. The two new readers must pass the link, page and package checks. The Arabic proof builds are running.'
 views=f'Pashto has {standalones+accepted:,} of 1,746 current PDF page records. All 1,735 earlier book images were viewed. All four changed previews were inspected again.'
 text="""
## Hold the earlier Pashto stage

Use the Marathi package. Withhold the earlier Pashto PDF, archive and hub patch. A second inspection of the proof steps on complete pages 706 and 724 and diagnostic pages 678 and 694 found the premise and conclusion numbers in reverse order. The corrected readers must both be certified before the replacement release is staged. No publication or remote changes have been made here.

| Pashto job | Preview pages | Changed images inspected | Replacement PDF records | Verification |
| --- | ---: | --- | ---: | --- |
"""+'\n'.join(table)+"""

The preview comparison found 1,731 identical page images and four changes. The 11 standalone pages retain their earlier files and observations. Neither standalone reads the two book drivers. See records/ps/arrow_input and the paired controls in records/superseded/ps-arrows. Both layout routes and a separate recovery test match the 4,452-path inventory. The new tree scan passed for 4,452 files and 155 nested members. The withdrawn dossier under records/superseded/ps-pairs describes the earlier stage only. Its asset hashes belong to checkpoint 08.

## Modern Standard Arabic

All 2,228 images in the second printing were inspected. The 85 reopened pages include 81 with reversed proof material and four more with the longtable conversion arrows. The earlier 90 flagged pages belong to the first printing. Separate observations and receipts for those two printings are in records/superseded/ar-initial and ar-tables. Neither set counts as the new production review.

The separate proof controls distinguish split sequents, multiple premises, the mixed assumption brackets, numbered implications, pending list numerals and permutation conversions. The corrected jobs use the style and Lua file in records/ar/PRINTING.tsv and scripts/ar/proof_run.sh. See BUILD_PROGRESS.tsv for the compiler snapshots. No final page records are claimed for these three jobs yet. The final linked readers require their own checks and new inspection for every earlier concern or changed image.

Work continues. Restore the Pashto package first, then finish the Arabic checks, credit sweep, full asset scan and rehearsal. Persian and Classical Arabic remain unopened.
"""
 index(9,first,views,text)
 note=r"""# Checkpoint 09 · Work continues

No incoming telegram was present. The previous checkpoint was saved in 15 parts. **Withhold Pashto from earlier checkpoints.** Marathi remains staged.

**Pashto items 2, 3 and 7.** The previous package passed the original link and glyph checks but reversed two groups of proof steps. Five implications about ordinal addition must run from \((1)\) through \((5)\) and back to \((1)\). The equivalence in the Hartogs section must begin with \((1)\Rightarrow(2)\). Check each parenthesis and digit against its link and the physical left and right sides against the source. Both controls fail all seven. Both corrected trials pass, and the two full print previews change only the four observed pages. The two drivers alone receive the typesetting hook. The independent side check on 357 and 221 split proof lines in Pashto finds no additional reversal. Both migration routes still agree. In the new complete reader all 905 images reproduce the preview. All 14 item destinations and 3,122 link areas pass. The diagnostic links and new local stage remain pending.

**Modern Standard Arabic items 2 and 3.** The diagnostic contents now correctly show the bibliography on folio 692. We completed the second inspection of 2,228 images, then reopened 85 pages. Valid target names and unchanged symbols did not establish their order. In each complete profile 431 mathematical continuations precede the sequent arrow. In the diagnostic reader the count is 300. Each profile also has 18 swapped premise groups and the seven numbered implications just described, on pages 599 and 614 or diagnostic pages 571 and 585. The page-by-page source comparisons and positions are in records/superseded/ar-fcenter/impact. The previous Arabic readers cannot ship.

A direct direction change reversed an assumption delimiter. The Babel-aware proof scope preserves it. In the next test that scope pulled two pending list numbers into the rules at physical page 638 or diagnostic 603. Start their list labels in the original direction. In table 76.1, three long conversion arrows still appeared to the left of the source proofs on page 672 or diagnostic 639 and 640. The corrected table scope moves each to the right. The other 13 arrows in these reductions already had the intended direction. The revised isolated tests pass for all three profiles. Logged cancellations in the two intermediate series were deliberate. New builds are running.

No further source or decision is needed from the maintainers. Work continues on the affected readers before the last two editions.
"""
 (R/'OLP_GEMINI_CONT_checkpoint_09_out.md').write_text(note)
if __name__=='__main__':status()
