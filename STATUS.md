# Open Logic Translations — Centralized Public Status

**Updated:** 2026-12-23 UTC  
**English text:** [`OpenLogicProject/OpenLogic`](https://github.com/OpenLogicProject/OpenLogic), newest revision [`dd0d6454`](https://github.com/OpenLogicProject/OpenLogic/tree/dd0d6454326f1b8f8984234fb8d0f4780c4857ec) (23 December 2026)  
**Central hub:** [`KokunoYumeto/OpenLogic-translations`](https://github.com/KokunoYumeto/OpenLogic-translations) · [Interactive catalogue](https://kokunoyumeto.github.io/OpenLogic-translations/) · [All languages on one page](https://openmaths.org/editions/open-logic/)

All translations listed here are AI-produced open-source adaptations based on the [Open Logic Project](https://openlogicproject.org/). Individual repositories identify the models and settings used. No independent human or native-speaker linguistic review is claimed.

---

## 1. Seven English Textbooks in HTML and EPUB

Published publicly at [`english-textbooks-html-epub-2026-12-23`](https://github.com/KokunoYumeto/OpenLogic-translations/releases/tag/english-textbooks-html-epub-2026-12-23) (16 verified assets; readback in [`evidence/ENGLISH_TEXTBOOKS_HTML_EPUB_20261223_READBACK.json`](evidence/ENGLISH_TEXTBOOKS_HTML_EPUB_20261223_READBACK.json); replaces the sets of 21 and 22 December):

- **Books included (7/7):** *Sets, Logic, Computation* (SLC), *Set Theory* (ST), *Incompleteness and Computability* (IC), *Intermediate Logic* (IL), *Boxes and Diamonds* (BD), *Sequents, Proofs, Types* (SPT), and *What If?* (WI).
- **Formats & baseline:** Offline HTML ZIP and EPUB 3 for every book on upstream `master` [`dd0d6454`](https://github.com/OpenLogicProject/OpenLogic/tree/dd0d6454326f1b8f8984234fb8d0f4780c4857ec) (MathML, diagram descriptions, numbered-line proofs), plus `olp2web-2026-12-23.6.zip` and `SHA256SUMS.txt`.
- **Attribution:** `olp2web` by GPT-6 Astra (ChatGPT Pro mode), extended by GPT-6.3 Astra (reasoning effort max) and Claude Opus 5.6 (effort max); diagram descriptions by GPT-6 Astra (39/169 corrected by GPT-6.3 Astra). No human verification or screen-reader trial claimed.

---

## 2. The editions

All complete translations: the whole text (722 files) and the seven textbooks **SLC** (*Sets, Logic, Computation*), **ST** (*Set Theory*), **IC** (*Incompleteness and Computability*), **IL** (*Intermediate Logic*), **BD** (*Boxes and Diamonds*), **SPT** (*Sequents, Proofs, Types*) and **WI** (*What If?*), each for the screen, for printing and with a cover. The numbers are pages (of the screen editions). "English" is the revision of the [English text](https://github.com/OpenLogicProject/OpenLogic) that the release follows. 21 editions, 23 December 2026.

| Edition | Repository (branch, folder) | English | Newest release | Complete text | Textbooks | Formats | Engine | Notes |
|---|---|---|---|---|---|---|---|---|
| Arabic (modern standard) | [`OpenLogic-ar`](https://github.com/KokunoYumeto/OpenLogic-ar) (`main`, `locale/ar`) | `8d13b509` | [`v2026-12-23`](https://github.com/KokunoYumeto/OpenLogic-ar/releases/tag/v2026-12-23) | 926 and 928 | SLC 352, ST 218, IC 266, IL 434, BD 272, SPT 308, WI 297 | PDF, EPUB, web pages | LuaLaTeX | Every book with Western digits and with Eastern Arabic digits (`…-machrek-…`). |
| Arabic (classical) | [`OpenLogic-ar`](https://github.com/KokunoYumeto/OpenLogic-ar/tree/ar-classical) (`ar-classical`, `locale/ar-classical`) | `8d13b509` | [`ar-classical-v2026-12-23.1`](https://github.com/KokunoYumeto/OpenLogic-ar/releases/tag/ar-classical-v2026-12-23.1) | 914 | SLC 338, ST 211, IC 263, IL 423, BD 266, SPT 306, WI 291 | PDF, EPUB, web pages | LuaLaTeX | Arabic letters and digits in all formulas. |
| Bengali | [`OpenLogic-bn-Beng-IN`](https://github.com/KokunoYumeto/OpenLogic-bn-Beng-IN) (`main`, `locale/bn`) | `dd0d6454` | [`v2026-12-23.2`](https://github.com/KokunoYumeto/OpenLogic-bn-Beng-IN/releases/tag/v2026-12-23.2) | 1,042 | SLC 405, ST 251, IC 308, IL 505, BD 302, SPT 341, WI 332 | PDF, EPUB, web pages | XeLaTeX |  |
| Chinese (simplified) | [`open-logic-zh-hans-cn`](https://github.com/KokunoYumeto/open-logic-zh-hans-cn) (`main`, `locale/zh`) | `8d13b509` | [`v2026-12-23.1`](https://github.com/KokunoYumeto/open-logic-zh-hans-cn/releases/tag/v2026-12-23.1) | 974 | SLC 370, ST 227, IC 275, IL 457, BD 277, SPT 320, WI 307 | PDF, EPUB, web pages | LuaLaTeX |  |
| Dutch (everyday) | [`OpenLogic-nl`](https://github.com/KokunoYumeto/OpenLogic-nl) (`main`, `locale/nl-gewoon`) | `8d13b509` | [`v2026-12-23.2`](https://github.com/KokunoYumeto/OpenLogic-nl/releases/tag/v2026-12-23.2) | 1,174 | SLC 454, ST 283, IC 343, IL 566, BD 341, SPT 386, WI 376 | PDF, EPUB, web pages (the complete text too) | pdfLaTeX | A page to read before each chapter. |
| Dutch (academic) | [`OpenLogic-nl`](https://github.com/KokunoYumeto/OpenLogic-nl/tree/nl) (`nl`, `locale/nl`) | `8d13b509` | [`v2026-12-23.2`](https://github.com/KokunoYumeto/OpenLogic-nl/releases/tag/v2026-12-23.2) | 1,197 | SLC 463, ST 285, IC 348, IL 582, BD 340, SPT 385, WI 373 | PDF, EPUB, web pages (the complete text too) | pdfLaTeX |  |
| French | [`OpenLogic-fr`](https://github.com/KokunoYumeto/OpenLogic-fr) (`main`, `locale/fr`) | `8d13b509` | [`v1.6.1`](https://github.com/KokunoYumeto/OpenLogic-fr/releases/tag/v1.6.1) | 1,169 | SLC 461, ST 288, IC 353, IL 583, BD 339, SPT 391, WI 374 | PDF, EPUB, web pages | LuaLaTeX |  |
| Gujarati | [`OpenLogic-gu-Gujr-IN`](https://github.com/KokunoYumeto/OpenLogic-gu-Gujr-IN) (`main`, `locale/gu`) | `8d13b509` | [`v2026-12-22.6`](https://github.com/KokunoYumeto/OpenLogic-gu-Gujr-IN/releases/tag/v2026-12-22.6) | 1,038 | SLC 404, ST 252, IC 306, IL 505, BD 301, SPT 343, WI 333 | PDF, EPUB, web pages | XeLaTeX |  |
| Hindi (formal) | [`open-logic-hi`](https://github.com/KokunoYumeto/open-logic-hi) (`main`, `locale/hi`) | `8d13b509` | [`v2026-12-23.1`](https://github.com/KokunoYumeto/open-logic-hi/releases/tag/v2026-12-23.1) | 1,036 | SLC 407, ST 247, IC 306, IL 506, BD 299, SPT 340, WI 330 | PDF, EPUB, web pages | XeLaTeX |  |
| Hindi (everyday) | [`OpenLogic-hi-bolchal`](https://github.com/KokunoYumeto/OpenLogic-hi-bolchal) (`main`, `locale/hi-bolchal`) | `8d13b509` | [`v2026-12-23.1`](https://github.com/KokunoYumeto/OpenLogic-hi-bolchal/releases/tag/v2026-12-23.1) | 1,062 | SLC 417, ST 255, IC 312, IL 516, BD 314, SPT 353, WI 344 | PDF, EPUB, web pages (the complete text too) | XeLaTeX | A page to read before each chapter. |
| Indonesian | [`OpenLogic-id`](https://github.com/KokunoYumeto/OpenLogic-id) (`main`, `locale/id`) | `8d13b509` | [`v2026-12-23`](https://github.com/KokunoYumeto/OpenLogic-id/releases/tag/v2026-12-23) | 1,233 | SLC 488, ST 298, IC 363, IL 605, BD 349, SPT 400, WI 386 | PDF, EPUB, web pages | pdfLaTeX |  |
| Javanese | [`OpenLogic-jv-Latn-ID`](https://github.com/KokunoYumeto/OpenLogic-jv-Latn-ID) (`main`, `locale/jv`) | `dd0d6454` | [`v2026-12-23.2`](https://github.com/KokunoYumeto/OpenLogic-jv-Latn-ID/releases/tag/v2026-12-23.2) | 1,187 | SLC 461, ST 282, IC 348, IL 577, BD 338, SPT 384, WI 369 | PDF, EPUB, web pages | pdfLaTeX |  |
| Marathi | [`OpenLogic-mr-Deva-IN`](https://github.com/KokunoYumeto/OpenLogic-mr-Deva-IN) (`main`, `locale/mr`) | `8d13b509` | [`v2026-12-22.7`](https://github.com/KokunoYumeto/OpenLogic-mr-Deva-IN/releases/tag/v2026-12-22.7) | 1,042 | SLC 402, ST 247, IC 306, IL 506, BD 304, SPT 342, WI 333 | PDF, EPUB, web pages | XeLaTeX |  |
| Pashto | [`openlogic-ps-Arab-PK`](https://github.com/KokunoYumeto/openlogic-ps-Arab-PK) (`main`, `locale/ps`) | `8d13b509` | [`v2026-12-23`](https://github.com/KokunoYumeto/openlogic-ps-Arab-PK/releases/tag/v2026-12-23) | 1,126 | SLC 443, ST 268, IC 332, IL 546, BD 321, SPT 367, WI 352 | PDF, EPUB, web pages | LuaLaTeX |  |
| Persian | [`OpenLogic-fa-ir`](https://github.com/KokunoYumeto/OpenLogic-fa-ir) (`main`, `locale/fa`) | `8d13b509` | [`v2026-12-23`](https://github.com/KokunoYumeto/OpenLogic-fa-ir/releases/tag/v2026-12-23) | 977 | SLC 375, ST 232, IC 280, IL 471, BD 287, SPT 326, WI 316 | PDF, EPUB, web pages | LuaLaTeX |  |
| Punjabi (Shahmukhi) | [`OpenLogic-pnb-Arab-PK`](https://github.com/KokunoYumeto/OpenLogic-pnb-Arab-PK) (`main`, `locale/pnb`) | `8d13b509` | [`v2026-12-23.1`](https://github.com/KokunoYumeto/OpenLogic-pnb-Arab-PK/releases/tag/v2026-12-23.1) | 1,539 and 1,193 | SLC 653, ST 396, IC 489, IL 810, BD 458, SPT 507, WI 503 | PDF, EPUB, web pages | LuaLaTeX | Every book in Nastaliq and in Naskh (`…-naskh-…`). |
| Spanish | [`OpenLogic-es`](https://github.com/KokunoYumeto/OpenLogic-es) (`main`, `locale/es`) | `8d13b509` | [`v2026-12-23`](https://github.com/KokunoYumeto/OpenLogic-es/releases/tag/v2026-12-23) | 1,196 | SLC 474, ST 283, IC 352, IL 586, BD 340, SPT 391, WI 375 | PDF, EPUB, web pages | pdfLaTeX |  |
| Tamil | [`OpenLogic-ta-Taml-IN`](https://github.com/KokunoYumeto/OpenLogic-ta-Taml-IN) (`main`, `locale/ta`) | `8d13b509` | [`v2026-12-23`](https://github.com/KokunoYumeto/OpenLogic-ta-Taml-IN/releases/tag/v2026-12-23) | 1,500 | SLC 633, ST 380, IC 474, IL 800, BD 451, SPT 493, WI 487 | PDF, EPUB, web pages | XeLaTeX |  |
| Telugu | [`OpenLogic-te-Telu-IN`](https://github.com/KokunoYumeto/OpenLogic-te-Telu-IN) (`main`, `locale/te`) | `8d13b509` | [`v2026-12-23.1`](https://github.com/KokunoYumeto/OpenLogic-te-Telu-IN/releases/tag/v2026-12-23.1) | 1,101 | SLC 435, ST 264, IC 332, IL 543, BD 319, SPT 364, WI 352 | PDF, EPUB, web pages | XeLaTeX |  |
| Turkish | [`OpenLogic-tr`](https://github.com/KokunoYumeto/OpenLogic-tr) (`main`, `locale/tr`) | `8d13b509` | [`v2026-12-23.1`](https://github.com/KokunoYumeto/OpenLogic-tr/releases/tag/v2026-12-23.1) | 1,147 | SLC 449, ST 275, IC 339, IL 561, BD 324, SPT 368, WI 359 | PDF, EPUB, web pages | pdfLaTeX |  |
| Urdu (everyday) | [`OpenLogic-ur`](https://github.com/KokunoYumeto/OpenLogic-ur) (`main`, `locale/ur`) | `dd0d6454` | [`v2026-12-23`](https://github.com/KokunoYumeto/OpenLogic-ur/releases/tag/v2026-12-23) | 1,606 | SLC 661, ST 399, IC 498, IL 829, BD 477, SPT 530, WI 523 | PDF | LuaLaTeX | A page to read before each chapter. |

No human has reviewed these translations. Remarks are welcome in the issues of each repository.

Others:

| Edition | Repository | Release | What there is | Notes |
|---|---|---|---|---|
| Portuguese (Brazil) | [`OpenLogic-pt-BR`](https://github.com/KokunoYumeto/OpenLogic-pt-BR) (points to upstream `locale/pt`) | [`v2026-09-25-reader722-r2`](https://github.com/KokunoYumeto/OpenLogic-pt-BR/releases/tag/v2026-09-25-reader722-r2) (historical AI mirror) | 1124 pp. (historical) | Historical AI mirror retained; upstream `locale/pt` is primary |
| Inter-Turkic (concept version — constructed: Latin, Cyrillic, Arabic) | [`canon-first-turkic-interlanguage-openlogic`](https://github.com/KokunoYumeto/canon-first-turkic-interlanguage-openlogic) | [`v2.2.1`](https://github.com/KokunoYumeto/canon-first-turkic-interlanguage-openlogic/releases/tag/v2.2.1) | Concept version: 193 full, 529 summaries (3 scripts) | Concept version only (193 sections full, 529 summaries ~38% length; untested by Turkic speakers); full `locale/` translation not started |
| Interslavic | [`modern-latex-manuscripts/tree/gh-pages/open-logic-interslavic`](https://github.com/KokunoYumeto/modern-latex-manuscripts/tree/gh-pages/open-logic-interslavic) | None | 296/722 units | Complete remaining 426/722 units + port to `locale/` |
| Romance Interlingua | [`OpenLogic-romance-interlingua`](https://github.com/KokunoYumeto/OpenLogic-romance-interlingua) | [`v0.1.0`](https://github.com/KokunoYumeto/OpenLogic-romance-interlingua/releases/tag/v0.1.0) | 55/722 canon-admitted | Complete translation + port to `locale/` |
| Inter-Farsi | [`OpenLogic-fa-ir`](https://github.com/KokunoYumeto/OpenLogic-fa-ir) (register) | None | Sample only (1 unit) | Complete translation + port to `locale/` |

---

## 3. Shared Technical and Upstream Infrastructure Items

| Area | Status | Notes |
|---|---|---|
| Uniform `locale/<id>` layout | All 21 complete editions | They follow `locale/LOCALIZATION.md`; earlier layouts are kept on `archive/…` branches. |
| All seven textbooks per edition | All 21 complete editions, as PDF, EPUB and web pages where the table says so | The tools ([olp2web, locale-textbooks, minimal-layout, bibliography-words, olpkit](textbook-editions/README.md)) are CC0 1.0. |
| Pull requests to `OpenLogicProject/OpenLogic` | **Merged on 23 December:** [#478](https://github.com/OpenLogicProject/OpenLogic/pull/478) (second-order logic), [#471](https://github.com/OpenLogicProject/OpenLogic/pull/471) (methods). **Merged on 22 December:** #486, #487, #489 to #492, #494 to #498 (words of a language, fonts, bibliography with `biblatex`, commands for getting and building the translations). **Open:** #470, #472 to #477, #479 to #484 (corrections of the English text). | The corrections merged on 23 December come into the translations with their next release; Bengali, Javanese and Urdu have them already. |
| Upstream `-<langid>` Makefiles + `currfile` for `open-logic-debug` | **Public reference branch live** at [`KokunoYumeto/OpenLogic@proposal/makefile-langid-currfile`](https://github.com/KokunoYumeto/OpenLogic/tree/proposal/makefile-langid-currfile) (`6e6f6d34`) | Held as a public reference branch in deference to Pedro Lima's planned upstream Makefile/style PRs. |
| LuaLaTeX | Arabic (both), Chinese, French, Persian, Punjabi, Pashto and Urdu are set with LuaLaTeX | The others with XeLaTeX or pdfLaTeX; see the table. |
| Bibliography in the language | Folder `bib/` with published translations of the works cited: Arabic (both), Bengali, Chinese, Dutch, French, Hindi (both), Indonesian, Marathi, Persian, Spanish, Turkish | The words of the bibliography are in all editions (`textbook-editions/bibliography-words/`). For Gujarati, Punjabi, Pashto, Tamil, Telugu and Javanese no published translation of a cited work was found. |
| Check of the published files | [`evidence/OLP_LOCALES_20261223_READBACK.json`](evidence/OLP_LOCALES_20261223_READBACK.json), [`evidence/ENGLISH_TEXTBOOKS_HTML_EPUB_20261223_READBACK.json`](evidence/ENGLISH_TEXTBOOKS_HTML_EPUB_20261223_READBACK.json) | All 935 files of the releases in the table, and all 16 of the English web books, were downloaded without signing in and have the size and SHA-256 that GitHub reports. Earlier checks: `evidence/`. |
