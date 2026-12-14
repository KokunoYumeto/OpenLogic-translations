# Modern Standard Arabic release dossier

**ar-olp-0722-a699128f-20261213** · Arabic on `main` · LuaLaTeX · offline stage completed 2026-12-13T17:07:51+00:00

The two release readers cover the same 722 units. Their mathematical digits differ. The international and Machrek downloads account for 1,530 inspected pages. The diagnostic book and standalone chapter and section are verification material. The classical edition has its own branch, `ar-classical`, in the same repository. Publication and live readback remain with the publisher.

## Reader builds and inspection

| Target | Pages checked | Fresh views | Identical prior views | Bytes | PDF SHA-256 |
| --- | --- | --- | --- | --- | --- |
| International | 765 | 43 | 722 | 8,475,878 | `cc2ede922a7a841646e26e7d6161393492923c042f96654cbedb0ec6266f28ed` |
| Machrek | 765 | 43 | 722 | 8,498,037 | `77c57a73c38e2c9b1faa51e7a73064480e32a024e113c8a17d718f83117ae971` |
| Diagnostic | 698 | 39 | 659 | 9,059,885 | `b8d08c6d3643f2e9c8b587d1abd3f63fecd89d52018e5d6ecb1e75b3035f02d1` |
| Sets | 6 | 6 | 0 | 238,948 | `fc1059f49d73691784736c530be933083d46264232a3f9e49a1fda37ea5c7593` |
| Basics | 1 | 1 | 0 | 118,011 | `1eded50f1c499445394bbe5e55ba3329dc2bda7a6ea45914ee19491045c0de50` |

| Target | TeX errors | Missing characters | Undefined refs | Undefined citations | Duplicate labels | Over 2 pt | Max pt | Blank | Notdef | Raw markers | Link areas | olp-links |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| International | 0 | 0 | 0 | 0 | 0 | 0 | 0.87598 | 0 | 0 | 0 | 3356 | pass |
| Machrek | 0 | 0 | 0 | 0 | 0 | 0 | 0.87598 | 0 | 0 | 0 | 3357 | pass |
| Diagnostic | 0 | 0 | 0 | 0 | 0 | 0 | 0.87598 | 0 | 0 | 0 | 3969 | pass |
| Sets | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 31 | pass |
| Basics | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 5 | pass |

All 2,235 physical pages have a passing record in the five `PAGE_RECORDS_<target>.tsv` tables. An earlier observation applies only at the same page number with the same review image and independent 108 dpi pixel digest. The changed pages have new observations. For the repaired long readers, the earlier 81 pages with reversed proof material and four with conversion arrows were reopened. For the two examples, the earlier print showed an uninitialized chapter identifier and empty trailing headings. The standalone templates now initialize the identifier and emit list headings only for populated lists. Every final example page was inspected afresh.

Each producing log is bound by digest in the target's `GATES.json`. Saved logs omit machine paths. A second check of individual PDF words catches the undefined chapter identifier even beside Arabic script. Native links were checked against painted glyphs and surrounding ink. The reversible annotation pass preserves the original PDF as a byte prefix and verifies actions and images. All scans report zero unresolved link findings.

| Target | Proof endings | Wrong side | Double arrows | Rule groups | Linked implications | Conversion arrows |
| --- | --- | --- | --- | --- | --- | --- |
| International | 770 | 0 | 2495 | 29 | 7 | 16 |
| Machrek | 770 | 0 | 2495 | 29 | 7 | 16 |
| Diagnostic | 742 | 0 | 2173 | 29 | 7 | 16 |

The ending checks match proof markers to physical pages and inspect crowded positions at higher magnification. The standalone chapter has two more clear left-hand squares on page 6. The section has no proof. The seven numbered implications are in source order in each long reader. The conversion checks cover three permutations and thirteen reductions per target. No reversed sequents, reversed rule groups or misplaced rule numbers remain.

Both readers have 9,500 common named destinations and 826 matched bookmarks. In each reader, 17 bookmark titles were repaired after typesetting. The independent PDF object and render comparison found no change to page content or link actions. Of the latter, 5 point to different physical pages between profiles. The Machrek reader uses 14,230 profile glyphs on 569 pages. The international reader uses 0. The custom Machrek digits retain the widths and contours of their XITS originals and map to ASCII digits when copied. Twenty-two legacy Type 1 subsets per profile lack explicit Unicode maps. Other copied symbols can differ from their printed forms. Use the LaTeX source for exact formulas and each reader's own links for navigation. The independent destination audit in `records/ar/navigation` matches internal actions to the local page table. It checks external URI syntax without fetching remote pages.

## Source comparison and retained corrections

The source is `a699128f273f258ed289b7219c29db3a037c4877`. The file and import inventories pair all 722 units, 726 imports and 8 inline subfiles. The Arabic-to-English letter median is 0.845506. The structural comparison covers letters, environments, items, displays, inline formulas, footnotes, labels and paragraphs. The 5 files still crossing a threshold have individual explanations in `records/ar/structure/current/FLAG_REVIEW.tsv`. The 2,166 formula, label and reference tests and 722 nested comparisons have 0 unresolved differences. The review table accounts for 139 formula, 4 label, 5 nested, 1 ref file-level differences. All 722 files were checked for literal examples.

Of 551 changes in `ENGLISH_HUNKS_ar.tsv`, 390 were already rendered, 139 did not reach the translation and 22 were repaired. The November ledger records 1,565 decisions, including 79 initially uncertain cases, plus 6 separate English errata. The renewed comparison used 955 prior claims, 1,138 draft claims, 921 comparison rows including 914 hunks from open proposals, and 1,297 errata. The exact passage checks cover 2,511 text pairs and two documented absences.

The release preserves **13 proposed corrections in 13 files**. The root `PROPOSED_CORRECTIONS_CARRIED.tsv` has SHA-256 `195bb67d882e7bee9d8ca13ff22711d54f590ccbcf5752da88d01b7911c3205b`. Each row gives the Arabic location, accepted English, Arabic reading and upstream identifier. `records/ar/proposals/CARRIED_EDITS.tsv` adds exact spans and reasons. Three open-request hunks and three November decisions overlap retained changes in part. The distinction is recorded in `REASON_ADDENDUM.tsv`. Changes returned before this run remain returned. The compile and reference exceptions and the retained readings account for departures at the final-tree review.

## Attribution

| Recorded contributor and setting | Work on this edition |
| --- | --- |
| GPT-5.6 Sol in OpenAI Codex at reasoning effort ultra | Original translation and wording |
| GPT-6 Sol in OpenAI Codex at reasoning effort ultra | Later rationales, indexing and the earlier EPUB |
| GPT-6.1 Sol in OpenAI Codex at reasoning effort ultra | Targeted corrections and renewed comparison, rebuilds and EPUB checks |
| GPT-6 Astra (OpenAI), ChatGPT Pro mode | November English transfer, then layout migration and documentation |
| Claude Opus 5.5 (Anthropic) at effort max | Integration, build and verification of the November changes |
| Gemini 4 Neon (Google) at extra high effort | Preparation of the new update, LuaLaTeX adjustments and packaging tools |
| GPT-6 Astra (OpenAI), ChatGPT Pro mode | Accepted-source review and current release preparation |

The Arabic records support the original translation credit separately from later work. The in_041 section 2 sweep checked 1,002 current text files with 0 residual hits. The two guides and contribution instructions contain 35 model mentions with settings. Three archived guides retain their original bytes. The historical sweep counts 820 lines separately in 4 dated records. The reader credit pages retain their original content.

## Package and publication handoff

| Staged file | Bytes | SHA-256 | in_037 |
| --- | --- | --- | --- |
| `01-open-logic-ar-international-a699128f.pdf` | 8,475,878 | `cc2ede922a7a841646e26e7d6161393492923c042f96654cbedb0ec6266f28ed` | pass |
| `02-open-logic-ar-machrek-a699128f.pdf` | 8,498,037 | `77c57a73c38e2c9b1faa51e7a73064480e32a024e113c8a17d718f83117ae971` | pass |
| `03-open-logic-ar-repository-a699128f.zip` | 156,645,926 | `1527aee10506bf24ed01abeabff922320e7ac212de9e630a2aa3ecdb62361ca1` | pass |
| `SHA256SUMS.txt` | 321 | `1b2d1cccfbdbe7d9ffc921f18bf28f850658cd82f11b94fe1004845dcb730be0` | pass |
| `RELEASE_NOTES.md` | 8,297 | `9abdaaad129706707490bd8a07cb9319b81291ef73dceac07574874208bab928` | pass |

The checksum list covers the two PDFs and repository ZIP in that order. The bilingual release notes accompany the downloads. The asset scan inspected 5 roots and 20,608 descendants, including nested streams, 1,530 PDF pages and 6,713 PDF links. It found zero prohibited links or current fields, local paths, email addresses or unreadable members. It recorded 31 historical identifiers separately. Among the 141 earlier flags, 121 text or compressed records were cleaned, 16 older artifacts were retired and four binary payloads were confirmed byte-for-byte false matches.

The September 2026 manifests and replay programs refer to the files of that review. The archived inputs at `3fb1de48cf72` supply the earlier PDFs and ZIPs, including `90-ARABIC-REVIEW-COMPLETE-SOURCE.zip`. Neither current reader requires the historical bundles.

Use the submitted `3fb1de48cf722c742becf25e0cabfeaaa9b4644c` working snapshot, including its 919 unpublished entries. The isolated test history used input commit `61f7266e4429b480267663cb1e80bf363ba9bfa6` and stage commit `ddd2e80abe7d581a0ecdbc147345eb09fe2e64f2`. These identify the local replay only. Applying the 1,230 paths in `REPO_DELTA.tsv` (449 added, 317 modified, 464 deleted) yielded 18,013 verified files. Both layout replays produced the same 449,038,227 bytes and inventory digest `af6f1c36e20236e35077535a3ad642d4d2b0609ba5ae6b46e4c398c896ca6d01`. The archived repository has 18,013 files with matching hashes and valid CRCs.

Apply only `hub/HUB.patch` against the maintained `catalogue/legacy/openlogic-ar.json` card on hub `a5d32002`. The unchanged site validator passed against the base, the changed card and its offline catalogue projection. The seven files under `hub/check-only` are comparison copies. A one-byte discrepancy in a reader was rejected. The two branch updates gave the same card in either order and a missing classical slot was rejected. Run the live generator, publication checks and anonymous readback at publication. The synthetic source archive's commit comment and digest can differ after a new publisher commit.

The local stage and its gates are recorded in `DRYRUN_SUMMARY.json`. The scan manifests, release notes, checksums, tag and commit message accompany this dossier. No public tag, upload, live catalogue generation or deployment took place.

Documentation is CC BY 4.0. New verification programs are MIT licensed. The book, fonts and other assets retain their notices.
