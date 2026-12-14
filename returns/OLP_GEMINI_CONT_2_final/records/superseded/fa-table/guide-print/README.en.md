# Open Logic Text in Iranian Persian

All 722 units correspond to the English text at `a699128f`. This edition carries 1286 proposed corrections to the English text that are still under upstream review and are listed in `PROPOSED_CORRECTIONS_CARRIED.tsv`.

Check out OpenLogic at `a699128f`. Place this repository in `OpenLogic/locale/fa` and start in that directory. Use TeX Live with LuaLaTeX, latexmk and BibTeX, keep the bundled fonts in `fonts/` and make the DejaVu Sans Mono, Amiri, Latin Modern and TeX Gyre families available to LuaLaTeX. The first two commands build the reader and diagnostic PDF. The last two build a chapter and a section independently.

```sh
latexmk open-logic-complete
latexmk open-logic-debug
cd content/sets-functions-relations/sets
latexmk -lualatex sets
latexmk -lualatex basics
```

Use the corresponding filename for any part, chapter, or standalone section. The files in `include/` are templates loaded by content files.

Send a pull request changing a file under `content/`. For a terminology correction, consult `TERMS.tsv`, identify the token and its `set_in` location, and open an issue saying “term X should be translated as Y”. `STATUS.tsv` records the source revision and hashes.

The Open Logic Project contributors wrote the English text. GPT-5.6 Sol in OpenAI Codex at reasoning effort ultra and GPT-6 Astra in OpenAI Codex at reasoning effort ultra translated, corrected and typeset the earlier Persian readers. GPT-6 Sol in OpenAI Codex at reasoning effort ultra localized the release notes and worked on later revisions and reflowable editions. Claude Opus 5.5 (Anthropic) at effort max applied the October spelling changes and built, checked and released the November revision. GPT-6 Astra (ChatGPT Pro mode) revised the 722 units against the November English text and prepared the layout migration and its documentation. Gemini 4 Neon (Google) at extra high effort prepared the update to a699128f, LuaLaTeX adjustments for right-to-left text and packaging tools. GPT-6 Astra (ChatGPT Pro mode) checked the changes and the proposed corrections against the English sources and prepared this release. This independent AI translation has no claim of human or native-speaker review or endorsement by the Open Logic Project.

## Provenance and earlier instructions

The [Persian release record](edition/README.original.md) describes the earlier translation and revision history.

Use the commands above for this directory layout. The earlier instructions refer to previous versions.

[Contribution guide](CONTRIBUTING.md) · [Terminology](TERMS.tsv) · [Source status](STATUS.tsv) · [Historical migration record](README_MIGRATION.json)

[Persian publication files](EDITIONS.tsv)

[CITATION.cff](CITATION.cff) · [LICENSE.md](LICENSE.md)

[Earlier Persian guide](edition/README.before-instruction-migration.md) · [Earlier English guide](edition/README.en.before-instruction-migration.md)

The new documentation is licensed under CC BY 4.0.

## پرونده‌های خروجی / Output filenames (26.12)

- `open-logic-complete-fa.pdf`
- `open-logic-debug-fa.pdf`

The complete and diagnostic builds use the suffix `-fa`. The diagnostic PDF is for local checks.

<!-- olp-release:begin -->
## Release files

`fa-ir-olp-0722-a699128f-20261213`

- `01-open-logic-fa-complete-a699128f.pdf` — complete text, Persian (`latexmk open-logic-complete` → `open-logic-complete-fa.pdf`)
- `02-open-logic-fa-repository-a699128f.zip` — this release's complete repository
- `SHA256SUMS.txt` — SHA-256

The files of the earlier release [`fa-ir-olp-0722-complete-r11-20261001`](https://github.com/KokunoYumeto/OpenLogic-fa-ir/releases/tag/fa-ir-olp-0722-complete-r11-20261001), including its EPUB and HTML readers, remain available in that release.
<!-- olp-release:end -->
