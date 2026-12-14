## Continuation · four releases

All four local release packages are complete. The publisher performs the live steps. The diagnostic and standalone PDFs accompany their build receipts for verification.

## Staged releases

| Edition | Release tag | Apply to base | Assets and SHA-256 | Carried edits | Page records |
|---|---|---|---|---:|---|
| Pashto | v1.2.0-olp-a699128f | `3d1bd1743d7792b0a07024a0092350c4db22f157` | 01-open-logic-ps-complete-a699128f.pdf · 5,611,787 bytes · `7b9ed3303fe6add113e613f9387f9600c4e99105133a5dd561fb144edc976569`<br>02-open-logic-ps-source-a699128f.zip · 55,649,162 bytes · `f01e9cf73514f5b94d06b94f28449601002d7d93e6c009e1aef98a1a930170fc`<br>SHA256SUMS.txt · 208 bytes · `e130c1213afb2ccefbf887ebfa4d31fcc7433cce631c19ae202164d468738b35` | 24 | basics 2/2<br>sets 9/9<br>complete 904/904<br>debug 829/829 |
| Modern Standard Arabic | ar-olp-0722-a699128f-20261213 | `3fb1de48cf722c742becf25e0cabfeaaa9b4644c` | 01-open-logic-ar-international-a699128f.pdf · 8,475,878 bytes · `cc2ede922a7a841646e26e7d6161393492923c042f96654cbedb0ec6266f28ed`<br>02-open-logic-ar-machrek-a699128f.pdf · 8,498,037 bytes · `77c57a73c38e2c9b1faa51e7a73064480e32a024e113c8a17d718f83117ae971`<br>03-open-logic-ar-repository-a699128f.zip · 156,645,926 bytes · `1527aee10506bf24ed01abeabff922320e7ac212de9e630a2aa3ecdb62361ca1`<br>SHA256SUMS.txt · 321 bytes · `1b2d1cccfbdbe7d9ffc921f18bf28f850658cd82f11b94fe1004845dcb730be0` | 13 | complete 765/765<br>complete_machrek 765/765<br>debug 698/698<br>sets 6/6<br>basics 1/1 |
| Persian | fa-ir-olp-0722-a699128f-20261213 | `345caf02a7da3a979298fa562dc992af15712a0d` | 01-open-logic-fa-complete-a699128f.pdf · 8,247,796 bytes · `15f82cbb40966802f9c72a40183ce68615cf00771b683e09052132e4b9daec8b`<br>02-open-logic-fa-repository-a699128f.zip · 6,008,780 bytes · `f9fa5af5d9e272cfa60889f602b5324225ed305159ad76c16b96171e32621d74`<br>SHA256SUMS.txt · 212 bytes · `f6277fd08c57630d2b3597721347d408380f82aee2b1a8f3ae27a54236cfeb14` | 1286 | complete 810/810<br>debug 733/733<br>sets 7/7<br>basics 1/1 |
| classical Arabic | ar-classical-olp-0722-a699128f-20261213 | `d2421c37658fb0e03a3a02b0ae146360d4702a16` | 00-open-logic-ar-classical-a699128f.pdf · 9,222,317 bytes · `13ee815392c1c22279d7e77aa1d4aa11980034256909804095b8bb7feab7158c`<br>01-open-logic-ar-classical-source-a699128f.zip · 5,140,856 bytes · `7f313dad06330757d699582da1907172562f66350c67939597477306758fde1c`<br>SHA256SUMS.txt · 219 bytes · `79f90845ad26ed70f17638f1c4ac240f539cee007f9a8c4c1158b4f0993d9340` | 1391 | complete 763/763<br>debug 698/698<br>sets 6/6<br>basics 1/1 |

Checkpoint 01 contained the Pashto package and the first Arabic reconstruction. The Arabic comparison and reader revisions followed. Individual operations and their UTC times are in records/RESOURCES.tsv. The procedure is in records/HOW_THE_RUN_WORKED.md.

## Earlier run, preserved below

# Open Logic · Checkpoint 09

1 of 5 packages staged. Marathi. Remaining editions include Pashto, Modern Standard Arabic, Persian, Classical Arabic.
Pashto is reopened for the direction of seven implications. The two new readers must pass the link, page and package checks. The Arabic proof builds are running.
Pashto has 916 of 1,746 current PDF page records. All 1,735 earlier book images were viewed. All four changed previews were inspected again.

## Hold the earlier Pashto stage

Use the Marathi package. Withhold the earlier Pashto PDF, archive and hub patch. A second inspection of the proof steps on complete pages 706 and 724 and diagnostic pages 678 and 694 found the premise and conclusion numbers in reverse order. The corrected readers must both be certified before the replacement release is staged. No publication or remote changes have been made here.

| Pashto job | Preview pages | Changed images inspected | Replacement PDF records | Verification |
| --- | ---: | --- | ---: | --- |
| complete | 905 | 706, 724 | 905 | The seven linked pairs passed the destination check. |
| debug | 830 | 678, 694 | 0 | The linked-file checks are in progress. |

The preview comparison found 1,731 identical page images and four changes. The 11 standalone pages retain their earlier files and observations. Neither standalone reads the two book drivers. See records/ps/arrow_input and the paired controls in records/superseded/ps-arrows. Both layout routes and a separate recovery test match the 4,452-path inventory. The new tree scan passed for 4,452 files and 155 nested members. The withdrawn dossier under records/superseded/ps-pairs describes the earlier stage only. Its asset hashes belong to checkpoint 08.

## Modern Standard Arabic

All 2,228 images in the second printing were inspected. The 85 reopened pages include 81 with reversed proof material and four more with the longtable conversion arrows. The earlier 90 flagged pages belong to the first printing. Separate observations and receipts for those two printings are in records/superseded/ar-initial and ar-tables. Neither set counts as the new production review.

The separate proof controls distinguish split sequents, multiple premises, the mixed assumption brackets, numbered implications, pending list numerals and permutation conversions. The corrected jobs use the style and Lua file in records/ar/PRINTING.tsv and scripts/ar/proof_run.sh. See BUILD_PROGRESS.tsv for the compiler snapshots. No final page records are claimed for these three jobs yet. The final linked readers require their own checks and new inspection for every earlier concern or changed image.

Work continues. Restore the Pashto package first, then finish the Arabic checks, credit sweep, full asset scan and rehearsal. Persian and Classical Arabic remain unopened.

| Edition | Tag | Base commit | Page views | Assets and release notes with SHA-256 |
|---|---|---|---:|---|
| Marathi | `complete-v2.0.0-olp-a699128f` | `fae02efb83a5543ef6c29d45ea88dfafb9750fc5` | 1,597 | `01-open-logic-mr-complete-a699128f.pdf` · 8,442,330 bytes · `322d3dd6bde830a0b56e0bad647a631b05217c6d44826238dcded6ab50f59074`<br>`02-open-logic-mr-source-a699128f.zip` · 124,643,187 bytes · `b0eb464f0c2e96a38cdda4998de1f826b5c17a3de8ab23db689e98273d7397ab`<br>`SHA256SUMS.txt` · 208 bytes · `753ed64048aea45012415391f3cd96009e0ddd78b32b82189ebbe333b8b7a2ba`<br>`RELEASE_NOTES.md` · 6,691 bytes · `a9d305768e34290d28da936c09f39bba47f5994b8fc7b140d9652d180f693679` |
