# Tools for the translations of the Open Logic Text

The programs with which the translations of the [Open Logic Text](https://openlogicproject.org/) and of its seven textbooks are made, built and converted. The books themselves: [all languages on one page](https://openmaths.org/editions/open-logic/), or the [list of repositories](../README.md).

## Tools

| Tool | What it does |
| --- | --- |
| [olp2web](olp2web-2026-12-24.3.zip) (ZIP) | Converts a textbook to HTML and EPUB, from the English source or from a translation in `locale/`, on Linux and Windows: formulas as MathML, proofs and diagrams with descriptions in words, pages from right to left where the language runs that way. The pages have the frames, tints and colours of the printed book; the EPUB holds each proof once, with the numbered lines on pages at the end; on a telephone wide formulas and proofs become small enough for the screen. Citations and the list of works, with `biblatex` or natbib, read as in the PDF. It has the phrases, rule names and picture descriptions for English and all 23 translations (Arabic, Dutch and Hindi each in two versions, Punjabi in both scripts); `olp2web/README.md` says how to run it and what a further language needs, `CHANGES.md` what is new. `tools/wordcheck.py` compares the words that the converter brings along for a language with the text and the glossary of its edition. Made with it: the [seven English textbooks](https://github.com/KokunoYumeto/OpenLogic-translations/releases/tag/english-textbooks-html-epub-2026-12-23.3) and, in the newest release of each translation, its seven textbooks (`<book>-html-<language>.zip`, `<book>-<language>.epub`). |
| [locale-textbooks](locale-textbooks/) | Makes the translated textbooks in `locale/<id>/textbooks/` as `LOCALIZATION.md` describes them, from the English book, the translated chapters and the translated texts of the book itself (preface, summaries, glossary); then builds, checks and releases them. |
| [minimal-layout](minimal-layout/) | Turns a translation in another layout into a repository in the project's localization layout, with `README.md`, `INDEX.md`, `latexmkrc` and the reference commands of zref-clever; and compares a translation with the English text: formulas, tokens, commands, length of paragraphs. |
| [bibliography-words](bibliography-words/) | The words and notes of the bibliography in 17 languages. [biblatex/](bibliography-words/biblatex/) has them, with Portuguese, for `biblatex`, which the project uses since 22 December ([#496](https://github.com/OpenLogicProject/OpenLogic/pull/496)): append the file to `open-logic-locale.sty` of the translation. The files beside it are the earlier form, for natbib. The Arabic, Persian, Pashto and Punjabi editions keep their list of works in English, so theirs are only for citations. The Chinese one has only the notes. |
| [page-check](page-check/) | The page check of the French edition after Pedro Sá de Lima’s protocol (December 2026): the report, the list of all pages, and the programs that pair and measure the pages of two builds; with a protocol of one LaTeX run that shows where the end-of-proof marks go. |
| [olpkit](../olpkit/) | Keeps the map from the English source files to the units of a translation, plans the update when the English text changes, records which revision an edition follows, and compares the TeX structure of a translation with the English. |

## Pull requests to the Open Logic Project

These parts belong in the project's own repository, [OpenLogicProject/OpenLogic](https://github.com/OpenLogicProject/OpenLogic). All of them were merged on 22 December 2026, except #488, which #496 replaced.

| Pull request | What it does | Earlier version here |
| --- | --- | --- |
| [#486](https://github.com/OpenLogicProject/OpenLogic/pull/486) | Four signed formulas in the tableaux of the propositional provability chapter: sign and formula as two arguments | |
| [#487](https://github.com/OpenLogicProject/OpenLogic/pull/487) | Tokens agree with articles and other words, and can have further forms | the agreement packages |
| [#488](https://github.com/OpenLogicProject/OpenLogic/pull/488) | Words and notes of the bibliography from the localization file, with natbib (closed) | |
| [#489](https://github.com/OpenLogicProject/OpenLogic/pull/489) | Fonts of a localization in one file, `open-logic-fonts.sty`; [fonts2sty.py](minimal-layout/fonts2sty.py) moves a translation to it | |
| [#490](https://github.com/OpenLogicProject/OpenLogic/pull/490) | The debug version finishes: a label moved into its caption | |
| [#491](https://github.com/OpenLogicProject/OpenLogic/pull/491) | One heading with `\printtoken` instead of the `!!` shorthand, for running heads and bookmarks | |
| [#492](https://github.com/OpenLogicProject/OpenLogic/pull/492) | `misc/locales`: get, build, and list the translations | olpbuild, for the translations |
| [#494](https://github.com/OpenLogicProject/OpenLogic/pull/494) | Corrections to the samples for localizations and to the list of translations | |
| [#495](https://github.com/OpenLogicProject/OpenLogic/pull/495) | The Enderton course builds: `numbered=false` for its axioms | |
| [#496](https://github.com/OpenLogicProject/OpenLogic/pull/496) | The bibliography with `biblatex` ([#493](https://github.com/OpenLogicProject/OpenLogic/issues/493)): the words, the citations and the form of page numbers come in the language of the translation | |
| [#497](https://github.com/OpenLogicProject/OpenLogic/pull/497) | `LOCALIZATION.md`: the heading of the bibliography, for languages `biblatex` has no file for | |

The words of the bibliography for the Portuguese edition: [OpenLogicProject/OpenLogic-pt#24](https://github.com/OpenLogicProject/OpenLogic-pt/pull/24), open.

Corrections of the English text, one pull request for each part of the book: [#470](https://github.com/OpenLogicProject/OpenLogic/pull/470) to [#484](https://github.com/OpenLogicProject/OpenLogic/pull/484). [#471](https://github.com/OpenLogicProject/OpenLogic/pull/471) (proofs and induction) and [#478](https://github.com/OpenLogicProject/OpenLogic/pull/478) (second-order logic) were merged on 23 December 2026; the others are open.

## Earlier versions

Packages of November and December 2026 that the tools and pull requests above replace are described in [EARLIER_VERSIONS.md](EARLIER_VERSIONS.md).

## Credits and terms

The [Open Logic Project authors and contributors](https://github.com/OpenLogicProject/OpenLogic) provide the source text under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The individual books and translations retain their named contributors, licence notices and source attributions. Matthew Leadbeater’s [portraits](https://github.com/OpenLogicProject/portraits) are under CC BY-NC 4.0. [Photographs](https://github.com/OpenLogicProject/photos) and fonts have separate terms.

The tools were made by AI. The converter olp2web, the packages under "Earlier versions" and their language work: GPT-6 Astra (ChatGPT Pro mode); the code incorporates work from the Indonesian and Persian converters. The converter was extended by GPT-6.3 Astra (OpenAI, reasoning effort max) and, in the versions of 22 to 24 December, by Claude Opus 5.6 (Anthropic, effort max); the phrases, rule names and picture descriptions of the translations are by Claude Opus 5.6 (Anthropic, most of them at effort extra high), from English descriptions by GPT-6 Astra and GPT-6.3 Astra. The generators of the Bengali, Gujarati, Javanese and Marathi editions, the pull requests above, the bibliography words and the page check: Claude Opus 5.6 (Anthropic, effort max). locale-textbooks and the other generators in minimal-layout: Claude Opus 5.5 (Anthropic, effort max). See the [attribution and dependency notices](NOTICE.md), the [licence of the code](LICENSE_CODE.txt), CC0 1.0, and the font and MathJax notices in the converter. This documentation is CC0 1.0 too. [SHA-256 checksums](SHA256SUMS.txt) identify these files.
