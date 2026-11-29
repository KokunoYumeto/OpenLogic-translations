# English errata harvest (29 November 2026)

Every record of errors in the English Open Logic Text that the translations left — notes of their translators,
reviewers and managers in 1,665 files (Dutch, Interslavic, Persian and Inter-Farsi, Turkish, Indonesian, Hindi, Arabic,
Javanese, Tamil, Pashto, Telugu, Bengali, Marathi, Gujarati, Punjabi; the manager's ledger and intake; this hub's
evidence; the lists of the 28 November revisions) — was classified against the English at upstream commit
`2e19d0957dca5effe1e739efb13018573bbc41ce`: 47,573 entries, 2,817 distinct issues.

| Class | Issues | Meaning |
|---|---:|---|
| new | 1,265 | an error still in the English at 2e19d095 and not on the French branch: corrected in the patches |
| on-french-branch | 258 | already corrected on the branch by the French review |
| in-open-pr-444 | 1 | in the open upstream pull request #444 |
| fixed-upstream | 100 | already corrected upstream by 2e19d095 |
| deliberate | 104 | a deliberate choice or abbreviation of the text |
| not-an-error | 1,089 | not an error, with the reason |

The 1,265 errors still in the English are corrected in 80 patches, one per chapter (two chapter groups joined where
one correction spans them), each checked by the Open Logic patch checker (two warnings were false positives:
`\substack` comes from amsmath and `\sup` is standard LaTeX). They are committed in book order on the branch
[`translation-findings-harvest-20261129`](https://github.com/KokunoYumeto/OpenLogic/tree/translation-findings-harvest-20261129)
of KokunoYumeto/OpenLogic, on top of the 67 corrections of the French review (branch `translation-findings-fr-20261127`):
[the 80 commits](https://github.com/KokunoYumeto/OpenLogic/compare/5985442...bbdc723), each listing its issues.

Build check (`open-logic-complete.tex`, latexmk with pdfLaTeX, MiKTeX), before and after the 80 commits:
1,123 and 1,137 pages; errors 0 and 0; undefined references 0 and
0; overfull boxes 437 and 455 (over 2 pt: 360 and 374). Some of
the corrections rewrite proofs and definitions at length, and their new formulas are set wider than the page in about
forty places (the widest 196 pt, in the parameterization of Hilbert's curve). The new ones of 10 pt and more were fixed
before the corrections went upstream (seven commits, one per part); three lines the book already had stay
wider than before (12.3, 12.3 and 40.0 pt, named in their pull requests). After them: 1,137 pages, no errors or undefined references; 440 overfull boxes against 466 on upstream master (359 against 390 over 2 pt), the widest the 77.5 pt line master has in identity.tex.

## Upstream

On 29 November 2026 the 154 commits (the French review, the harvest and the line breaks) went to OpenLogicProject/OpenLogic as ten pull requests, one per part of the book: [#451](https://github.com/OpenLogicProject/OpenLogic/pull/451), [#452](https://github.com/OpenLogicProject/OpenLogic/pull/452), [#453](https://github.com/OpenLogicProject/OpenLogic/pull/453), [#454](https://github.com/OpenLogicProject/OpenLogic/pull/454), [#455](https://github.com/OpenLogicProject/OpenLogic/pull/455), [#456](https://github.com/OpenLogicProject/OpenLogic/pull/456), [#457](https://github.com/OpenLogicProject/OpenLogic/pull/457), [#458](https://github.com/OpenLogicProject/OpenLogic/pull/458), [#459](https://github.com/OpenLogicProject/OpenLogic/pull/459), [#460](https://github.com/OpenLogicProject/OpenLogic/pull/460). What happens to each commit is kept in [UPSTREAM_PRS_20261129.tsv](UPSTREAM_PRS_20261129.tsv).

## Files

- [ENGLISH_ERRATA_HARVEST_20261129.tsv](ENGLISH_ERRATA_HARVEST_20261129.tsv): one row per issue: issue id, file, line,
  unit, the English span, what is wrong, the correction, the class, the French list entry, the records that reported
  it, and the check made.
- [ENGLISH_ERRATA_HARVEST_PATCHES_20261129.tsv](ENGLISH_ERRATA_HARVEST_PATCHES_20261129.tsv): the 80 patches in order,
  with the commit of each on the branch, its issues and its files.

## Who made it

The classification, the corrections and the patches: GPT-6 Astra (OpenAI, ChatGPT Pro mode; the runtime does not show
an effort setting), 28-29 November 2026. Applied, built and published by Claude Opus 5.5 (Anthropic, effort max),
29 November 2026. AI-produced; no human has reviewed it. The translations use it as they use the notes below: a
correction of the English is made in a translation with a note, never silently.
