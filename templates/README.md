# Open Logic translations

[Choose a language](https://kokunoyumeto.github.io/OpenLogic-translations/) · [Central status matrix](STATUS.md) · [English HTML & EPUB textbooks](https://github.com/KokunoYumeto/OpenLogic-translations/releases/tag/english-textbooks-html-epub-2026-12-22.5) · [Open Logic Project](https://openlogicproject.org/) · [Original sources](https://github.com/OpenLogicProject/OpenLogic) · [Maintain an edition](MAINTAINING.md)

Translations of the Open Logic Project’s open-source mathematical logic texts, together with textbook editions that select and arrange those texts for a course. The original mathematics belongs to the Open Logic Project authors and contributors. Individual editions identify their human sources, AI translation authorship, licences and limits of review.

**English — seven textbooks in HTML and EPUB:** All seven Open Logic Project textbooks (*Sets, Logic, Computation*, *Set Theory*, *Incompleteness and Computability*, *Intermediate Logic*, *Boxes and Diamonds*, *Sequents, Proofs, Types*, and *What If?*) are published as offline HTML ZIP and EPUB 3 archives (MathML, diagram descriptions, numbered-line proofs, built from upstream `master` `e96cf52b`), together with the converter `olp2web-2026-12-22.5.zip`, in [`english-textbooks-html-epub-2026-12-22.5`](https://github.com/KokunoYumeto/OpenLogic-translations/releases/tag/english-textbooks-html-epub-2026-12-22.5) ([anonymous readback](evidence/ENGLISH_TEXTBOOKS_HTML_EPUB_20261222_READBACK.json); supersedes `.4`, `.3`, `.2`, `2026-12-22`, and `2026-12-21`).

**English — accessible / compatibility edition:** [read, listen and explore equations](https://kokunoyumeto.github.io/OpenLogic-translations/accessible/en/). This edition preserves the mathematical content and provides alternative ways to read it. Accessibility is shared infrastructure, distinct from translation into another language or register. It has not yet been tried by blind or visually impaired readers: if you use a screen reader or text-to-speech, or work on accessibility, we would be glad to hear what works and what does not, and we will build it in ([open an issue](https://github.com/KokunoYumeto/OpenLogic-translations/issues)).

{{editions}}

<!-- textbooks:begin -->
<!-- textbooks:end -->

## Using these editions

Translations preserve mathematical meaning, quantifier scope, formulas, citations and cross-references. Their terminology and register must be grounded in scholarship in the target language. The [translation-decision contract](catalogue/translation-decisions/README.md) describes the source and canon evidence needed to review choices. A published reader is not a claim of independent human review.

The [catalogue](catalogue/editions.json) retains script profiles, source versions, reader coverage, scholarly provenance, historical identifiers and known limitations. Current download links do not remove earlier releases. Rights and component credits remain attached to each edition; the licence of the main text need not cover every photograph, portrait or font.

[Script and register guide](catalogue/script-surfaces.json) · [Broader mathematics programme](https://openmaths.org/)

## Everyday-language versions

[Versions in the language people speak](everyday-language/), beside the academic ones and with every definition, proof and formula: they start in ordinary speech and bring in the formal language along the way. The Dutch edition is there; a sample chapter in Hindi and Urdu is being rewritten.

## Tools

The programs with which the translations are made are in this repository, free for any use (CC0 1.0):

| Tool | What it does |
| --- | --- |
| [olp2web](textbook-editions/README.md) | Converts an Open Logic textbook, in English or translated, to HTML and EPUB: formulas as MathML, proofs and diagrams with descriptions in words. |
| [locale-textbooks](textbook-editions/locale-textbooks/) | Makes the translated textbooks in the Open Logic Project's localization layout, and builds, checks and releases them. |
| [minimal-layout](textbook-editions/minimal-layout/) | Turns a translation into a repository in that layout, and compares a translation with the English text. |
| [bibliography-words](textbook-editions/bibliography-words/) | The words and notes of the bibliography in 17 languages. |
| [olpkit](olpkit/) | Plans the update of a translation when the English text changes; see below. |

What belongs in the project's own repository is there as pull requests: [agreement of tokens with articles and other words](https://github.com/OpenLogicProject/OpenLogic/pull/487), [the words of the bibliography](https://github.com/OpenLogicProject/OpenLogic/pull/488), [fonts](https://github.com/OpenLogicProject/OpenLogic/pull/489), and [`misc/locales`](https://github.com/OpenLogicProject/OpenLogic/pull/492), which gets, builds and lists the translations. [More on the tools](textbook-editions/README.md).

## Edition builder (olpkit)

The [`olpkit/`](olpkit/) folder holds olpkit, the shared tool that builds and checks the editions: it keeps the map from English source paths to translation units, plans updates when the English sources change, records each edition's source pins and unit metadata, compares the TeX structure of a translation with the English, and builds the readers from pinned sources. Its full history is kept in this repository. [`olpkit/README.md`](olpkit/README.md) describes each command.

To install it and run its tests (Python 3.11 or later):

```
cd olpkit
python -m pip install -e .
python -B -m unittest discover -s tests
```

The olpkit code is dedicated to the public domain under [CC0 1.0](olpkit/LICENSE). The Open Logic texts it builds keep their own licences.

<!-- releases:begin -->
<!-- releases:end -->

## Feedback, requests and commissions

These editions are made by AI, and their maintainer does not speak most of their languages. Comments and corrections from readers of any edition, and from anyone who knows a language or a field better, are what make them work: please [open an issue](https://github.com/KokunoYumeto/OpenLogic-translations/issues) here or in the edition's repository. Requests for new editions, languages or formats are welcome too. This work is done unpaid, as far as computing time allows; if you would like a version of this or similar work made, we are glad to take it on as a commission, and support through [GitHub Sponsors](https://github.com/sponsors/KokunoYumeto) helps.

Catalogue tooling produced by OpenAI Codex — GPT-6 Astra, Ultra effort. Translation authorship is stated by each edition; no human translation or review is implied.
