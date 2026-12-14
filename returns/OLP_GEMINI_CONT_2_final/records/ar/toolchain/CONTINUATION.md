# Arabic reader build and font evidence

The complete, complete_machrek and debug jobs each start from the 13 December edition tree and the 20 checked auxiliary files of the preceding checkpoint. The seed list and its original native PDF digests are in `records/ar/proof_tables/INPUTS.tsv`. Neither a prior PDF nor a prior engine log is a build input. The chapter and section examples use separate clean directories.

## Reproduction

From the workspace containing the accepted English tree, the present edition, the installed toolchain and the previous checkpoint under `cp`, verify the input hashes and assemble the three sets of starting files.

```sh
python -B run/scripts/ar/resume_aux.py
python -B run/scripts/ar/resume_fonts.py restore
export BUILD_ROOT=arproofs
for target in complete complete_machrek debug
do
    bash run/scripts/ar/proof_run.sh "$target"
    python -B run/scripts/ar/resume_passes.py "$target"
done
```

Each job uses an independent Lua cache and can run concurrently with the other two. Each job's `PRINT_RUN.tsv` identifies the native PDF, engine log and auxiliary file for every pass. The matching `CONVERGENCE.tsv` compares the final auxiliary files against the starting digests. The `PRINT_COMPARISON.tsv` digests compare the native PDFs after replacing just one pair of identical PDF dates and one pair of identical file IDs in memory. The files stay untouched. The chapter and section commands are `bash run/scripts/ar_standalone.sh sets` and `bash run/scripts/ar_standalone.sh basics`.

After the link, page and recorder checks have produced the native and linked PDFs, run the following from the same workspace.

```sh
python -B run/scripts/ar/resume_views.py
python -B run/scripts/ar/resume_digits.py
python -B run/scripts/ar/resume_fonts.py
```

The extra enlarged views of the Machrek modal tables and disjunction rules have a separate comparison under `records/ar/comparison/machrek-enlarged`. The views of physical pages 506, 509, 512 and 662 can be generated again from the first native printing and the final linked PDF.

## Reading the font tables

The previous Arabic first-pass and converged reader tables together identify the expected files. Compare the first-pass tables under `records/ar/toolchain/first_pass` and the converged tables under the earlier checkpoint’s `records/superseded/ar-tables/records/toolchain`. The first pass reads additional outlines as the Lua cache fills. Host DejaVu Sans Mono appears in the output log even on passes where the recorder omits it. The source of each PDF font is identified by the resolved output path and confirmed by its PostScript name, file digest and embedded stream.

- `font_passes` contains the original log and recorder digests, the counts of each recorded font file read and one output flag for each outline. The tables cover every pass of the three books. For each chapter or section example, the script checks the final recorder and compares the output paths of all three passes in its console.
- `FONT_BINDINGS.tsv` compares the actual file hashes with the preceding checkpoint. The standalone files draw on the same pinned input set as the books. For the regenerated pdfTeX map, consult the directory-independent command comparison in `records/toolchain/MAP_REPLAY.tsv`. The original map body is unavailable for a direct comparison.
- `FONT_SUMMARY.tsv` gives file and object counts and the names of the legacy Type 1 subsets without an explicit ToUnicode stream. Each build's `FONTS.tsv` binds the embedded bytes to the input file on the final PDF. The same embedded bytes and CMap hashes are checked on the native PDF.
- `MACHREK_DIGITS.tsv` checks all mathematical digit glyphs output by the dedicated Machrek face. Its ten ASCII slots select the original XITS Math Arabic-Indic outlines. The script compares every drawing operator and advance width with the original face and with the CFF subset embedded in the PDF. The text map retains the original ASCII codes. XITS Math is the source of the derivative, which is the face loaded by the notation profile.

The combined inventory under `records/toolchain` gives each target’s inputs and source origin. Code is MIT licensed. This record is CC BY 4.0.
