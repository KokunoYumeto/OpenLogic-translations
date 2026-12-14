# Pashto modal rule tables

At high magnification the tips of two diamond operators in the second row of the complete reader’s table 54.2 reached into the horizontal rule above them. Measuring the outlines in the embedded fonts located seven other such tips in two more tables. The same nine tips needed room in the diagnostic reader. Its different italic face also put eight lower strokes across a rule on page 579.

The repair in `scripts/ps/modal-clearance.tex` applies only to proofs in the tabular environments of three sections of the modal tableaux chapter. It takes one TeX point of vertical space from each side of the inference bar and adds that space to the corresponding outer edge of the proof box. The premise moves down and the conclusion moves up. The horizontal rules, the row heights, the labels and each formula’s reading order stay in place. The earlier propositional array in the same chapter is outside the hook.

## Before and after

The page numbers here are physical PDF pages. For each page, the smallest signed gap between the top of a sign and the underside of the horizontal rule is given in PDF points. A positive value means clear space. A negative value indicates overlap.

| Reader | Page | Source | Original upper gap | Corrected upper gap | Enlarged inspection |
| --- | ---: | --- | ---: | ---: | --- |
| Complete | 599 | `rules-for-K` | -0.23647 | 0.75952 | Both diamond tips are below the middle rule. The four signed formulas stand above their conditions. |
| Complete | 602 | `more-rules` | -0.23747 | 0.75952 | All five right-hand diamonds clear their row borders. The lower strokes in the first three pairs and the bottom pair now have at least 1.00108 points above the next rule. |
| Complete | 604 | `simple-S5` | -0.23647 | 0.75952 | The two lower premises fit between the divider and their proof bars, with the world indices in the original order. |
| Diagnostic | 575 | `rules-for-K` | -0.23647 | 0.75953 | The narrow italic signs and both diamond tips leave visible white space below the central divider. |
| Diagnostic | 579 | `more-rules` | -0.23747 | 0.75952 | The lower italic tails in rows 1, 2, 3 and 5 previously overlapped their rules by up to 0.23410 points. They now have at least 0.76190 points of clearance. |
| Diagnostic | 582 | `simple-S5` | -0.23647 | 0.75953 | In the indexed table the second pair of premises clears the horizontal divider. The conditions stay inside their lower cells. |

## Evidence

The isolated tests contain only the three tables with the complete reader’s preamble. Moving each complete proof down by two TeX points introduced bottom overlaps of almost two PDF points. The selected spacing repair retained both the top and bottom gaps. `trial/TRIALS.tsv` gives the three tests, including the rejected displacement. The layout coordinates of all twelve horizontal rules have the same digest in all three trials. The earlier reduced sample also puts one capital letter 0.00035 points into a rule because of position rounding. The full first prints had nine overlapping upper signs each, all diamonds.

For the two full readers, the names `before`, `after` and `final` distinguish the first unlinked rendering, the corrected rendering of the converged XDV, and the corrected linked PDF. The pre-link PDFs are in `records/superseded/ps/` and `records/superseded/ps/modal-view/`. The PDF identities and separate 280 dpi crops have SHA-256 entries in the image tables.

The sign probe walks every page and examines the contours of mathematical boxes, diamonds and blackboard-bold truth signs beside horizontal strokes longer than 48 PDF points. It records candidate upper gaps from 0.6 points of overlap to 3 points of separation. A separate probe records the lower italic tail in both proof columns of every row. All values come from embedded CFF outlines, actual font sizes, text origins and line widths. They measure symbol-to-rule clearance and do not substitute for the enlarged inspection.

The page comparisons match the original physical page numbers and their 72 dpi PNG digests against the two corrected books. In each book only the three table pages changed. The detailed comparison checks the original font, size, text color, character, glyph ID and horizontal origin of every glyph on those six pages. Each embedded program must also match after the six-character randomized CFF subset prefix is normalized. Raw font digests stay in the measurements. The vertical movement is confined to 36, 88 and 28 glyphs respectively per reader. The bounding rectangle of the RGB differences at 144 dpi lies within the corresponding table. The final control also checks every corrected preview image against the linked PDF.

## Replay

Run from the working directory containing `run`, `runtime` and the converged Pashto jobs. The trial reconstructs separate drivers in a temporary folder. For the original and corrected full readers use the retained pre-link copies. To produce a fresh corrected pre-link copy and its XDV receipt, run `python -B run/scripts/ps_complete_modal.py render complete` or the corresponding debug command before the preview checks. Fresh PDF timestamps and subset tags can change binary digests.

```sh
python -B run/scripts/ps_complete_modal_trial.py
for job in complete debug
do
  python -B run/scripts/ps_complete_modal.py before "$job"
  python -B run/scripts/ps_complete_modal.py after "$job"
  python -B run/scripts/ps_complete_modal_views.py "$job"
  python -B run/scripts/ps_complete_modal_delta.py after "$job"
  python -B run/scripts/ps_complete_modal.py final "$job"
  python -B run/scripts/ps_complete_modal_delta.py final "$job"
done
```

Code is MIT licensed. This record is CC BY 4.0. The printed passages retain the edition’s license and credits.
