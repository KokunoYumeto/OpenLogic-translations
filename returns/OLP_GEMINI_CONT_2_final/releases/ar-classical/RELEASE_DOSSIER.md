# Classical Arabic release dossier

**ar-classical-olp-0722-a699128f-20261213** · KokunoYumeto/OpenLogic-ar · `ar-classical` · LuaLaTeX · offline stage 2026-12-13T20:40:52Z

The Classical Arabic edition belongs on the `ar-classical` branch. Modern Standard Arabic remains on `main`. The public reader is the 763-page complete book. The diagnostic book and the two standalone jobs are verification material. Each of the 1,468 pages across the four targets has been inspected and recorded.

## Readers and page checks

| Target | Pages inspected | Content units | TeX runs | PDF bytes | SHA-256 |
| --- | --- | --- | --- | --- | --- |
| complete | 763 | 722 | 2 | 9,222,317 | `13ee815392c1c22279d7e77aa1d4aa11980034256909804095b8bb7feab7158c` |
| debug | 698 | 688 | 3 | 9,710,606 | `4efc77ab79bb79009ca324a455f18239974201fe0867d262333fa07cf6094bf6` |
| sets | 6 | 7 | 3 | 217,052 | `8bf45934a6663462a36370629b48bb04a8f1d7f95b55028665976d2f67cb17fd` |
| basics | 1 | 1 | 3 | 99,456 | `4cbe93d6f2ab486efdd434e9afbd1ed047d9195fddca64b1acc0b9272a737121` |

| Target | TeX errors | Missing glyphs | Undefined refs | Undefined citations | Repeated labels | Over 2 pt | Max pt | Blank | Notdef | Raw markers | Links | olp-links |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| complete | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3563 | pass |
| debug | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4171 | pass |
| sets | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 11 | pass |
| basics | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | pass |

| Target | Proofs | Left ends | Right ends | Implication arrows | Rule groups | Linked implications | Crossed relations | Unresolved contacts |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| complete | 771 | 771 | 0 | 2529 | 31 | 7 | 334 | 0 |
| debug | 743 | 743 | 0 | 2215 | 31 | 7 | 310 | 0 |
| sets | 2 | 2 | 0 | 0 | 0 | 0 | 8 | 0 |
| basics | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

For each target the final PDF, log, page probe and input manifest are in its builds directory. GATES.json identifies the source PDF and the PDF with working links. The recorder binds the run to every input. PAGE_RECORDS files give individual page hashes and observations. The physical-page index and hash must both match for an earlier observation to apply. Paper size, rendered pixels, link geometry and glyph position are tested independently. The complete coverage audit reconciles 722 expected units with 722 entered, completed and recorded.

The classical edition uses Eastern numerals and right-to-left mathematics. Leftward implication arrows, ordered proof components, sequent arguments, physical display tags and end squares were checked against this convention. The nine valuations of the split Łukasiewicz table were also recomputed. Replaced trial prints disclosed misregistered negation marks, including a slash printed on a barred zero, two inconsistent assumption identifiers, and insufficient space beneath two table headings and around tape labels. The corrected negated relation is tested against the painted base symbol. Cases with several strokes are checked against the whole relation. The first eight affected marks in the chapter example have separate before and after observations. One additional negation over a boxed semantic entailment needed its own horizontal adjustment. A further test found 14 proofs with no end square where a list or tableau ended a vertical block. The layout now supplies the missing marks at those endings. The PDF navigation panel needed a separate check. It had hidden some Greek letters and exposed internal font selectors and hexadecimal codes. An incremental title revision covers 23 complete-reader and 21 diagnostic bookmarks. The PDF text strings come from the LaTeX contents entries and the edition’s own token definitions. All page streams, rendered images, link rectangles and destinations stay unchanged. The standalone templates now select the correct abbreviation and source links and omit empty lists.

## English coverage and proposed corrections

English revision `a699128f273f258ed289b7219c29db3a037c4877`. The structural inventory contains 722 paired content files. All 726 import edges and eight subfile edges match. The prior root skipped proof theory. Its explicit import restores the part order without inserting a second copy. The structural review tested letter counts, environments, list items, displays, inline mathematics, footnotes, labels and paragraphs. The final median letter ratio is 1.238880. The final raw comparison flagged 146 files and the wrapper-adjusted measure located one additional case. Consult records/ar-classical/structure/current/FLAG_REVIEW.tsv for the readings.

ENGLISH_HUNKS_ar-classical.tsv accounts for 551 changes in 35 commits, including intermediate changes. The separate net table has 540 hunks. The book renders 482 serial changes in place, 65 have no translation effect, and four required repairs. REPAIR.tsv has 111 individual Classical Arabic records across 70 files. They include the proof for one die, two diagonal evaluations, the projection exercise and the implication permutations. Unrecorded extra arguments were removed only within the cited spans. The shared English findings are separate.

All 2,166 in_031 rows have zero unexplained differences. Of the 4,113 individual discrepancies, 2,984 have a register entry, 1,123 are explained by their cited passage and 6 match after typographical normalization. All 126 nested sequent-rule arguments in the independent argument check agree.

The register has **1,391 carried edits in 404 files**, with 1,220 supported by the 13 December pull-request texts and 171 by direct errata. All four passages in message 002 occur in this edition. The review covered the 1,139 draft rows, 603 entries in the working repository and 1,297 errata. The release register identifies one edit per location. Its English and Arabic quotations are backed by independent passage hashes. The release notes state the count in both languages.

## Attribution and assets

The September classical driver and the 1 December classical release identify GPT-5.6 Sol in OpenAI Codex at reasoning effort ultra as translator. The separate roles of the typesetters, revisers and editors are documented in records/ar-classical/attribution/ROLES.tsv and in the release notes. The in_041 section 2 sweep corrected 12 files. The repeat inspection covered 952 current text files with 0 residual hits. Historical provenance is indexed separately. The textbook credit pages are untouched. Current guide, release and hub model mentions have settings.

| Asset | Bytes | SHA-256 | Gate |
| --- | --- | --- | --- |
| 00-open-logic-ar-classical-a699128f.pdf | 9,222,317 | `13ee815392c1c22279d7e77aa1d4aa11980034256909804095b8bb7feab7158c` | pass |
| 01-open-logic-ar-classical-source-a699128f.zip | 5,140,856 | `7f313dad06330757d699582da1907172562f66350c67939597477306758fde1c` | pass |
| SHA256SUMS.txt | 219 | `79f90845ad26ed70f17638f1c4ac240f539cee007f9a8c4c1158b4f0993d9340` | pass |

The in_037 scan includes all 1,909 nested members. No removed-record link, disallowed current field, machine path, unapproved contact or unreadable asset remains. Two apparent contact sequences in font data were traced to glyph programs by offset, table boundary and digest. SHA256SUMS.txt verifies the two release assets. The release notes were scanned separately.

## Local stage and publication

Apply REPO_DELTA.tsv to `d2421c37658fb0e03a3a02b0ae146360d4702a16` on `ar-classical`. The 103 changed paths reproduce all 1,693 entries in FILE_LIST.tsv. The unmodified restore script repeated this reconstruction from a clean base. The supplied package script ran its stage function using scripts/ac/stage_ac.py. A single local commit `8df7293f0500645f392a854a177c3b77653fdcc8` represents the supplied archive. Its staged child is `00854185a61ced3d90d8244d664ba1fe9adbfc49`. The local repository has no remote. The generated source ZIP matches all tracked paths. The local hashes identify the dry run only. Use RELEASE_TAG.txt and COMMIT_MESSAGE.txt for the actual publication.

The hub card patch is based on `a5d320026a8513f1a4c62314ad2f07c8ec0f63d8`. The unchanged validate-site.mjs passes on the supplied site, the maintained-card change and the offline projection. Applying the Modern Standard and Classical updates in both orders gives identical Arabic entries. The negative control rejects a one-byte discrepancy in the classical PDF. The two complementary patches in records/ar-classical/branch_order have the same resulting card bytes in both orders. See hub/README.md for rebasing the secondary group onto the current primary selection.

**Not run** · Upload, live regeneration against GitHub, anonymous retrieval, public receipt and deployment require the publisher's real release. These are excluded from the local checks. The projection files and preview receipt are for comparison only.

CC BY 4.0. Code is MIT licensed. Upstream notices remain in force.
