# minimal-layout

The generators that turned each translation repository into Richard Zach's localization layout (`locale/<id>/` as described in
`locale/LOCALIZATION.md` of [OpenLogicProject/OpenLogic](https://github.com/OpenLogicProject/OpenLogic), master `0c87d6b9`), December 2026.

- `mkloc.py <lang> ...` writes one edition (`min/<lang>/`, the whole repository) from the frozen snapshot of the language's former
  main branch (`repos/<lang>.zip`) and `lang/<lang>.py`, which holds what is particular to the language: its config and locale files,
  fonts, drivers, README, INDEX and photo credits. `lang/common.py` holds what the languages share. Files edited by hand after
  generation are laid over the result from `overlay/<lang>/` (content files only), so that a regeneration keeps them.
- `mkloc.py` appends to the locale file the words of the bibliography in natbib's form (OpenLogicProject/OpenLogic#488), from
  `lang/bib/<lang>.sty`, which are the files `../bibliography-words/<lang>.sty`.
  Since Richard's master sets the bibliography with biblatex (#496 and #498, 22 December 2026), the editions carry
  biblatex's words instead (`../bibliography-words/biblatex/`, put in place by fork 2's `switch.py`), and `mkloc.py` adds the natbib words
  only to a locale file that has no `\DefineBibliographyStrings` yet. From 22 December the editions are kept up in their own repositories
  (Richard's later changes, biblatex, the full readings), so files other than content files have moved on from what these generators
  write; content edited by hand is also kept in `overlay/<lang>/`.
- `convert.py` is the December conversion of the reference commands (cleveref to zref-clever) whose output `mkloc.py` reads.
- `mktb.py` with `tb/<lang>.py` writes the textbook *Sets, Logic, Computation*; the other six books come from
  `../locale-textbooks/make_textbooks.py`.
- `fr/mkfr.py` and `fr/fixfr*.py` make the French edition, which has its own history (two books on an older branch).
- `fonts2sty.py <folder of a localization> [--go]` moves a translation to `open-logic-fonts.sty`, which the project's `sty/open-logic.sty` reads by
  itself since 22 December 2026 (pull request #489): the fonts file gets that name, and the lines that loaded it go from all driver files.

- `mkloc4.py <lang>` with `lang/common4.py` and `lang/{bn,gu,jv,mr}.py` makes the Bengali, Gujarati, Javanese and Marathi editions. Their
  former main branches were in another layout (kept in each repository as `archive/codex-layout-2026-12-21`), so the chapters are taken from a
  working copy in which the text was compared with the English of `0c87d6b9`. `four/prep4.sh <lang> <repository>` runs all steps: the term list
  (`terms_sync.py`), the edition, the seven books (`make_books4.py`, which calls `../locale-textbooks/make_textbooks.py`), README and INDEX, and
  the comparison with a finished edition (`check_min4.py`). `locfit.tex` is the fitting block of the four configs. `build_books4.sh` and
  `parts_test.sh` build books and single sections, `rel4.py` writes the release notes.
- The other files of `four/` were used on the texts: `cmp4.py` (formulas, tokens and commands against the English, file by file), `ratio5.py` (length
  of each paragraph against the English), `markup4.py` (emphasis, quotation marks and tokens by paragraph), `cross5.py` and `cross6.py` (the places
  where the reader of one language found an addition or a loss, listed for the other languages), `crossedit.py` (applies a reader's replacements),
  `terms5.py`, `names5.py`, `names_gu.py`, `typo_fix.py` (words, names, spacing) and `accents_jv.py` with its lists (one accented spelling for each
  Javanese word). Written by Claude Opus 5.6 (Anthropic) at effort max, 21 and 22 December 2026.

Since 21 Dec 2026 the generators reproduce the committed language files, including Pedro Lima's zref-clever settings (R8) and
the label of the start arrow in the state diagrams. The Punjabi Naskh version is added by `../locale-textbooks/pnb_naskh.py`
after generation.

The paths are those of the machine the scripts ran on (`F:/olp_lang_20261220`). The scripts are dedicated to the public domain under
[CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/).
