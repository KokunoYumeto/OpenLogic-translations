# Classical Arabic proposed corrections

## What the register counts

The release register identifies 1,391 retained edits in 404 Classical Arabic files. Of these, 1,220 cite open pull requests and 171 cite errata directly. The file count uses distinct paths with at least one retained edit in CARRIED_EDITS.tsv. A single pull-request change can touch several passages. The separate rows for those passages preserve their own wording. A single passage can also correspond to several reports of the same problem. When the reports overlap, the register identifies a supporting proposal and the comparison tables retain the other attributions. The Arabic location is one-based. English and Arabic quotations come from the indicated final lines, including TeX source, with line breaks normalized to LF. Some surrounding material is included to balance delimiters or identify what a change replaces. Recorded source corrections include inactive TeX alternatives and comments where these implement a proposed source edit.

The comparison uses the 13 December replacement diffs for the fifteen open pull requests, the accepted English at a699128f and the actual Classical Arabic text. There are 915 diff hunks. The changed-side shorthand in each Review file identifies the hunk within its pull request in patch order. E numbers identify data rows in the 1,297-row errata list, starting with 1 after the header. The register uses the actual source ID of a direct erratum. The four additional rulings in message 002 are indexed in REVIEW_002.tsv. All four have a counterpart in this edition.

## How to check the evidence

- COMPARISON_INPUTS.tsv identifies the supplied records and replacement patches. OPEN_HUNK_LOCATORS.tsv, ERRATUM_LOCATORS.tsv, DRAFT_LOCATORS.tsv and FORMULA_LEADS.tsv give candidate locations. Alignment uses shared math, references and structural markup after undoing identifier and numeral wrappers for comparison. The patches have 51 old-side contexts that differ from the accepted tree. Their quoted context is located again where possible.
- Review_470.txt through Review_484.txt and Review_E.txt contain the line decisions and reasons. Each line gives the local hunk or erratum number, the English and Arabic source spans and the reason. A pair of dashes records an absent change or one covered at another key. These readings take precedence over a proposed search interval.
- PROPOSAL_DECISIONS.tsv includes negative comparisons and identifies the final quoted ranges for positive ones. CARRIED_EDITS.tsv records the register row, source file, English and Arabic line numbers, proposal, passage digests and specific reason. The row number counts data records in the TSV, which can contain embedded line breaks. Repeated conditions, multiple witnesses and table entries may share some context.
- ERRATA_REVIEW.tsv connects the supplied PR index with the passages compared. An index match indicates a place to check. It does not imply that every clause of every alternative erratum was adopted. The reasons and final passages identify the actual scope. For instance, the cardinal comparison in wellorderingproblem retains the accepted strict sign while the codomain follows erratum 1128. The zero-dice basis in erratum 572 coexists with the restored one-die case. The chain construction in first-order-definability uses the default of two and arbitrary remaining domain values in erratum 740, BN-SRC-345. The multiple-succedent caption and its distinct table label are entered separately at 482-92.
- DRAFT_REVIEW.tsv and PRIOR_REVIEW.tsv trace the 1,139 draft claims and 603 inherited register rows. A historical extract can be a fragment, an environment opener or a comment. The locator score measures English source overlap only. The Hilbert curve and Newman lemma claims were re-anchored explicitly. Prior rows 234 and 276 required separate checking because their original attributions do not cover the altered passages.
- SYNC_REVIEW.tsv carries forward 121 upstream and 1,444 correction leads from the 30 November record on main. The existing English line index is joined by change ID and path. Each candidate window, token comparison and repair lookup uses the Classical source. The two token coverage columns are search aids, with blanks for no recognized tokens. Former dispositions are historical. A key beside a window can cover a neighbouring edit. Its register row and reason determine what is actually carried. The structural comparison and the release repair ledger independently check the changes outside those passages.
- SYNC_ERRATA.tsv indexes the ten earlier observations and the six entries in the corresponding carried list. In particular, the old Gentzen arrest-date observation EN-006 now agrees with the accepted English on 7 May 1945. It requires no carried row.

## Specific location checks

In 470-06 the earlier continuity argument supplements the later geometric explanation. In 474-71 the freshening explanation precedes the display. The notation at 481-51 defines the four-connective language used in other parts of that same pull request. The explanation at 482-28 follows the diagram. Erratum 1167 is raised by the operations used in checking-details and is implemented at the construction of cuts in cuts.tex.

The review of the older records identified unlisted restrictions, added proof material and missing qualifications. The repair entries with names beginning ac-next-ddq, ac-next-typing, ac-next-cauchy and ac-next-sort restore the accepted passages while retaining the recorded support arguments. The final structural review also removed unlisted conditions on the modal filtration and the entailment corollary, restored the explicit premise in the modal discussion and the distinction between entailment and the example of a sequent proof, and restored the explanation of strong normalization. The register uses the repaired text and its final line numbers.

## Reproduction

From the restored comparison workspace run these commands in order.

```sh
python -B run/scripts/ac_proposals_audit.py
python -B run/scripts/ac_proposals_leads.py
python -B run/scripts/ac_proposals.py --inspect
python -B run/scripts/ac_proposals.py --build
python -B run/scripts/ac_proposals.py --verify
```

The inspection reports unusually distant anchors for review. The build derives the register and cross-references from the decisions. Verification rereads both source passages, checks their digests and reconstructs all four register fields and the supporting tables. The independent comparison of labels, references, mathematics and structural flags is recorded with the edition's structural evidence.

CC BY 4.0
