# locale-textbooks

Scripts that generate the translated Open Logic textbooks in Richard Zach's localization layout (`locale/<id>/textbooks/<book>/`, as described in `locale/LOCALIZATION.md` of [OpenLogicProject/OpenLogic](https://github.com/OpenLogicProject/OpenLogic) at master 0c87d6b9), with Pedro Lima's Portuguese editions as the model, and then build and release them. Written by Claude (Claude Opus 5.5 at effort max, Anthropic) on 21 December 2026, and used that day for the seven textbooks of the Spanish, French, Indonesian, Simplified Chinese, Hindi, Telugu, Turkish, Pashto, Punjabi (Shahmukhi) and Tamil editions.

- `make_textbooks.py <lang> <locale tree> [--books BD,IC,...] [--out DIR]` writes the books BD, IC, IL, SPT, ST and WI of one localization. Each book is Richard's English book folder with only the changes LOCALIZATION.md asks for in the drivers (class path, `\olpath`, `\ollangid`, `\ollanguage`), plus the language's translated own texts of the book (preface, summaries, glossary, about pages), its README with the YAML metadata block, and its Makefile with `-<id>` names. The engine set-up, babel options, bibliography, about line and credit block are taken from the language's own SLC drivers. The header lists every input.
- Covers: `cover_check.py <pdf>...` reports a cover whose title or subtitle reaches the cover art. `cover_fit.py <lang>` finds the largest title size that leaves 6pt above the art and writes it to `COVER_FONTS.tsv` (the sizes used are in `cover_fonts/`); the generator sets it the way Richard's IC screen cover does (`\renewcommand*{\OLPtitlecoverfont}{...}` in the driver). `cover_refit.sh` reruns the fit, and `apply_slc_covers.py` puts the sizes into a language's own SLC drivers. In SPT's print-cover driver the generator calls `\OLPprintcover`; the English file calls `\OLPscreencover` (pull request OpenLogicProject/OpenLogic#485).
- `repo_lists2.py` writes the README and INDEX entries of the new books in the form of the language's own SLC entries.
- `prep_pub.sh` stages a publication and dry-runs `pub.py` (one commit through GitHub's Git Data API, every file compared with GitHub's copy afterwards). `b2.sh` installs a language into a copy of master and builds the complete text; `release_build.sh` builds every PDF of a release at one commit. `publish_release.sh` checks every build exit, undefined references and every cover, and then runs `release2.sh`, which creates the release and downloads each file back to compare it.
- `MAP.tsv` maps each English own-text file of the six books to the file the translators worked on.
- Fitting (21 Dec 2026): `config_fit.py <lang> [--go]` writes the fitting block of a localization's `open-logic-config.sty` (both
  copies): the block of its SLC driver, then `config_fit_extra.tex` (every language: a numbered `align` wider than the line is set at a
  smaller size; a list that follows a long run-in theorem heading starts on the next line) and, for Tamil, `config_fit_extra_ta.tex`.
  Overflows are judged by eye: the build changes only where an overflow looks wrong. `fit_test.sh` and `fit_test_t.sh` test a
  book in one pass (`KEEPAUX=1` keeps the release's `.aux`, so that resolved references have their real width); `fit_testtree.sh` makes
  a separate test tree; `overflow_table.py`, `overflow_where.py` and `render_overflows.py` list the overfull boxes of the logs and render
  the pages to look at.
- Releases: `release_one.sh <lang> <commit>` runs `release_build.sh` with a start line in the result file and skips a language that is
  done (for a pool: `xargs -P 5 -L 1 bash release_one.sh < queue`); `variant_build.sh <lang> <variant>` builds the drivers of a script
  version after it when `variants/<lang>` names it (Punjabi: `naskh`), and `publish_release.sh` adds those PDFs.
  `rel_notes_tb7.py`, `rel_notes_fit.py` and `rel_notes_fit_more.py` write the release notes.
- `pnb_naskh.py`: the Naskh version of the Punjabi (Shahmukhi) edition in the same repository (drivers `*-naskh.tex` that define
  `\OLPunjabiNaskh` and read the main driver, as the Arabic edition does for its Eastern digits).
- One-time fixes, kept as a record of what changed: `fix_range_comment.py` (a comment on zref-clever's `rangetopair`) and
  `fix_round_2300.py` (the label of the start arrow in the state diagrams in each edition's word, all seven books in the
  Makefile, and a README sentence that no longer held), each in the committed files and in the generators.
- `../minimal-layout/`: the generators of the editions themselves in Richard's layout (`mkloc.py` with `lang/<lang>.py`).

The paths are those of the machine the scripts ran on (`F:/olp_lang_20261220`). The SLC illustrations are not in Richard's repository (`*.png` is in its `.gitignore`) and have to be fetched before an SLC build, as `olpbuild/illustrations.json` does.

## Fixes of 22 December 2026

- `fix_elim_space.py`: puts `{}` after `\Elim\lexists`, `\Elim\eq` and `\Elim\lforall` where a word follows, so that TeX keeps the space (Hindi, Telugu, Turkish, Pashto, Punjabi, Tamil).
- `fix_lost_space.py`: the same after `\Cut`, `\CutCS`, `\QR`, `\MP`, `\FalseInt`, `\FalseCl`, `\Dual`, the `\stages...` names and `\limofsize` (Hindi, Pashto, Indonesian), at the places in fork 2's list.
- `fix_accents.py`: in the Hindi, Telugu and Tamil editions the accent commands give the letter followed by the combining accent, so that G\"odel prints right with Script=Devanagari, Telugu or Tamil; two names typed with ready-made accented letters are written as commands (the finding and the fix are fork 2's).
- `release_pool.sh`: starts the release builds of a queue of languages as places free up, a given number at a time, and ends when every language of the release is done.

The scripts are dedicated to the public domain under [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/).
