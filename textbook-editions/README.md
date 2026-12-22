# Open Logic textbook sources and localization tools

**Development sources.** For current readers, see the [published translations and course books](https://kokunoyumeto.github.io/OpenLogic-translations/).

## Pull requests to the Open Logic Project

These parts are now pull requests to [OpenLogicProject/OpenLogic](https://github.com/OpenLogicProject/OpenLogic), made for its master of 21 December 2026 ([5a6d2c53](https://github.com/OpenLogicProject/OpenLogic/tree/5a6d2c530aa441d9d94c8f0c15bdcd2a2c32f90c)). They can be merged in any order. Use them instead of the older packages below.

| Pull request | What it does | Replaces here |
| --- | --- | --- |
| [#487](https://github.com/OpenLogicProject/OpenLogic/pull/487) | Tokens agree with articles and other words, and can have further forms | the agreement packages |
| [#488](https://github.com/OpenLogicProject/OpenLogic/pull/488) | Words and notes of the bibliography come from the localization file | |
| [#489](https://github.com/OpenLogicProject/OpenLogic/pull/489) | Fonts of a localization in one file, `open-logic-fonts.sty` | |
| [#490](https://github.com/OpenLogicProject/OpenLogic/pull/490) | The debug version finishes: a label moved into its caption | |
| [#492](https://github.com/OpenLogicProject/OpenLogic/pull/492) | `misc/locales`: get, build, and list the translations | olpbuild, for the translations |

[bibliography-words](bibliography-words/) has the words for #488 in our languages: append the file to `open-logic-locale.sty` of the translation. The Arabic, Persian, Pashto and Punjabi editions keep their list of works in English, so theirs are only for citations. The Chinese one has only the notes.

The current sources of the translations are the main branches of their repositories. The patches under "Translation sources" belong to earlier versions.

## Textbooks

These source selections come from [The Open Logic Project](https://openlogicproject.org/). Each book has its own organization, introductory material and publication settings. The seven English titles use [Open Logic 26.12](https://github.com/OpenLogicProject/OpenLogic/tree/b540f0311043b6479df3f1ad652ace5c6001443f) and an alternative [reference-system development version](https://github.com/OpenLogicProject/OpenLogic/tree/27863d5c8e862b49fd1517d4837a607a5db522e2). Select one base for a build.

| Book | Authors | Source for 26.12 | Development source |
| --- | --- | --- | --- |
| Boxes and Diamonds | Richard Zach | [TeX](https://github.com/OpenLogicProject/OpenLogic/tree/b540f0311043b6479df3f1ad652ace5c6001443f/textbooks/boxes-and-diamonds) | [TeX](https://github.com/OpenLogicProject/OpenLogic/tree/27863d5c8e862b49fd1517d4837a607a5db522e2/textbooks/boxes-and-diamonds) |
| Incompleteness and Computability | Richard Zach | [TeX](https://github.com/OpenLogicProject/OpenLogic/tree/b540f0311043b6479df3f1ad652ace5c6001443f/textbooks/incompleteness-computability) | [TeX](https://github.com/OpenLogicProject/OpenLogic/tree/27863d5c8e862b49fd1517d4837a607a5db522e2/textbooks/incompleteness-computability) |
| Intermediate Logic | Michael Hallett and Richard Zach | [TeX](https://github.com/OpenLogicProject/OpenLogic/tree/b540f0311043b6479df3f1ad652ace5c6001443f/textbooks/intermediate-logic) | [TeX](https://github.com/OpenLogicProject/OpenLogic/tree/27863d5c8e862b49fd1517d4837a607a5db522e2/textbooks/intermediate-logic) |
| Sequents, Proofs, Types | Richard Zach | [TeX](https://github.com/OpenLogicProject/OpenLogic/tree/b540f0311043b6479df3f1ad652ace5c6001443f/textbooks/sequents-proofs-types) | [TeX](https://github.com/OpenLogicProject/OpenLogic/tree/27863d5c8e862b49fd1517d4837a607a5db522e2/textbooks/sequents-proofs-types) |
| Set Theory | Tim Button | [TeX](https://github.com/OpenLogicProject/OpenLogic/tree/b540f0311043b6479df3f1ad652ace5c6001443f/textbooks/set-theory) | [TeX](https://github.com/OpenLogicProject/OpenLogic/tree/27863d5c8e862b49fd1517d4837a607a5db522e2/textbooks/set-theory) |
| Sets, Logic, Computation | Richard Zach | [TeX](https://github.com/OpenLogicProject/OpenLogic/tree/b540f0311043b6479df3f1ad652ace5c6001443f/textbooks/sets-logic-computation) | [TeX](https://github.com/OpenLogicProject/OpenLogic/tree/27863d5c8e862b49fd1517d4837a607a5db522e2/textbooks/sets-logic-computation) |
| What If? | Audrey Yap and Richard Zach | [TeX](https://github.com/OpenLogicProject/OpenLogic/tree/b540f0311043b6479df3f1ad652ace5c6001443f/textbooks/what-if) | [TeX](https://github.com/OpenLogicProject/OpenLogic/tree/27863d5c8e862b49fd1517d4837a607a5db522e2/textbooks/what-if) |

## Working with the tools

Each archive includes a patch, the corresponding files for inspection and their manifest. Use an isolated copy of the matching English source. Check each patch against that copy before applying it. The two agreement packages target different English sources.

| Source archive | Purpose |
| --- | --- |
| [olp2web, 22 December 2026](olp2web-2026-12-22.zip) | **Current version.** Converts a textbook to HTML and EPUB, on Linux and Windows, from the English source or a translation in `locale/`. It has the phrases, rule names and picture descriptions for English, Bengali, Gujarati, Javanese and Marathi. Start with `olp2web/README.md`; `CHANGES.md` lists what is new. Made with it: the [seven English textbooks](https://github.com/KokunoYumeto/OpenLogic-translations/releases/tag/english-textbooks-html-epub-2026-12-22). |
| [olp2web, first version](olp2web.zip) | The converter as it was in early December 2026, as a patch with the corresponding files. See `files/doc/HTML_EPUB.md` and `files/olp2web/README.md`. |
| [olpbuild](olpbuild.zip) | Discover and build English and translated targets, then generate a catalogue. See `files/doc/BUILD.md`. For the translations, #492 does this with the project's own Makefiles. |
| [Agreement for 26.12](agreement-26.12.zip) | Token forms for the tagged release. **Replaced by #487.** |
| [Agreement for the reference-system branch](agreement-zref.zip) | Token forms with the language and case conventions used by zref-clever. **Replaced by #487.** |
| [French and Spanish agreement](agreement/) | Source mappings for the localized forms. Each depends on a specific version of the corresponding translation. **Replaced by #487.** |

The [base files](bases/) describe the original source variants. The later [English master](https://github.com/OpenLogicProject/OpenLogic/tree/a699128f273f258ed289b7219c29db3a037c4877) and [zref](https://github.com/OpenLogicProject/OpenLogic/tree/bc13d531d748077d2fe6f2047d0c74bbbeab17ba) revisions have their own source histories. The reference patches below were prepared for earlier localization files. Compare their input text against the linked revisions before using them.

## Translation sources

The [French reference edition](https://github.com/KokunoYumeto/OpenLogic-fr/tree/db04c1be2f57c896132470e7bfb1609785eaf769) and [French main edition](https://github.com/KokunoYumeto/OpenLogic-fr/tree/8d7c018d399ef9691f1a02a28052f6cd6aaf51bd) are separate. The [French supplements](references/fr/) are numbered in application order. The equation names must precede the full reference-name definitions.

| Edition | Translation source | Reference definitions and usage |
| --- | --- | --- |
| Arabic, Modern Standard | [a13be679](https://github.com/KokunoYumeto/OpenLogic-ar/tree/a13be679a4dd8894e466eb7f59126a5bbad2fdab) | [ar](references/ar.patch) |
| Arabic, classical register | [14e6c263](https://github.com/KokunoYumeto/OpenLogic-ar/tree/14e6c263d84a43d359f021c11c73e7da1ac581b8) | [ar-classical](references/ar-classical.patch) |
| Bengali | [f42061a7](https://github.com/KokunoYumeto/OpenLogic-bn-Beng-IN/tree/f42061a72adeeec71ef2164ea00aa5515cfc05e7) | [bn](references/bn.patch) |
| Spanish | [d86a88b4](https://github.com/KokunoYumeto/OpenLogic-es/tree/d86a88b43252992c47f3040f13eb333792915f4d) | [es](references/es.patch) |
| Persian | [322c6f6f](https://github.com/KokunoYumeto/OpenLogic-fa-ir/tree/322c6f6fed96e88ebcc1be3bef2e7033db73155c) | [fa](references/fa.patch) |
| Gujarati | [146346f9](https://github.com/KokunoYumeto/OpenLogic-gu-Gujr-IN/tree/146346f9c0f2c6b34c598c01749ffcfb71466b40) | [gu](references/gu.patch) |
| Hindi | [a67977fb](https://github.com/KokunoYumeto/open-logic-hi/tree/a67977fbd0c3551c4bcaf2643fa3de1e01f6e2c1) | [hi](references/hi.patch) |
| Indonesian | [c013f8a4](https://github.com/KokunoYumeto/OpenLogic-id/tree/c013f8a4d4bcc8a77acb558b984651ab78f96e19) | [id](references/id.patch) |
| Javanese | [48e41857](https://github.com/KokunoYumeto/OpenLogic-jv-Latn-ID/tree/48e418572ecf096eba7f89912b7d60576bde99fc) | [jv](references/jv.patch) |
| Marathi | [bdd5b1d1](https://github.com/KokunoYumeto/OpenLogic-mr-Deva-IN/tree/bdd5b1d1c6e96ee65befc1ef926c7de5c57978b4) | [mr](references/mr.patch) |
| Punjabi Shahmukhi | [c3a1dbe2](https://github.com/KokunoYumeto/OpenLogic-pnb-Arab-PK/tree/c3a1dbe23938f9406094685a7e7f22eac9839930) | [pnb](references/pnb.patch) |
| Pashto | [cf282272](https://github.com/KokunoYumeto/openlogic-ps-Arab-PK/tree/cf282272e727d4043907d1bc66917a9613b08210) | [ps](references/ps.patch) |
| Tamil | [911bec8a](https://github.com/KokunoYumeto/OpenLogic-ta-Taml-IN/tree/911bec8afea40a1c1081bb29fb8dc14d3b5a81d4) | [ta](references/ta.patch) |
| Telugu | [ecbdb373](https://github.com/KokunoYumeto/OpenLogic-te-Telu-IN/tree/ecbdb373026a7931418deb0806f23f25b07c1e3c) | [te](references/te.patch) |
| Turkish | [16cdea4b](https://github.com/KokunoYumeto/OpenLogic-tr/tree/16cdea4b5629b9e2128ceddf5fc1f730240c4d02) | [tr](references/tr.patch) |
| Chinese, Simplified | [b7519986](https://github.com/KokunoYumeto/open-logic-zh-hans-cn/tree/b7519986eaad4cb103c4d97ccbe7fc840fe4d6ac) | [zh](references/zh.patch) |

The [shared diagnostic driver](references/common-debug-compat.patch) covers the common reference environment. Related sources include the [Javanese alignment draft](https://github.com/KokunoYumeto/OpenLogic-jv-Latn-ID/tree/4066b3df15e90c76a9a05eaf41d76ac8f3d2e824) and [Marathi Intermediate Logic](https://github.com/KokunoYumeto/OpenLogic-mr-Deva-IN/tree/f01eda6d6fc9308a11f4d18709afa98a71438871/courses/intermediate-logic). The four translated editions of *Sets, Logic, Computation* by Richard Zach have separate downloadable readers and editable sources.

- [Bengali](https://github.com/KokunoYumeto/OpenLogic-bn-Beng-IN/releases/tag/slc-2026-11-16)
- [Gujarati](https://github.com/KokunoYumeto/OpenLogic-gu-Gujr-IN/releases/tag/slc-2026-11-16)
- [Javanese](https://github.com/KokunoYumeto/OpenLogic-jv-Latn-ID/releases/tag/slc-2026-11-16)
- [Marathi](https://github.com/KokunoYumeto/OpenLogic-mr-Deva-IN/releases/tag/slc-2026-11-17)

## Credits and terms

The [Open Logic Project authors and contributors](https://github.com/OpenLogicProject/OpenLogic) provide the source text under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The individual books and translations retain their named contributors, licence notices and source attributions. Matthew Leadbeater’s [portraits](https://github.com/OpenLogicProject/portraits) are under CC BY-NC 4.0. [Photographs](https://github.com/OpenLogicProject/photos) and fonts have separate terms.

The converter, build tools and language work here were AI-produced by GPT-6 Astra in ChatGPT Pro mode. The code incorporates work from the Indonesian and Persian converters. The pull requests above and the bibliography words are by Claude Opus 5.6 (Anthropic, effort max). See the [attribution and dependency notices](NOTICE.md), the [MIT licence for new code](LICENSE_CODE.txt) and the font and MathJax notices in the converter. New technical documentation is offered under CC BY 4.0. [SHA-256 checksums](SHA256SUMS.txt) identify these files.
