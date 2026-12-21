# minimal-layout

The generators that turned each translation repository into Richard Zach's localization layout (`locale/<id>/` as described in
`locale/LOCALIZATION.md` of [OpenLogicProject/OpenLogic](https://github.com/OpenLogicProject/OpenLogic), master `0c87d6b9`), December 2026.

- `mkloc.py <lang> ...` writes one edition (`min/<lang>/`, the whole repository) from the frozen snapshot of the language's former
  main branch (`repos/<lang>.zip`) and `lang/<lang>.py`, which holds what is particular to the language: its config and locale files,
  fonts, drivers, README, INDEX and photo credits. `lang/common.py` holds what the languages share. Files edited by hand after
  generation are laid over the result from `overlay/<lang>/` (content files only), so that a regeneration keeps them.
- `convert.py` is the December conversion of the reference commands (cleveref to zref-clever) whose output `mkloc.py` reads.
- `mktb.py` with `tb/<lang>.py` writes the textbook *Sets, Logic, Computation*; the other six books come from
  `../locale-textbooks/make_textbooks.py`.
- `fr/mkfr.py` and `fr/fixfr*.py` make the French edition, which has its own history (two books on an older branch).

Since 21 Dec 2026 the generators reproduce the committed language files, including Pedro Lima's zref-clever settings (R8) and
the label of the start arrow in the state diagrams. The Punjabi Naskh version is added by `../locale-textbooks/pnb_naskh.py`
after generation. The generators of the Bengali, Gujarati, Javanese and Marathi editions are being written now and are not
here yet.

The paths are those of the machine the scripts ran on (`F:/olp_lang_20261220`). The scripts are dedicated to the public domain under
[CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/).
