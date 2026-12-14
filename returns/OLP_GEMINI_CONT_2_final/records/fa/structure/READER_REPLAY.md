# Rechecking the four Persian readers

Use a fresh working copy. Preserve the released PDFs, the original records and the superseded proofs separately. Run commands from the project root with assertions enabled. The programs expect the pinned TeX installation, the accepted English tree, the restored Persian source, the supplied `src/fa/build_fa.py`, PyMuPDF, Pillow and NumPy. See [the native build guide](../toolchain/BUILD_REPLAY.md) for the input files, font tests and margin measurements. The procedure below covers the reader checks and their dependence on visual observations.

## Machine checks

Start with empty job folders, empty `run/releases/fa/builds` and no old reader or figure inspection results in the new output tree. Keep the scripts, toolchain inputs and source records. Use the job name as written, including the relative root `fatables`. If the clean replay loop in the native build guide has already run successfully, continue with the table calculation just below the loop.

```bash
set -euo pipefail
unset WARM
export BUILD_ROOT=fatables
s=run/scripts/fa
mkdir -p fatables
for t in complete debug sets basics
do
  bash "$s/build.sh" "$t" >"fatables/$t.log" 2>&1
  bash run/scripts/resources.sh "Persian native postflight $t"
  python -B "$s/build_check.py" "$t"
  bash "$s/verify_reader.sh" "$t"
done
python -B "$s/table_value.py" release
```

The native checks use the final engine log and recorder. `verify_reader.sh` starts with the converged native PDF and its `NATIVE.json`. It generates the reversible link certificate, checks the page streams and 108 dpi RGB samples, and compares each 72 dpi review PNG against the linked reader at the same physical number. It also checks glyphs, outlines, destinations, raw markers including an ASCII boundary test for `udf`, overflow settings, proof endings, diagram contacts, Latin order, sequents, numbered implications, premises, conversions and formula tags. Inspect the image for any failure before proceeding.

The table test reads the physical header positions and all 72 data cells on complete page 470 and diagnostic page 443. Compare the two new `table_trials/release` crops with the formula in the text and check the rightward conditionals, the two input columns and all nine assignments. The locations and count assertions in these tests are specific to this edition. If pagination changes, locate the actual examples on the new pages and check the indices before running the affected tests.

## Fresh visual review

For each job `t`, use `fatables/<t>/review` as the notes directory. The corresponding page and sheet indexes are `SOURCE.tsv` and `SHEETS.tsv`. The detail reports below are relative to `run/records/fa/structure`. Use UTF-8 notes, one space between fields, and no tabs in prose. Numbers refer to physical pages counted from one. Write the observations only after looking at the images.

1. Inspect every numbered full page in `view` or the labeled `sheets`, opening the full resolution view and PDF where needed. Record each page once across `notes*.txt`. Each line contains the page number, a space and a specific observation. A failing page can be recorded with `finding` after its number. This replay covers the whole diagnostic as well as the complete and both standalone readers.
2. Inspect every row of `qed/<t>/QED.tsv` whose decision differs from `left-clear`. Use the individual `closeups` and their sheets. For each flag in file order put the page, marker number on that page, verdict and observation in `endings.txt`. Check the left position and clearance from text, signs and rules.
3. Inspect the enlarged images for the following groups in this order. `VIEWS` is in `math_tags`. `IMPLICATIONS`, `ITEMS`, `PREMISES` and `CONVERSIONS` are in `proof_order`. Each `<t>-<group>-sheets.tsv` gives the first and last crop on each sheet in the corresponding target folder. Record one line per sheet in `order.txt` with the group name, the inclusive range as `first-last`, and a description. Check the parentheses and indices, arrow endpoints, item labels, premise sequence and transformations against the source.
4. In both books inspect every cropped grid in `bars/<t>/DETAILS.tsv` against the original physical page and source. Enter the page and an observation per line in `bars.txt` in table order. These candidates include right-to-left grids. A complete formula may occupy one cell, while a formula spread over several cells must retain its mathematical order across the divider.
5. Separately follow the native guide for font, margin and warning checks. To review the paired branch warnings from scratch, create `fa_temp/justifications` and run `python -B run/scripts/fa/build_justifications.py --draft` after both linked books exist. Read every image listed in `fa_temp/justifications/WARNINGS.tsv`. Prepare `justifications/VIEWS.tsv` with tab-separated fields `crop`, `crop_sha256`, `verdict` and `observation`. Use `clear` only for a resolved warning. Then run `python -B run/scripts/fa/build_justifications.py` to bind those inspections to the final files.

Use empty `endings.txt` or `order.txt` when the matching index contains no entries. The standalone targets in this run have neither close endings nor order sheets. The order and bar recording commands bind successful observations. If a defect appears, preserve the finding and evidence separately, repair it and rebuild before certifying any affected page.

```bash
set -euo pipefail
export BUILD_ROOT=fatables
s=run/scripts/fa
for t in complete debug sets basics
do
  v="fatables/$t/review"
  python -B "$s/st_qed_notes.py" record "$t" <"$v/endings.txt"
  python -B "$s/reader_checks.py" details "$t" <"$v/order.txt"
  if [[ "$t" == complete || "$t" == debug ]]
  then
    python -B "$s/inference_bars.py" review "$t" <"$v/bars.txt"
  fi
  python -B "$s/fresh_reviews.py" "$t"
done
```

The fresh review command checks every physical page and saves `PAGE_RECORDS_<t>.tsv` in `run/releases/fa`. It leaves previous digest fields empty since this mode uses no earlier views. `READER_CHECKS.json` in each build folder binds the receipts, observations and test results to the linked PDF. Keep the new evidence separate from the historical bundle.

## Reproducing the recorded inspection history

The production run preserved the earlier images and notes. Its checks can be repeated using the archived inputs under `run/records/superseded`. Running `python -B run/scripts/fa/review_history.py` verifies all 1,865 entries in `fa-table/BUILD_FILES.tsv`. It matches the original page observations in `fa-warm` against the earlier source PDFs, numbered PNGs, sheets, prior linked books, replacement readings and individual proof and grid evidence. `ARCHIVED_REVIEWS.tsv` gives the counts and SHA-256 digests.

| Earlier linked reader | Preliminary views | New readings after convergence | Close endings | Order and tag crops | Sheets | Ruled grids | Branch warnings |
|---|---:|---:|---:|---:|---:|---:|---:|
| Complete | 810 | 7 | 16 | 99 | 8 | 9 | 5 |
| Diagnostic | 733 | 0 | 45 | 95 | 8 | 10 | 5 |

The seven complete rereadings were pages 18–21, 804, 806 and 808. The two linked books then showed reversed columns in the compound valuation heading at pages 470 and 443 respectively. Those earlier records keep the verdict `finding`.

For the exact reprint comparison, after the machine checks use the following procedure **instead of the fresh review commands**. Run `python -B run/scripts/fa/reprint.py compare complete debug sets basics` with `BUILD_ROOT=fatables`. For each changed physical page inspect the whole new image and enter a new observation in `direct*.txt` in the job's review directory. Use the full-page note format. Inspect the new grid crops in both books and record them with the bar command above. Then run `python -B run/scripts/fa/reprint.py gate complete debug sets basics`. This mode requires the archived results, identical page counts and identical detail images. It rejects an unchanged finding. It also rejects an attempted transfer from a different physical number or PNG digest. The per-page comparison is in `RETAINED_VIEWS.tsv`. The enlarged proof, tag and ending images are compared by file and digest in `RETAINED_DETAILS.tsv`. A change to one of those images requires fresh inspection.

## Serial and parallel validation

The book link check uses four processes for page planning and comparison with one writer for the annotations. `../toolchain/LINK_DISPATCH.json` records the serial and parallel controls on the seven-page standalone chapter. The reports agree for all seven pages, 37 links and 16,079 scanned glyphs. The individual PDF digests can differ between saves. To repeat that control with a new native chapter and its serially linked copy, use a fresh `fa_temp/reader` folder and run the following from the root.

```bash
mkdir -p fa_temp/reader
PYTHONPATH=run/scripts/fa python -B -c 'from split_truth_receipt import workers; workers()'
```

For the page health checks, `pages.py` uses up to three independent MuPDF processes on ordered groups of 32 pages. The historical control was the preceding linked complete reader with SHA-256 `bbdf4e4a6397e3ebb2cf66fc0efe9b48885b1f341eec7c7729ab0997adeca6b8`. Its original native prefix has SHA-256 `189434dada2bf219559cdb1a46d4ec0f0921e2061b73062339955486b8adca92`. The check covered 810 physical pages, 524,512 words and 3,169 linked rectangles.

The original comparison used `python -B run/scripts/fa/health_dispatch.py` in the presence of the original `fafinal` build directory. To repeat the comparison from the archive alone, run the following commands.

```bash
bash run/scripts/resources.sh 'Persian serial and parallel page health archive comparison'
python -B run/scripts/fa/dispatch_replay.py
```

The replay verifies the saved log, native manifest and recovered PDF prefix. The original unredacted engine log was checked at build time. It runs the full health scan first in a single traversal and then in 26 groups, comparing both sets of 810 numbered PNGs with the archived images. The six files below agreed byte for byte. The two digests for each file are in [HEALTH_DISPATCH.tsv](../toolchain/HEALTH_DISPATCH.tsv), whose SHA-256 is `8e9df814bced9cdcb6e38913a2fcdcb0dc4efbcc079c2774162208f0ed9fcd8a`.

| Output | Shared SHA-256 |
|---|---|
| PAGE_HEALTH.tsv | `89d3ac834e72dfdc3efe44e2b0bb3222f6868cdb1e5f96305b1c7cf23e29981b` |
| ASCII_UDF.tsv | `d86483f12a69f7f20bc98b688e3973452ef56dbd9b3035f215f8d4414cb1330d` |
| POSITION_FLAGS.tsv | `3496fb9cd263c3a2352a3532d890e034298b3333f85c5981c72a38016d6d2d43` |
| OUTLINE_FLAGS.tsv | `d5a618d4909c254c4eedd9851b5730721a3cafcbb154022083af9537239659c3` |
| SOURCE_URLS.tsv | `3cdff1f4c1a77b235f3479a9a1fe56ca127c23d1bd1a6a7711db2dd7281aaae3` |
| GATES.json | `e3b4c10600b1f832e503e16066be6b567b1e79c0f272f09e78ff017ad43e973d` |

CC BY 4.0
