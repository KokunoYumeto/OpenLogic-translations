# Open Logic translations: what there is, and how to use it

**State of 23 December 2026.** The [Open Logic Text](https://openlogicproject.org/) and its seven textbooks in 21 complete editions. All of them were made by AI; each repository says which models did what. Their releases follow Richard Zach's English of the morning of 23 December 2026 (the exact revision is in the table). The repositories are a little ahead of them: all 21 have the two sentences of [#500](https://github.com/OpenLogicProject/OpenLogic/pull/500), and Arabic (both), Bengali, Dutch (both), Gujarati, Hindi (everyday), Javanese, Marathi, Persian and Urdu also have [#474](https://github.com/OpenLogicProject/OpenLogic/pull/474), so they follow [`1e06e297`](https://github.com/OpenLogicProject/OpenLogic/tree/1e06e2971852f07bdf23116ed981ad50ede6f7f4). The rest, and what is merged from now on, comes in the next round.

[Choose a language](https://kokunoyumeto.github.io/OpenLogic-translations/) · [All languages on one page, with download links](https://openmaths.org/editions/open-logic/) · [The English textbooks as web pages and EPUB](https://github.com/KokunoYumeto/OpenLogic-translations/releases/tag/english-textbooks-html-epub-2026-12-23.3)

**From 24 to 30 December 2026 we may not be able to answer or to change anything.** What is on this page is finished and can be used without us. An issue or a comment you write in the meantime will be read afterwards.

1. [Get and build the translations](#1-get-and-build-the-translations)
2. [The editions](#2-the-editions)
3. [How they were checked](#3-how-they-were-checked)
4. [When the English text changes](#4-when-the-english-text-changes)
5. [Corrections of the English text](#5-corrections-of-the-english-text)
6. [What is not good yet](#6-what-is-not-good-yet)
7. [Tools, and other languages](#7-tools-and-other-languages)

## 1. Get and build the translations

In an up-to-date checkout of [Open Logic](https://github.com/OpenLogicProject/OpenLogic) (all editions are in its table `locale/repositories.tsv` since 23 December 2026), with [photos](https://github.com/OpenLogicProject/photos) and [portraits](https://github.com/OpenLogicProject/portraits) in `assets/`:

```sh
misc/locales get fr      # an id from the table below, or several; without an id: all of them
misc/locales build fr    # the complete text, the seven textbooks and the index pages
misc/locales readme      # puts the links to what has been built into locale/README.md
```

On 23 December 2026 we ran `get` and `build` for all 21 editions with TeX Live 2026 on Linux ([the first round](https://github.com/KokunoYumeto/OpenLogic/actions/runs/51372056678), [everyday Hindi after a repair](https://github.com/KokunoYumeto/OpenLogic/actions/runs/51375050267), [Arabic, Persian and Urdu once more](https://github.com/KokunoYumeto/OpenLogic/actions/runs/51385732623)). In every one of them all 23 PDFs came out (the complete text, its debug version, and the seven textbooks for the screen, for printing and with a cover), with the index pages, without an error and without an open reference. An edition takes from 20 minutes to an hour and a half there, Classical Arabic two and a half hours.

You need TeX Live 2026, pandoc and ImageMagick. A single chapter: `latexmk -r ../../../latexmkrc completeness` in `locale/<id>/content/first-order-logic/completeness`.

If you only want the finished files: each release below has the complete text and every textbook as PDF for the screen and for printing, with a cover.

## 2. The editions

Each edition has the whole text (722 files) and the seven textbooks **SLC** (*Sets, Logic, Computation*), **ST** (*Set Theory*), **IC** (*Incompleteness and Computability*), **IL** (*Intermediate Logic*), **BD** (*Boxes and Diamonds*), **SPT** (*Sequents, Proofs, Types*) and **WI** (*What If?*). The numbers are pages (of the screen editions). "English" is the revision that the release follows.

| Edition | Repository (branch, folder) | English | Newest release | Complete text | Textbooks | Formats | Engine | Notes |
|---|---|---|---|---|---|---|---|---|
| Arabic (modern standard) | [`OpenLogic-ar`](https://github.com/KokunoYumeto/OpenLogic-ar) (`main`, `locale/ar`) | `dd0d6454` | [`v2026-12-23.2`](https://github.com/KokunoYumeto/OpenLogic-ar/releases/tag/v2026-12-23.2) | 927 and 929 | SLC 352, ST 217, IC 266, IL 436, BD 272, SPT 308, WI 297 | PDF, EPUB, web pages | LuaLaTeX | Every book with Western digits and with Eastern Arabic digits (`…-machrek-…`). |
| Arabic (classical) | [`OpenLogic-ar`](https://github.com/KokunoYumeto/OpenLogic-ar/tree/ar-classical) (`ar-classical`, `locale/ar-classical`) | `dd0d6454` | [`ar-classical-v2026-12-23.2`](https://github.com/KokunoYumeto/OpenLogic-ar/releases/tag/ar-classical-v2026-12-23.2) | 915 | SLC 338, ST 212, IC 263, IL 423, BD 266, SPT 307, WI 291 | PDF, EPUB, web pages | LuaLaTeX | Arabic letters and digits in all formulas. |
| Bengali | [`OpenLogic-bn-Beng-IN`](https://github.com/KokunoYumeto/OpenLogic-bn-Beng-IN) (`main`, `locale/bn`) | `dd0d6454` | [`v2026-12-23.4`](https://github.com/KokunoYumeto/OpenLogic-bn-Beng-IN/releases/tag/v2026-12-23.4) | 1,042 | SLC 405, ST 251, IC 308, IL 505, BD 302, SPT 341, WI 332 | PDF, EPUB, web pages | XeLaTeX |  |
| Chinese (simplified) | [`open-logic-zh-hans-cn`](https://github.com/KokunoYumeto/open-logic-zh-hans-cn) (`main`, `locale/zh`) | `dd0d6454` | [`v2026-12-23.2`](https://github.com/KokunoYumeto/open-logic-zh-hans-cn/releases/tag/v2026-12-23.2) | 974 | SLC 370, ST 227, IC 275, IL 457, BD 277, SPT 320, WI 307 | PDF, EPUB, web pages | LuaLaTeX |  |
| Dutch (everyday) | [`OpenLogic-nl`](https://github.com/KokunoYumeto/OpenLogic-nl) (`main`, `locale/nl-gewoon`) | `dd0d6454` | [`v2026-12-23.3`](https://github.com/KokunoYumeto/OpenLogic-nl/releases/tag/v2026-12-23.3) | 1,174 | SLC 454, ST 283, IC 343, IL 566, BD 341, SPT 386, WI 376 | PDF, EPUB, web pages (the complete text too) | pdfLaTeX | A page to read before each chapter. |
| Dutch (academic) | [`OpenLogic-nl`](https://github.com/KokunoYumeto/OpenLogic-nl/tree/nl) (`nl`, `locale/nl`) | `dd0d6454` | [`v2026-12-23.3`](https://github.com/KokunoYumeto/OpenLogic-nl/releases/tag/v2026-12-23.3) | 1,198 | SLC 463, ST 287, IC 350, IL 582, BD 339, SPT 385, WI 372 | PDF, EPUB, web pages (the complete text too) | pdfLaTeX |  |
| French | [`OpenLogic-fr`](https://github.com/KokunoYumeto/OpenLogic-fr) (`main`, `locale/fr`) | `dd0d6454` | [`v1.7.0`](https://github.com/KokunoYumeto/OpenLogic-fr/releases/tag/v1.7.0) | 1,169 | SLC 461, ST 288, IC 353, IL 583, BD 339, SPT 391, WI 374 | PDF, EPUB, web pages | LuaLaTeX |  |
| Gujarati | [`OpenLogic-gu-Gujr-IN`](https://github.com/KokunoYumeto/OpenLogic-gu-Gujr-IN) (`main`, `locale/gu`) | `dd0d6454` | [`v2026-12-23.1`](https://github.com/KokunoYumeto/OpenLogic-gu-Gujr-IN/releases/tag/v2026-12-23.1) | 1,037 | SLC 404, ST 251, IC 307, IL 506, BD 301, SPT 344, WI 333 | PDF, EPUB, web pages | XeLaTeX |  |
| Hindi (formal) | [`open-logic-hi`](https://github.com/KokunoYumeto/open-logic-hi) (`main`, `locale/hi`) | `dd0d6454` | [`v2026-12-23.2`](https://github.com/KokunoYumeto/open-logic-hi/releases/tag/v2026-12-23.2) | 1,036 | SLC 407, ST 247, IC 306, IL 506, BD 299, SPT 340, WI 330 | PDF, EPUB, web pages | XeLaTeX |  |
| Hindi (everyday) | [`OpenLogic-hi-bolchal`](https://github.com/KokunoYumeto/OpenLogic-hi-bolchal) (`main`, `locale/hi-bolchal`) | `dd0d6454` | [`v2026-12-23.2`](https://github.com/KokunoYumeto/OpenLogic-hi-bolchal/releases/tag/v2026-12-23.2) | 1,063 | SLC 417, ST 255, IC 312, IL 516, BD 314, SPT 353, WI 344 | PDF, EPUB, web pages (the complete text too) | XeLaTeX | A page to read before each chapter. |
| Indonesian | [`OpenLogic-id`](https://github.com/KokunoYumeto/OpenLogic-id) (`main`, `locale/id`) | `dd0d6454` | [`v2026-12-23.2`](https://github.com/KokunoYumeto/OpenLogic-id/releases/tag/v2026-12-23.2) | 1,233 | SLC 488, ST 298, IC 364, IL 605, BD 349, SPT 400, WI 386 | PDF, EPUB, web pages | pdfLaTeX |  |
| Javanese | [`OpenLogic-jv-Latn-ID`](https://github.com/KokunoYumeto/OpenLogic-jv-Latn-ID) (`main`, `locale/jv`) | `dd0d6454` | [`v2026-12-23.4`](https://github.com/KokunoYumeto/OpenLogic-jv-Latn-ID/releases/tag/v2026-12-23.4) | 1,187 | SLC 461, ST 282, IC 348, IL 577, BD 338, SPT 384, WI 369 | PDF, EPUB, web pages | pdfLaTeX |  |
| Marathi | [`OpenLogic-mr-Deva-IN`](https://github.com/KokunoYumeto/OpenLogic-mr-Deva-IN) (`main`, `locale/mr`) | `dd0d6454` | [`v2026-12-23.1`](https://github.com/KokunoYumeto/OpenLogic-mr-Deva-IN/releases/tag/v2026-12-23.1) | 1,042 | SLC 405, ST 247, IC 308, IL 507, BD 304, SPT 342, WI 333 | PDF, EPUB, web pages | XeLaTeX |  |
| Pashto | [`openlogic-ps-Arab-PK`](https://github.com/KokunoYumeto/openlogic-ps-Arab-PK) (`main`, `locale/ps`) | `dd0d6454` | [`v2026-12-23.2`](https://github.com/KokunoYumeto/openlogic-ps-Arab-PK/releases/tag/v2026-12-23.2) | 1,126 | SLC 441, ST 267, IC 332, IL 543, BD 322, SPT 365, WI 353 | PDF, EPUB, web pages | LuaLaTeX |  |
| Persian | [`OpenLogic-fa-ir`](https://github.com/KokunoYumeto/OpenLogic-fa-ir) (`main`, `locale/fa`) | `dd0d6454` | [`v2026-12-23.2`](https://github.com/KokunoYumeto/OpenLogic-fa-ir/releases/tag/v2026-12-23.2) | 979 | SLC 375, ST 231, IC 279, IL 467, BD 286, SPT 325, WI 316 | PDF, EPUB, web pages | LuaLaTeX |  |
| Punjabi (Shahmukhi) | [`OpenLogic-pnb-Arab-PK`](https://github.com/KokunoYumeto/OpenLogic-pnb-Arab-PK) (`main`, `locale/pnb`) | `8d13b509` | [`v2026-12-23.1`](https://github.com/KokunoYumeto/OpenLogic-pnb-Arab-PK/releases/tag/v2026-12-23.1) | 1,539 and 1,193 | SLC 653, ST 396, IC 489, IL 810, BD 458, SPT 507, WI 503 | PDF, EPUB, web pages | LuaLaTeX | Every book in Nastaliq and in Naskh (`…-naskh-…`). |
| Spanish | [`OpenLogic-es`](https://github.com/KokunoYumeto/OpenLogic-es) (`main`, `locale/es`) | `dd0d6454` | [`v2026-12-23.2`](https://github.com/KokunoYumeto/OpenLogic-es/releases/tag/v2026-12-23.2) | 1,196 | SLC 474, ST 283, IC 353, IL 586, BD 340, SPT 391, WI 375 | PDF, EPUB, web pages | pdfLaTeX |  |
| Tamil | [`OpenLogic-ta-Taml-IN`](https://github.com/KokunoYumeto/OpenLogic-ta-Taml-IN) (`main`, `locale/ta`) | `dd0d6454` | [`v2026-12-23.1`](https://github.com/KokunoYumeto/OpenLogic-ta-Taml-IN/releases/tag/v2026-12-23.1) | 1,500 | SLC 631, ST 380, IC 473, IL 796, BD 449, SPT 493, WI 487 | PDF, EPUB, web pages | XeLaTeX |  |
| Telugu | [`OpenLogic-te-Telu-IN`](https://github.com/KokunoYumeto/OpenLogic-te-Telu-IN) (`main`, `locale/te`) | `dd0d6454` | [`v2026-12-23.3`](https://github.com/KokunoYumeto/OpenLogic-te-Telu-IN/releases/tag/v2026-12-23.3) | 1,101 | SLC 435, ST 264, IC 332, IL 543, BD 319, SPT 364, WI 352 | PDF, EPUB, web pages | XeLaTeX |  |
| Turkish | [`OpenLogic-tr`](https://github.com/KokunoYumeto/OpenLogic-tr) (`main`, `locale/tr`) | `dd0d6454` | [`v2026-12-23.2`](https://github.com/KokunoYumeto/OpenLogic-tr/releases/tag/v2026-12-23.2) | 1,149 | SLC 449, ST 275, IC 339, IL 561, BD 324, SPT 368, WI 359 | PDF, EPUB, web pages | pdfLaTeX |  |
| Urdu (everyday) | [`OpenLogic-ur`](https://github.com/KokunoYumeto/OpenLogic-ur) (`main`, `locale/ur`) | `dd0d6454` | [`v2026-12-23.1`](https://github.com/KokunoYumeto/OpenLogic-ur/releases/tag/v2026-12-23.1) | 1,606 | SLC 661, ST 399, IC 498, IL 830, BD 478, SPT 531, WI 524 | PDF, EPUB, web pages (the complete text too) | LuaLaTeX | A page to read before each chapter. |

## 3. How they were checked

- **Read beside the English.** Between 22 and 23 December every edition but the Urdu was read from beginning to end next to Richard Zach's text, sentence by sentence, by other runs of a model than those that had translated it: Chinese, French, Hindi (formal), Indonesian, Pashto, Punjabi, Spanish, Tamil, Telugu and Turkish by Claude Opus 5.5 (Anthropic, effort extra high); Arabic (both), Bengali, Dutch (both), Gujarati, Hindi (everyday), Javanese, Marathi and Persian by Claude Opus 5.6 (Anthropic, effort high and extra high). What they found was corrected: between a few hundred and some five thousand places in an edition. The Urdu was made from the everyday Hindi; it was read whole as Urdu, and the introductions, the history and all explanations beside the English.
- **How much such a reading finds.** In five of these readings we had put in errors on purpose, 426 in all. 410 were found. So expect that errors are left.
- **They print what the English prints.** We do not correct Richard Zach's text in a translation, and there are no notes of ours in the books. Corrections of the English go to him as pull requests (section 5).
- **Every PDF** was built without errors and without open references, and the pages with lines that run far into the margin were looked at.
- **No person who knows the language has read an edition in full.** That is the most useful thing anyone could do for them, even for a single chapter.

## 4. When the English text changes

- The folder `content/` of an edition has the same files as `content/` of the English text, so a change in an English file belongs in the file of the same name. The README of an edition names the revision it follows. What has changed in the English since then: `git diff <revision>..master -- content textbooks`, for example with `1e06e297`.
- We follow after a group of merges, all editions in one round. Until then an edition keeps saying which revision it follows, in its README and here. An older translation still builds with a newer Open Logic, as long as the names of the files stay the same.
- You can also change a translation yourself: pull requests to an edition are welcome, and everything is under CC BY 4.0.

## 5. Corrections of the English text

Our pull requests with corrections, one for each part of the book, are in [OpenLogicProject/OpenLogic](https://github.com/OpenLogicProject/OpenLogic/pulls). Open on the evening of 23 December: #470, #472, #473, #475 to #477, #479 to #484, and #499 (derivations in the axiomatic systems consist of sentences, as Richard Zach asked in #474).

- **In any order.** On 23 December all of them, with #474 and #500, were merged into `dd0d6454` in three different orders: no conflict, and always the same text. The complete text then builds without an error (1,126 pages).
- **Where to look first.** Each of them but #499 opens with "What matters most here": the definitions, statements and proofs that are wrong as printed, and exercises that cannot be solved. The complete list follows below it, file by file, with reasons.
- **Take what you like.** Maintainers may change our branches directly. What you do not want can simply be left out; we follow whatever is merged.

Merged on 22 and 23 December: #471, #474, #478 and #500 (corrections), #486, #487, #489 to #492, #494 to #498 and #501 (words of a language, fonts, the bibliography with biblatex, `misc/locales` and its table).

## 6. What is not good yet

- **Terms.** `TERMS.tsv` in each repository lists the technical terms; French keeps its own under `provenance/`. For Dutch (nearly all), Hindi (both), Javanese, Pashto, Punjabi, Tamil, Telugu and Urdu it says for each term where it comes from; for Arabic, Bengali, Gujarati, Marathi and Persian only for some; for Chinese, Indonesian, Spanish and Turkish not yet. If a term sounds wrong to you, that is the place to start.
- **Works cited.** Where a cited work has been published in the language of an edition, the bibliography names that translation: in Arabic, Bengali, Chinese, Dutch, French, Hindi, Indonesian, Marathi, Persian, Spanish and Turkish. For the other languages we found none, or have not looked yet (Urdu).
- **Arabic, Pashto, Persian, Punjabi and Urdu: displayed formulas with words in them.** Until the evening of 23 December, a formula among the words of a displayed formula was partly printed back to front ("17" as "71"), and a word such as "if" could stand on the wrong side of its formula. In the newest releases of Arabic, Persian and Urdu this is repaired. For Pashto and Punjabi it is repaired in the repositories; their releases up to Pashto `v2026-12-23.2` and Punjabi `v2026-12-23.1` still have it. 
- **Web pages and EPUB.** Nobody who works with a screen reader has tried them.
- **Everyday Dutch, Hindi and Urdu.** They are new, and nobody has done this for these texts before. Whether they read well is for people who speak the language to say; [more about them](everyday-language/).

## 7. Tools, and other languages

[olp2web, locale-textbooks, minimal-layout, bibliography-words, olpkit](textbook-editions/README.md): the programs with which the web pages, the textbooks and the repositories are made, free for any use (CC0 1.0). [How an edition is updated with olpkit](MAINTAINING.md).

The [English textbooks as web pages and EPUB](https://github.com/KokunoYumeto/OpenLogic-translations/releases/tag/english-textbooks-html-epub-2026-12-23.3) have 16 files. All 951 files of the releases in the table, and these, were downloaded without signing in and compared by size and checksum: [editions](evidence/OLP_LOCALES_20261223_READBACK.json), [English](evidence/ENGLISH_TEXTBOOKS_HTML_EPUB_20261223_3_READBACK.json).

Not complete, or not ours:

- **Portuguese (Brazil):** [OpenLogic-pt](https://github.com/OpenLogicProject/OpenLogic-pt), by Pedro Sá de Lima and KokunoYumeto, in the project's own repository. Our [earlier version](https://github.com/KokunoYumeto/OpenLogic-pt-BR) is not continued.
- **Inter-Turkic**, a constructed language between the Turkic languages, in Latin, Cyrillic and Arabic script: a [first version to try out](https://github.com/KokunoYumeto/canon-first-turkic-interlanguage-openlogic); 193 sections are complete, the other 529 are summaries.
- **Interslavic:** [296 of the 722 files](https://github.com/KokunoYumeto/modern-latex-manuscripts/tree/gh-pages/open-logic-interslavic).
- **Interlingua:** [a provisional text](https://github.com/KokunoYumeto/OpenLogic-romance-interlingua); 55 of the 722 files have been checked.

Punjabi in Gurmukhi, the script used in India, is being prepared.
