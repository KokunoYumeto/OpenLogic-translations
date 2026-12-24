# Earlier versions

Packages of November and December 2026, kept for their history. The tools and pull requests in the [README](README.md) replace them; the current sources of the translations are the main branches of their repositories.

Each archive includes a patch, the corresponding files for inspection and their manifest. Use an isolated copy of the matching English source, and check each patch against that copy before applying it. The two agreement packages target different English sources.

| Source archive | Purpose |
| --- | --- |
| [olp2web, first version](olp2web.zip) | The converter as it was in early December 2026, as a patch with the corresponding files. See `files/doc/HTML_EPUB.md` and `files/olp2web/README.md`. |
| [olp2web, 22 December, first version](olp2web-2026-12-22.zip) | The converter with the phrases of English, Bengali, Gujarati, Javanese and Marathi. **Replaced by the version in the [README](README.md)**, which has all seventeen translations. Its licence file still names the MIT licence; the code is CC0 1.0. |
| [olp2web, 22 December, third version](olp2web-2026-12-22.3.zip) | The converter for the project's English text of 21 December. **Replaced by the version in the [README](README.md)**, which also knows the commands for grammatical agreement and the new logo in the imprint. |
| [olp2web, 22 December, fourth version](olp2web-2026-12-22.4.zip) | The converter for the project's English text up to the change to `biblatex` on 22 December. **Replaced by the version in the [README](README.md)**, which handles `biblatex` as well as natbib. |
| [olp2web, 22 December, fifth version](olp2web-2026-12-22.5.zip) | The converter that knows both `biblatex` and natbib. It put some chapter summaries under the wrong chapter and wrote some terms of the translations in the wrong form. **Replaced by the version in the [README](README.md)**, which corrects this; its `CHANGES.md` lists every change. |
| [olp2web, 22 December, seventh version](olp2web-2026-12-22.7.zip) | The converter in which a link to a figure or table led to the place below it, and a link to a theorem to its text without the heading. **Replaced by the version in the [README](README.md)**, in which links lead to the beginning. |
| [olp2web, 22 December, eighth version](olp2web-2026-12-22.8.zip) | The converter in which a bar over a formula covered only its middle, and in Chrome and Edge the lines of an equation stood centred. **Replaced by the version in the [README](README.md)**, in which formulas look as in the PDF in every browser. |
| [olp2web, 22 December, ninth version](olp2web-2026-12-22.9.zip) | The converter with which the ninth English set was made. In the numbered lines of a proof the rules for identity had only their sign, "=Elim". In classical Arabic it reversed decimals and other numbers that run from left to right inside a formula. **Replaced by the version in the [README](README.md)**, which names them in words and follows the terms of the translations read anew on 22 December. |
| [olp2web, 23 December, first version](olp2web-2026-12-23.zip) | The converter for half an hour on 23 December. It stopped with an error at `\mbox{C++}` in a book that runs from right to left (Punjabi and Pashto). **Replaced by the version in the [README](README.md)**, which has this corrected. |
| [olp2web, 23 December, second version](olp2web-2026-12-23.2.zip) | The converter in which 48 pictures had no description in Dutch, those of the parts translated on 22 December. **Replaced by the version in the [README](README.md)**, which has them, and which also converts the chapter on many-valued logic in the complete text. |
| [olp2web, 23 December, third version](olp2web-2026-12-23.3.zip) | The converter in which primes stood too high in Chrome and Edge, and in which, on pages from right to left, a word inside a formula touched the formula before it. **Replaced by the version in the [README](README.md)**, which has both corrected and knows the bold cardinals of the classical Arabic text. |
| [olp2web, 23 December, fourth version](olp2web-2026-12-23.4.zip) | The converter in which the first row of a table of proof rules was marked as the heading of the table, so that a screen reader named two rules as the heading of all the others (five tables). **Replaced by the version in the [README](README.md)**, which has this corrected, sets no space between "图" and the character before it in Chinese, and follows the Punjabi text of 23 December. |
| [olp2web, 23 December, fifth version](olp2web-2026-12-23.5.zip) | The converter in which the notes beside the points of a drawing, such as the formulas true at a world, stood only in a list below it, and tables were without the lines of the PDF. **Replaced by the version in the [README](README.md)**, in which drawings and tables look as they do in the PDF. |
| [olp2web, 23 December, sixth version](olp2web-2026-12-23.6.zip) | The converter in which every EPUB had each proof twice, as a tree and as numbered lines, and in which the heading “Further Reading” before the reading lists of the biographies was missing. **Replaced by the version in the [README](README.md)**, in which the EPUBs are made for e-readers, the pages look like the printed books, and wide formulas and proofs fit a telephone. |
| [olp2web, 23 December, eighth version](olp2web-2026-12-23.8.zip) | The converter in which, on pages from right to left, a derivation in steps (line number, formula, reason) ran from left to right, and the words of a reason beside a formula stood in the wrong order. **Replaced by the version in the [README](README.md)**, in which they run as in the PDFs. |
| [olp2web, 24 December, first version](olp2web-2026-12-24.zip) | The converter that stopped with an error at a reference that gives the case of its name, `\refcase{oblique}\olref{...}`, as the Pashto text of 24 December has it. **Replaced by the version in the [README](README.md)**, which reads the command in the text and in formulas. |
| [olp2web, 24 December, second version](olp2web-2026-12-24.2.zip) | The converter without Ukrainian and Punjabi in Gurmukhi. Where a language has one word for the proof of a theorem and another for a derivation, as Ukrainian has, it put the word for a derivation over the proofs of the theorems. **Replaced by the version in the [README](README.md)**, which has both languages and this corrected. |
| [olpbuild](olpbuild.zip) | Discover and build English and translated targets, then generate a catalogue. See `files/doc/BUILD.md`. For the translations, #492 does this with the project's own Makefiles. |
| [Agreement for 26.12](agreement-26.12.zip) | Token forms for the tagged release. **Replaced by #487.** |
| [Agreement for the reference-system branch](agreement-zref.zip) | Token forms with the language and case conventions used by zref-clever. **Replaced by #487.** |
| [French and Spanish agreement](agreement/) | Source mappings for the localized forms. Each depends on a specific version of the corresponding translation. **Replaced by #487.** |

The [base files](bases/) describe the original source variants. The later [English master](https://github.com/OpenLogicProject/OpenLogic/tree/a699128f273f258ed289b7219c29db3a037c4877) and [zref](https://github.com/OpenLogicProject/OpenLogic/tree/bc13d531d748077d2fe6f2047d0c74bbbeab17ba) revisions have their own source histories. The reference patches below were prepared for earlier localization files. Compare their input text against the linked revisions before using them.

## English textbooks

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
