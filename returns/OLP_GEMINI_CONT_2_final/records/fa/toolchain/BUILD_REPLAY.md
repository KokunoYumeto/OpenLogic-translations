# Persian reader builds

The four isolated jobs start with identical copies of the locale print inputs. The source hashes are in `build-input.tsv`. The three generated files are compared separately in `coverage-input.sha256`. The coverage tool checks all 722 units against the accepted upstream tree, including the eight inline subfiles. Each job has a private Lua cache.

## Clean replay

Use the restored TeX environment and the accepted English tree at `trees/en`. Apply the Persian release delta to its base in `work/locale/fa`. From the project root, use a fresh output directory and leave `WARM` unset. The log capture preserves timestamps from the build observer.

```bash
set -euo pipefail
export BUILD_ROOT=fatables
mkdir fatables
for job in complete debug sets basics
do
  bash run/scripts/fa/build.sh "$job" >"fatables/$job.log" 2>&1
  bash run/scripts/resources.sh "Persian native postflight $job"
  python -B run/scripts/fa/build_check.py "$job"
  bash run/scripts/fa/verify_reader.sh "$job"
done
bash run/scripts/resources.sh 'Persian font and margin evidence'
python -B run/scripts/fa/build_fonts.py
python -B run/scripts/fa/build_families.py
python -B run/scripts/fa/build_font_check.py
python -B run/scripts/fa/build_font_arrays.py
python -B run/scripts/fa/build_margin.py debug complete
python -B run/scripts/fa/build_margin_contact.py
python -B run/scripts/fa/build_justifications.py
```

`verify_reader.sh` handles machine checks and generates review sheets. Page observations require visual inspection and a separate binding step against the actual output. Generated timestamps, PDF identities and pass counts can differ in another run. The historical margin contact check also requires the initial diagnostic copy and auxiliary file identified below. A change in any justification image requires a new reading.

## Production history

The recorded reprint used four concurrent jobs. The two standalones started empty. The complete and diagnostic readers began with the converged auxiliary and bibliography files from the preceding layout. The inventory in `WARM_START.tsv` identifies seven files for the complete book and six for the diagnostic, with the preceding PDF digests. A clean replay regenerates these files. The observer waits until the driver opens the completed log before copying a pass.

The initial layout left a proof mark on the right in the definition of derivability. All four readers were rebuilt after a change to the figure layout Lua file. The earlier standalone readers, reviewed pages, initial progress and inputs are recorded under `records/superseded/fa-endings`. The corresponding comparison of matching auxiliary states is in the next layout's `LAYOUT_*` files.

The next layout passed the automatic gates but split a mathematical expression into reversed columns in the valuation table on physical pages 470 and 443 of the long readers. Its build records and file digests are under `records/superseded/fa-table`. Only `open-logic-page-layout.sty` changed between that build and the new jobs. The change targets that exact eight-column table. `build_scope.py --table` compares complete native page streams and auxiliary files with the archived layout for each new long-reader printing and the converged standalones in this workspace. A separate test in `table_value.py` checks both the header and the values against the source and an independent computation.

`BUILD_PROGRESS.tsv` records snapshots of the live consoles. A blank page token means no complete token was detected at that observation. The token may be a printed page number and does not certify a page count. `BUILD_PASSES.tsv` lists only completed PDF snapshots. `build_progress.py` can refresh both from this running workspace. It checks the original auxiliary files and is separate from clean replay. The definitive postflight records are `NATIVE.json` and `PRINT_RUN.tsv` in each target folder, followed by the linked PDF checks in `GATES.json`.

## Font evidence

Each font file is tied to a pass recorder or an engine output line. The active configuration names Latin Modern Mono for typewriter text. TeX Gyre Pagella and Heros supply Latin text, and the edition supplies its two Scheherazade files. The declarations, output subsets, faces opened without a final subset and same-family style warnings are distinguished in the per-target font records. The final subset bytes, Unicode maps where present and source postscript names are compared before and after the link step.

The two books request three Scheherazade styles unavailable in the source's pair of files. These retain the family and weight and use the upright face. The log also distinguishes unsuccessful bold style probes for the monospaced font, the text family's slanted-to-italic search and the CM Bright driver's declared italic math alias. The correspondence between that alias, its design-size metrics, the TeX map and the actual embedded Type 1 files is in the per-reader family reports. Those reports also count ignored size commands in math mode and record the size-difference warning. Type 1 subsets lacking explicit Unicode maps are identified separately for text extraction.

The six size-command notices in each book concern three arrays in the section on an alternative pairing function. The command occurs in math mode and each display produces two such notices. The long-reader array check compares all ten header positions and each printed or empty slot in each array with the source. For each of the 23 printed pairs per reader, it also recomputes the column number and compares the physical centers. The spanned rows remain aligned on complete page 50 and diagnostic page 44.

The separate `build_font_check.py` tests the release records directly. It reconciles every per-pass lookup with the toolchain or locale, then verifies each object in the linked PDFs and the corresponding rows in the shared inventory. It does not depend on transient auxiliary files.

## Diagnostic margins

The first diagnostic print showed a stale saved position under a link in the section on Banach and Tarski. `BANACH_LINK.tsv` follows both affected labels across the printings by identifier, dimensions and ink bounds. The initial comparison uses the diagnostic PDF and auxiliary file identified by the receipts in `records/fa/axiom_trials/first-debug`. The final position check uses the linked diagnostic copy. `MARGIN_METRICS.tsv` accounts for measurements without a shipout position by pairing consecutive runs with the following measured boxes on the page.

CC BY 4.0
