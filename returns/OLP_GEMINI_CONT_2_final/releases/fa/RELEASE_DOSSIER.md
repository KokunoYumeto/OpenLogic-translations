# Iranian Persian release dossier

**fa-ir-olp-0722-a699128f-20261213** · OpenLogic-fa-ir on `main` · LuaLaTeX · staged offline 2026-12-13T18:39:14Z

The complete reader contains 810 pages. It is the only PDF offered for release. The diagnostic reader and both independent examples provide additional verification. All 1,551 physical pages across the four jobs have individual passing records.

## Reader builds and inspection

| Target | Pages reviewed | Fresh | Identical earlier views | PDF bytes | SHA-256 |
| --- | --- | --- | --- | --- | --- |
| complete | 810 | 1 | 809 | 8,247,796 | `15f82cbb40966802f9c72a40183ce68615cf00771b683e09052132e4b9daec8b` |
| debug | 733 | 1 | 732 | 8,723,303 | `c2e32202c33b5c6710f695f37aa7d51d9df5892b8fb998aabeff94aafc22b910` |
| sets | 7 | 0 | 7 | 236,461 | `f320590fa057830ab66229b9d3059ee26afc6661906c95b2f57969c3262dd511` |
| basics | 1 | 0 | 1 | 108,198 | `59cb87bc93684518a2496fe89a79a7f10a7579738da713e859e9642853f614db` |

Each PAGE_RECORDS table identifies a physical page, its PDF, the review image and the observation. A prior view is usable only where both physical number and image digest agree. The earlier standalone records and the pre-adjustment print observations are preserved separately. Checkpoint 03 holds the first standalone pictures and the formula-width trials. For the later printings, the earlier images of contents pages 18–21 and bibliography pages 804, 806 and 808 are in the first checkpoint named in records/EXHIBITS.tsv for those views. All seven new images were read separately before the table correction. The Fresh column measures the final reprint against that converged predecessor. GATES.json records the original producing log and the sanitized copy. READER_CHECKS.json binds the linked copy to that run, including a separate parser, link rectangles and rendered page identities.

| Target | TeX errors | Missing glyphs | Undefined refs | Undefined citations | Repeated labels | Over 2 pt | Max pt | Blank | Notdef | Raw markers | Link rectangles | olp-links |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| complete | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3169 | pass |
| debug | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3760 | pass |
| sets | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 37 | pass |
| basics | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 5 | pass |

| Target | Proofs | Left marks | Right marks | Implication arrows | Rule groups | Linked implications | Unresolved diagram contacts |
| --- | --- | --- | --- | --- | --- | --- | --- |
| complete | 774 | 774 | 0 | 2522 | 29 | 7 | 0 |
| debug | 746 | 746 | 0 | 2199 | 29 | 7 | 0 |
| sets | 2 | 2 | 0 | 0 | 0 | 0 | 0 |
| basics | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

For the two long readers, the proof check paired every anchor with a physical page and a specific square. Across those books the closest measured clearance was 0.2328 pt. The tests measured the interior of each square and its distance from nearby ink at 1,728 dpi. The two readers together required 61 enlarged end-mark checks. Sixteen sheets cover 194 proof and label details. All seven linked implications were checked in each book with both numeral links. Five paired tableau citations per reader account for the branch warnings. Their two reasons remain distinguishable in the printed order. See records/fa/structure/justifications for annotated crops.

The first layout trial compared 32 units and found reversed sequent halves, premises and numbered implications, outward parentheses and misplaced conversion arrows. The revised rules preserve source order. A different test checked set-theory diagrams and the filtration loop. The wide derivation predicate in proofs-in-ax.tex required a separate setting to keep its end mark at the left margin. The formula and operators are intact. The production inspections use the final pages after position calibration. See records/fa/structure, the job-specific font tables and each reader's proof and diagram measurements.

The complete job recorded all 722 units, including 696 that produce a heading. The debug job read 688 units. The two examples read seven and one respectively. The adjustment to the proof square changed only complete 379 and debug 358 relative to the preceding layout at equivalent auxiliary state. The table repair used a further printing. In both trials of figure 27.1 the top rule remains 0.15 pt clear of the preceding text.

### Truth table in the three-valued logic chapter

The first linked readers showed the cells of \(\lnot p \to (p \to q)\) in reverse column order. This affects a single table in OLP-0394. The final layout retains both operand columns and places all six formula cells in mathematical order. The preceding PDFs and their two findings are recorded under records/superseded/fa-table. The final images are complete 470 and diagnostic 443. The horizontal coordinate test and the nine assignments appear in records/fa/table_trials.

The test uses the codes \(0,1,2\) for false, undefined and true. It evaluates \(2-x\) for negation and \(\min(2,2-x+y)\) for the conditional, including its inner occurrence. All 72 values in each final table agree independently with the source and the calculation.

### Fonts and text extraction

The live code selectors use Latin Modern Mono. The digest chain runs from the font package through the project requests to the files loaded by the engine. Scheherazade uses the two bundled faces. The long readers request three styles the bundled pair does not provide. The log shows same-family upright shapes at the requested weights. Heros was requested and opened. The final subset tables distinguish the fonts used to print characters from unused faces and separately identify Type 1 subsets without explicit Unicode maps.

## Source comparison and proposed corrections

English is `a699128f273f258ed289b7219c29db3a037c4877`. The paired inventory has 722 units, 726 imports and eight inline subfiles. The median Persian-to-English letter ratio is 0.961488. After the progress proof was restored, the seven remaining structural flags concern the joined editorial paragraphs, three recorded proposal passages and three distinct label destinations. Their individual readings are in records/fa/structure/current/FLAG_REVIEW.tsv.

The in_031 comparison covers 2,166 file and test pairs. Of 3,597 separately located occurrences, 2,482 correspond to registered passages, 1,105 have contextual explanations and ten pair by typography. No unexplained mathematical, label or reference difference remains. The English change log covers all 551 hunks of 35 commits. There were 396 existing renderings, 108 changes with no effect on translation and 47 changes requiring repair. The 540 net hunks are cross-referenced separately. Across all comparisons, REPAIR.tsv records 165 interventions in 90 paths. Independent observations about the English are in ENGLISH_FINDINGS.tsv.

Message 002 replaced the earlier PR files. The proposal review compared 915 current hunks, 1,297 errata, 223 draft entries, 434 older register rows and 837 historic clues. The release carries 1,076 PR edits and 210 more errata in 400 files. Both specified #475 changes are present. The other two newly identified clauses, in #482 and #483, are absent. Read the register as quoted pairs. A proposal can cover several edits.

## Attribution

The Open Logic Project contributors wrote the English text. GPT-5.6 Sol in OpenAI Codex at reasoning effort ultra and GPT-6 Astra in OpenAI Codex at reasoning effort ultra translated, corrected and typeset the earlier Persian readers. GPT-6 Sol in OpenAI Codex at reasoning effort ultra localized the release notes and worked on later revisions and reflowable editions. Claude Opus 5.5 (Anthropic) at effort max applied the October spelling changes and built, checked and released the November revision. GPT-6 Astra (ChatGPT Pro mode) revised the 722 units against the November English text and prepared the layout migration and its documentation. Gemini 4 Neon (Google) at extra high effort prepared the update to a699128f, LuaLaTeX adjustments for right-to-left text and packaging tools. GPT-6 Astra (ChatGPT Pro mode) checked the changes and the proposed corrections against the English sources and prepared this release. This independent AI translation has no claim of human or native-speaker review or endorsement by the Open Logic Project.

The in_041 section 2 sweep found zero stale phrases and zero remaining hits in 998 current text files. The three guides account for 35 checked mentions. The earlier releases and dated evidence are distinguished in records/fa/attribution. The publication text gives no certification of human or native-speaker review.

## Package and publication handoff

Apply REPO_DELTA.tsv and its payload to `345caf02a7da3a979298fa562dc992af15712a0d`. The 124 entries produce 1,090 paths in FILE_LIST.tsv. The supplied repository had no history. Local staging used a single base commit `f6344d5ce87e90c180222ec690da06007ca9b5bd` followed by `2e05f07df7c164a77640fdf0bc858731d751511a`. No remote was configured. scripts/fa/stage_fa.py binds the supplied package script to these verified files and calls its stage function. The source ZIP was produced by git archive and verified member by member. SHA256SUMS.txt covers the PDF and ZIP.

| Asset | Bytes | SHA-256 | Gate |
| --- | --- | --- | --- |
| 01-open-logic-fa-complete-a699128f.pdf | 8,247,796 | `15f82cbb40966802f9c72a40183ce68615cf00771b683e09052132e4b9daec8b` | pass |
| 02-open-logic-fa-repository-a699128f.zip | 6,008,780 | `f9fa5af5d9e272cfa60889f602b5324225ed305159ad76c16b96171e32621d74` | pass |
| SHA256SUMS.txt | 212 | `f6277fd08c57630d2b3597721347d408380f82aee2b1a8f3ae27a54236cfeb14` | pass |

All 3 assets and 1,266 nested members were scanned. There were no blocked links, fields, addresses, local paths or unreadable objects. The scan retained 23 permitted record_doi occurrences. The eight bytes flagged as a possible address in the digit three of the font are identified by exact file and glyph bounds. RELEASE_NOTES.md passed its own scan.

Apply hub/HUB.patch to the maintained catalogue record on hub `a5d320026a8513f1a4c62314ad2f07c8ec0f63d8`. That change alone passes the supplied validator. Generated files in hub/check-only are comparisons. The original validator rejects the projected catalogue under 12 R11 conditions. hub/VALIDATOR_COMPATIBILITY.patch preserves the checks on the historic release and tests the current selection separately. Its local preview passes and its public mode rejects a missing receipt. Publication, GitHub-driven generation and anonymous downloads were not run. The handoff in hub/README.md and records/fa/hub/PUBLIC_HANDOFF.md covers live regeneration and the three public files. The previous publishing helper omits the anonymous retrieval of SHA256SUMS.txt and the public mode field. Include both when recording the actual retrieval. Keep the staged ZIP if publishing these exact digests. Regenerating the archive at a new commit requires new checksums and corresponding catalogue evidence.

Documentation CC BY 4.0. New verification scripts MIT. The source materials keep their respective notices.
