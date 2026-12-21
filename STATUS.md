# Open Logic Translations — Centralized Public Status

**Updated:** 2026-12-21 UTC  
**Upstream target:** [`OpenLogicProject/OpenLogic@0c87d6b9`](https://github.com/OpenLogicProject/OpenLogic/tree/0c87d6b9) (`zref-clever` merged on `master`, 20 Dec 2026)  
**Central hub:** [`KokunoYumeto/OpenLogic-translations`](https://github.com/KokunoYumeto/OpenLogic-translations) · [Interactive catalogue](https://kokunoyumeto.github.io/OpenLogic-translations/)

All translations listed here are AI-produced open-source adaptations based on the [Open Logic Project](https://openlogicproject.org/). Individual repositories identify the models and settings used. No independent human or native-speaker linguistic review is claimed.

---

## 1. Seven English Textbooks in HTML and EPUB

Published publicly at [`english-textbooks-html-epub-2026-12-21`](https://github.com/KokunoYumeto/OpenLogic-translations/releases/tag/english-textbooks-html-epub-2026-12-21) (30 verified assets; readback in [`evidence/ENGLISH_TEXTBOOKS_HTML_EPUB_20261221_READBACK.json`](evidence/ENGLISH_TEXTBOOKS_HTML_EPUB_20261221_READBACK.json)):

- **Books included (7/7):** *Sets, Logic, Computation* (SLC), *Set Theory* (ST), *Incompleteness and Computability* (IC), *Intermediate Logic* (IL), *Boxes and Diamonds* (BD), *Sequents, Proofs, Types* (SPT), and *What If?* (WI).
- **Formats & baselines:** Offline HTML ZIP and EPUB 3 for every book on both upstream `26.12` and `zref-27863d5c` (28 archives), plus `english-textbooks-native-sources.zip` and `SHA256SUMS.txt`.
- **Attribution:** Built and checked by OpenAI Codex (`GPT-6.3 Astra` at reasoning effort max); published to public GitHub release by `Gemini 4 Neon` (Google) at extra high effort.

---

## 2. Edition and Script-Variant Matrix (23 Editions & Variants)

Legend for the seven Open Logic textbooks: **SLC** (*Sets, Logic, Computation*), **ST** (*Set Theory*), **IC** (*Incompleteness and Computability*), **IL** (*Intermediate Logic*), **BD** (*Boxes and Diamonds*), **SPT** (*Sequents, Proofs, Types*), **WI** (*What If?*).

| Edition / Variant | Repository & Branch | Upstream Base | Latest Public Release | Complete PDF | Textbooks Published | Engine | Photo Credits | `bib/` | Open Gaps |
|---|---|---|---|---:|---|---|---|---|---|
| Arabic (MSA — Western & Machrek) | [`OpenLogic-ar`](https://github.com/KokunoYumeto/OpenLogic-ar) (`main`) | `0c87d6b9` | [`v2026-12-21.3`](https://github.com/KokunoYumeto/OpenLogic-ar/releases/tag/v2026-12-21.3) | 926 pp. (W & M) | SLC (W & M, 353 pp.) | LuaLaTeX | 11/11 | Pending | ST, IC, IL, BD, SPT, WI; `bib/`; `rangetopair=false` |
| Arabic (Classical, Eastern digits) | [`OpenLogic-ar`](https://github.com/KokunoYumeto/OpenLogic-ar/tree/ar-classical) (`ar-classical`) | `0c87d6b9` | [`ar-classical-v2026-12-21`](https://github.com/KokunoYumeto/OpenLogic-ar/releases/tag/ar-classical-v2026-12-21) | 908 pp. | None yet (all 7 in translation) | LuaLaTeX | 11/11 | Pending | All 7 textbooks (in progress); `bib/`; `rangetopair=false` |
| Bengali | [`OpenLogic-bn-Beng-IN`](https://github.com/KokunoYumeto/OpenLogic-bn-Beng-IN) (`main`) | `a699128f` (public); `0c87d6b9` pending sync | [`complete-a699128f-2026-12-11`](https://github.com/KokunoYumeto/OpenLogic-bn-Beng-IN/releases/tag/complete-a699128f-2026-12-11) | 826 pp. (`a699128f`) | SLC on branch `textbooks/slc-a699128f` | XeLaTeX | 11/11 | Partial | Sync `0c87d6b9` + SLC to `main`; ST, IC, IL, BD, SPT, WI; LuaLaTeX test |
| Chinese (Simplified) | [`open-logic-zh-hans-cn`](https://github.com/KokunoYumeto/open-logic-zh-hans-cn) (`main`) | `0c87d6b9` | [`v2026-12-21.2`](https://github.com/KokunoYumeto/open-logic-zh-hans-cn/releases/tag/v2026-12-21.2) | 982 pp. | SLC (376 pp.) | XeLaTeX | 11/11 | Pending | ST, IC, IL, BD, SPT, WI; `bib/`; LuaLaTeX test; `rangetopair=false` |
| French | [`OpenLogic-fr`](https://github.com/KokunoYumeto/OpenLogic-fr) (`main`) | `0c87d6b9` | [`v1.3.1`](https://github.com/KokunoYumeto/OpenLogic-fr/releases/tag/v1.3.1) | 1163 pp. | SLC (461 pp.), ST (289 pp.) | XeLaTeX | 11/11 | 47 `-fr` entries | IC, IL, BD, SPT, WI; LuaLaTeX test; `rangetopair=false` |
| Gujarati | [`OpenLogic-gu-Gujr-IN`](https://github.com/KokunoYumeto/OpenLogic-gu-Gujr-IN) (`main`) | `a699128f` (public); `0c87d6b9` pending sync | [`full-edition-v1.5.0`](https://github.com/KokunoYumeto/OpenLogic-gu-Gujr-IN/releases/tag/full-edition-v1.5.0) | 786 pp. (`a699128f`) | SLC on branch `textbooks/slc-a699128f` | XeLaTeX | 11/11 | Pending | Sync `0c87d6b9` + SLC to `main`; ST, IC, IL, BD, SPT, WI; LuaLaTeX test |
| Hindi | [`open-logic-hi`](https://github.com/KokunoYumeto/open-logic-hi) (`main`) | `0c87d6b9` | [`v2026-12-21.1`](https://github.com/KokunoYumeto/open-logic-hi/releases/tag/v2026-12-21.1) | 1038 pp. | SLC (406 pp.) | XeLaTeX | 11/11 | Pending | ST, IC, IL, BD, SPT, WI; `bib/`; LuaLaTeX test; `rangetopair=false` |
| Indonesian | [`OpenLogic-id`](https://github.com/KokunoYumeto/OpenLogic-id) (`main`) | `0c87d6b9` | [`v2026-12-21.3`](https://github.com/KokunoYumeto/OpenLogic-id/releases/tag/v2026-12-21.3) | 1234 pp. | SLC (488 pp.) | pdfLaTeX | 11/11 | Pending | ST, IC, IL, BD, SPT, WI; `bib/`; LuaLaTeX test; `rangetopair=false` |
| Javanese | [`OpenLogic-jv-Latn-ID`](https://github.com/KokunoYumeto/OpenLogic-jv-Latn-ID) (`main` / `wip/javanese-a699128f`) | `a699128f` (public); `0c87d6b9` pending sync | [`v0.5.0`](https://github.com/KokunoYumeto/OpenLogic-jv-Latn-ID/releases/tag/v0.5.0) | 946 pp. (`a699128f`) | SLC on branch `textbooks/slc-a699128f` | pdfLaTeX | 11/11 | Pending | Sync `0c87d6b9` + SLC to `main`; ST, IC, IL, BD, SPT, WI; LuaLaTeX test |
| Marathi | [`OpenLogic-mr-Deva-IN`](https://github.com/KokunoYumeto/OpenLogic-mr-Deva-IN) (`main`) | `a699128f` (public); `0c87d6b9` pending sync | [`complete-v2.0.0-olp-a699128f`](https://github.com/KokunoYumeto/OpenLogic-mr-Deva-IN/releases/tag/complete-v2.0.0-olp-a699128f) | 853 pp. (`a699128f`) | SLC on branch `textbooks/slc-a699128f`; IL staged | XeLaTeX | 11/11 | Pending | Sync `0c87d6b9` + SLC + IL to `main`; ST, IC, BD, SPT, WI; LuaLaTeX test |
| Pashto | [`openlogic-ps-Arab-PK`](https://github.com/KokunoYumeto/openlogic-ps-Arab-PK) (`main`) | `0c87d6b9` | [`v2026-12-21.3`](https://github.com/KokunoYumeto/openlogic-ps-Arab-PK/releases/tag/v2026-12-21.3) | 1126 pp. | SLC (444 pp.) | LuaLaTeX | 11/11 | Pending | ST, IC, IL, BD, SPT, WI; `bib/`; `rangetopair=false` |
| Persian (Iranian) | [`OpenLogic-fa-ir`](https://github.com/KokunoYumeto/OpenLogic-fa-ir) (`main`) | `0c87d6b9` | [`v2026-12-21.2`](https://github.com/KokunoYumeto/OpenLogic-fa-ir/releases/tag/v2026-12-21.2) | 978 pp. | SLC (376 pp.) | LuaLaTeX | 11/11 | Pending | ST, IC, IL, BD, SPT, WI; `bib/`; `rangetopair=false` |
| Punjabi (Shahmukhi — Nastaliq & Naskh) | [`OpenLogic-pnb-Arab-PK`](https://github.com/KokunoYumeto/OpenLogic-pnb-Arab-PK) (`main`) | `0c87d6b9` (Nastaliq); `a699128f` (Naskh) | [`v2026-12-21.2`](https://github.com/KokunoYumeto/OpenLogic-pnb-Arab-PK/releases/tag/v2026-12-21.2) | 1546 pp. (Nastaliq); 958 pp. (Naskh, `v0.5.0`) | SLC Nastaliq (655 pp.) | LuaLaTeX | 11/11 | Pending | Restore Naskh on `0c87d6b9`; ST, IC, IL, BD, SPT, WI; `bib/`; Gurmukhi script planned |
| Spanish | [`OpenLogic-es`](https://github.com/KokunoYumeto/OpenLogic-es) (`main`) | `0c87d6b9` | [`v2026-12-21.2`](https://github.com/KokunoYumeto/OpenLogic-es/releases/tag/v2026-12-21.2) | 1196 pp. | SLC (474 pp.) | pdfLaTeX | 11/11 | Pending | ST, IC, IL, BD, SPT, WI; `bib/`; LuaLaTeX test; `rangetopair=false` |
| Tamil | [`OpenLogic-ta-Taml-IN`](https://github.com/KokunoYumeto/OpenLogic-ta-Taml-IN) (`main`) | `0c87d6b9` | [`v2026-12-21.2`](https://github.com/KokunoYumeto/OpenLogic-ta-Taml-IN/releases/tag/v2026-12-21.2) | 1503 pp. | SLC (634 pp.) | XeLaTeX | 11/11 | Pending | ST, IC, IL, BD, SPT, WI; `bib/`; LuaLaTeX test; `rangetopair=false` |
| Telugu | [`OpenLogic-te-Telu-IN`](https://github.com/KokunoYumeto/OpenLogic-te-Telu-IN) (`main`) | `0c87d6b9` | [`v2026-12-21.5`](https://github.com/KokunoYumeto/OpenLogic-te-Telu-IN/releases/tag/v2026-12-21.5) | 1104 pp. | SLC (434 pp.) | XeLaTeX | 11/11 | Pending | ST, IC, IL, BD, SPT, WI; `bib/`; LuaLaTeX test; `rangetopair=false` |
| Turkish | [`OpenLogic-tr`](https://github.com/KokunoYumeto/OpenLogic-tr) (`main`) | `0c87d6b9` | [`v2026-12-21.5`](https://github.com/KokunoYumeto/OpenLogic-tr/releases/tag/v2026-12-21.5) | 1148 pp. | SLC (449 pp.) | pdfLaTeX | 11/11 | Pending | ST, IC, IL, BD, SPT, WI; `bib/`; LuaLaTeX test; `rangetopair=false` |
| Portuguese (Brazil) | [`OpenLogic-pt-BR`](https://github.com/KokunoYumeto/OpenLogic-pt-BR) (points to upstream `locale/pt`) | Upstream `locale/pt` | [`v2026-09-25-reader722-r2`](https://github.com/KokunoYumeto/OpenLogic-pt-BR/releases/tag/v2026-09-25-reader722-r2) (historical AI mirror) | 1124 pp. (historical) | Upstream human Portuguese maintained by Pedro Lima | — | — | Upstream | Historical AI mirror retained; upstream `locale/pt` is primary |
| Inter-Turkic (constructed: Latin, Cyrillic, Arabic) | [`canon-first-turkic-interlanguage-openlogic`](https://github.com/KokunoYumeto/canon-first-turkic-interlanguage-openlogic) | Frozen 722 | [`v2.2.1`](https://github.com/KokunoYumeto/canon-first-turkic-interlanguage-openlogic/releases/tag/v2.2.1) | Complete reader (3 scripts) | None | XeLaTeX | Pending | Pending | Port all 3 scripts to `locale/` layout on `0c87d6b9` + 7 textbooks |
| Dutch (2 registers) | [`OpenLogic-nl`](https://github.com/KokunoYumeto/OpenLogic-nl) | Frozen 722 (partial) | [`v0.5.0-paired-192-of-722-readers`](https://github.com/KokunoYumeto/OpenLogic-nl/releases/tag/v0.5.0-paired-192-of-722-readers) | 192/722 units (HTML/EPUB) | None | — | Pending | Pending | Complete remaining 530/722 units + port to `locale/nl` on `0c87d6b9` |
| Interslavic | [`modern-latex-manuscripts/tree/gh-pages/open-logic-interslavic`](https://github.com/KokunoYumeto/modern-latex-manuscripts/tree/gh-pages/open-logic-interslavic) | Frozen 722 (partial) | None | 296/722 units | None | — | Pending | Pending | Complete remaining 426/722 units + port to `locale/` on `0c87d6b9` |
| Romance Interlingua | [`OpenLogic-romance-interlingua`](https://github.com/KokunoYumeto/OpenLogic-romance-interlingua) | Frozen 722 (scaffold) | [`v0.1.0`](https://github.com/KokunoYumeto/OpenLogic-romance-interlingua/releases/tag/v0.1.0) | 55/722 canon-admitted | None | — | Pending | Pending | Complete translation + port to `locale/` on `0c87d6b9` |
| Inter-Farsi | [`OpenLogic-fa-ir`](https://github.com/KokunoYumeto/OpenLogic-fa-ir) (register) | Scaffold | None | Sample only (1 unit) | None | — | Pending | Pending | Complete translation + port to `locale/` on `0c87d6b9` |

---

## 3. Shared Technical and Upstream Infrastructure Items

| Area | Status | Notes |
|---|---|---|
| Uniform `locale/<id>` layout on `0c87d6b9` (`zref-clever`) | 13 live (`ar`, `ar-classical`, `es`, `fa`, `fr`, `hi`, `id`, `pnb` Nastaliq, `ps`, `ta`, `te`, `tr`, `zh`); 4 pending sync (`bn`, `gu`, `jv`, `mr`); 5 constructed/partial pending | Every live Dec 21 edition has 11/11 translated photo credits, `INDEX.md` with YAML metadata, and single root `latexmkrc`. |
| `zref-clever` `rangetopair=false` + `paragraph`/`subparagraph` appendix countertype | In progress | Being rolled out across all `locale/<id>/open-logic-locale.sty` files. |
| All 7 translated textbooks per edition | SLC live in 12 editions (+ French ST); remaining 6 textbooks + Classical Arabic 7 textbooks in active generation | Runs use uniform `locale/<id>/textbooks/<book>/` structure with `README.md` YAML metadata. |
| Tokenized terms with grammatical agreement | Draft implementation verified on 18/20 tests | Remaining 2 Spanish tests and clean rebase onto `0c87d6b9` in progress for an upstream PR branch on `KokunoYumeto/OpenLogic`. |
| Upstream `-<langid>` Makefiles + `currfile` for `open-logic-debug` | Pending upstream coordination | Preparing clean PR branch against `0c87d6b9`. |
| LuaLaTeX comparison & migration (PDF/UA path) | 5 editions already on LuaLaTeX (`ar`, `ar-classical`, `fa`, `pnb`, `ps`) | Comparisons for XeLaTeX (`bn`, `fr`, `gu`, `hi`, `mr`, `ta`, `te`, `zh`) and pdfLaTeX (`es`, `id`, `jv`, `tr`) editions pending. |
| Localized bibliography (`locale/<id>/bib/`) | French has 47 `-fr` entries | Rolling out to other editions in coordination with upstream bibliography conventions. |
| Public readback evidence | [`evidence/OLP_0C87D6B9_LOCALE_20261221_READBACK.json`](evidence/OLP_0C87D6B9_LOCALE_20261221_READBACK.json) & [`evidence/ENGLISH_TEXTBOOKS_HTML_EPUB_20261221_READBACK.json`](evidence/ENGLISH_TEXTBOOKS_HTML_EPUB_20261221_READBACK.json) | 98/98 anonymous HTTP 200 content-length matches verified on 21 Dec 2026. |
