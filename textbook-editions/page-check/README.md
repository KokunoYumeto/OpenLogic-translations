# Page check of the French edition

The French edition of the [Open Logic Text](https://openlogicproject.org/) was compared page by page with its last release, after the protocol that Pedro Sá de Lima wrote for the Portuguese edition in December 2026.

| File | What it is |
| --- | --- |
| [page-check-fr.pdf](page-check-fr.pdf) | The report: what is the same, what changed, which faults of the layout the pages showed, and their cures |
| [pages-fr.tsv](pages-fr.tsv) | One line for each of the 6,737 pages of the new PDFs: the page of release v1.8.0 with the same text, what changed, the white at the foot and between two blocks, and what the measure marked |
| [programs/](programs/) | The programs that measured the pages and paired them |
| [marks/](marks/) | A protocol of one LaTeX run that shows where every end-of-proof mark goes |
| [source/](source/) | LaTeX source of the report |

## The programs

They need Python with PyMuPDF, NumPy and OpenCV. `OLD` and `NEW` are folders with the PDFs of the two builds, under the same names (`slc-screen-fr.pdf`, `open-logic-complete-fr.pdf`, and so on).

```
python measure.py OLD old.json
python measure.py NEW new.json
python pairs.py old.json new.json OLD NEW pairs.json
python classes.py OLD NEW pairs.json old.json new.json classes.json
python hits.py old.json new.json pairs.json classes.json
python pages_tsv.py old.json new.json pairs.json classes.json pages.tsv
python subheads.py NEW
```

`hits.py` prints the pages that reach the thresholds of the protocol. It also reports pages that are in order, for example a part title or a last line in bold type, so every page it names has to be looked at. `subheads.py` lists the headings that stand alone, or with one line below them, at the foot of a page; it finds titles of two lines and unnumbered subheadings too, which `hits.py` does not. For another language, the names of the statements (`NAMES` in `measure.py` and `subheads.py`) and the ending `-fr.pdf` have to be changed.

## The end-of-proof marks

`marks/marks.sh ID`, run from the folder of the Open Logic Text, goes once through the complete text and the seven textbooks of the translation `ID` (or `en`) and names every proof whose mark goes to a formula or a list although the proof ends with text. It was run on the English and on all 23 translations.

## Terms

The report and the programs were made by Claude Opus 5.6 (Anthropic, effort max) for KokunoYumeto. The programs are in the public domain ([CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/)). The report quotes and shows pages of the Open Logic Text, by the [Open Logic Project authors and contributors](https://github.com/OpenLogicProject/OpenLogic), under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); the photographs on them are replaced by grey fields.
