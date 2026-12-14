# Classical Arabic print sequence

Use the workspace root with the accepted English tree in `trees/en`, the Classical Arabic source in `work/locale/ar-classical`, the pinned runtime and the recorded comparison inputs. The build folder must be new. Source files remain outside it. The common restoration instructions are in `records/toolchain/RESTORE.md`. The three additional Computer Modern extension outlines in `CM_EXTENSION.tsv` were read directly from the pinned base archive to verify their hashes.

## Reproduce the TeX runs

The following sequence describes an independent cold run in a fresh replay workspace.

```sh
export BUILD_ROOT=acresolved
unset WARM
for job in complete debug sets basics
do
  bash run/scripts/ac/build.sh "$job" &&
  python -B run/scripts/ac/build_check.py "$job" || exit 1
done
python -B run/scripts/ac/build_identity.py
```

The script copies the source subset and a separate font cache, checks the 1,853 armed callbacks, and regenerates the coverage inventory before starting LuaLaTeX. The complete reader also has a post-build coverage audit. The release checks compare the generated files, the copied inputs, recorded paths, the package sources and the accepted English digests. The final print manifest has 872 files. A clean run can vary in timestamps, generated revision text, pass count and PDF identifiers. Compare the substantive page, recorder, log and coverage checks in addition to checking the hashes of any retained PDFs.

## Recorded starts

The two standalone jobs used fresh auxiliary directories. The two long jobs used the saved first printing of each previous revision to start the next run with existing labels. All three earlier print layouts are superseded.

| Earlier proof | Setup script in `scripts/ac/` | Evidence in `records/superseded/` |
|---|---|---|
| Before restoring the discharge pair | `build_reprint.py` | `ar-classical-discharge/` |
| After the pair and before repositioning relation marks, table descenders and tape labels | `build_restart.py` | `ar-classical-slash/` |
| Before supplying vertical proof endings and adjusting the boxed negation | `build_resolved.py` | `ar-classical-mark/` |

For each reader the earlier proof directory identifies its source changes, log, saved native PDF and individual starting file digests. In the final run the two long jobs set `WARM=acmarkwarm` after preparing those files. The latest bibliography output written by BibTeX after the first pass, auxiliary files, outline and table of contents were the only candidate inputs from earlier printings. No earlier page stream was inserted into the new output. The source and coverage files of all four final jobs come from the same edition. The progress records preserve the reported runs and page counts at each measurement.

## Verify the physical PDFs

After link processing and the reader gates, run `build_fonts.py`, `build_families.py` and `build_font_check.py` in that order from `run/scripts/ac/` using the workspace root as the working directory. The first reads every saved print recorder, verifies font-file provenance, and binds final PDF objects. The other two check named families, outputs and substitutions. The physical table tests are in `build_table.py` and `build_font_arrays.py`. The latter checks which columns are filled in each of three right-to-left pairing arrays where the engine ignores a size switch in math mode. The margin test in `build_margin.py debug` uses the final auxiliary positions and diagnostic PDF traces together.

The two reader logs each identify five rows in which the tableau package merged justifications. Use `build_justifications.py --draft` for the final proof crops and compare them with their source rules. After a direct reading is bound to each crop in `structure/justifications/VIEWS.tsv`, the same script without the option checks the stored observations and image hashes. Three separate clearance probes and their four-page controls are under `rims/`.

The two paired probes of vertical endings are in `ending_trials/`. Each reproduces seven absent squares on its control, then binds seven restored left squares in the revised run. The abbreviated drivers can leave cross-references to omitted chapters unresolved. The finished readers are checked separately for references, proof counts, order and clearance.

Each earlier reader pair was stopped after its first proof and any further closed printings had been saved. Use the `PASSES.tsv` entry for individual completed runs. The `STOPPED.tsv` entries identify the subsequent unfinished runs by their last console write and superseding changes. No unfinished run is counted as having printed a book.

The current layout applies the proof-end adjustment only if there is a pending mark, no deferred position and the proof is ending in vertical mode. Use `build_terminal.py --before` and `build_terminal.py` to compare the unused auxiliary writes of the preceding revision with the new printed squares. The seven and six individual auxiliary seeds for the complete and diagnostic books are specified in `WARM_START.tsv`.

## Detail comparisons

The diagnostic's first print reused old note positions. The new endings changed some line locations, so the first print displaced 25 notes across six pages. The initial trace is under `records/superseded/ar-classical-terminal/debug/margins/`. Use `build_first_margin.py --first` with the original first auxiliary file and the saved PDF to repeat the test. Its later comparison requires the same mark IDs and dimensions in the final auxiliary file and checks the placement of every displaced note.

Once both linked PDFs have a completed reader gate and a clearance table, run `bash run/scripts/ac/build_gate.sh` in the workspace root. The script collects the recorder and physical evidence described above. Its history and warm-input checks refer to the recorded run, including the earlier auxiliary directories.

The 23 detail readings in `CLOSE_READINGS.tsv` cover the ten pairs of adjacent justifications, four repeated proofs and nine specific table, state or label positions. Run `python -B run/scripts/ac/build_observations.py` after the draft extraction. It requires the same physical page as well as identical crop bytes for each reading. Run `python -B run/scripts/ac/build_justifications.py` to require those identities again against the two final linked PDFs and retain the final ten crops with their log and source locations. A changed crop needs fresh inspection.

The archived diagnostic second print under `records/superseded/ar-classical-terminal/debug/pass2/` precedes reader-link processing and bookmark revision. `build_first_margin.py --second` identifies the 45 lines whose stored values changed between the first and second passes. The third auxiliary file must match the second.

The complete reader received its final navigation titles after its initial physical checks. `build_old_outline.py --compare` compares every initial font and table receipt with its successor. The PDF digests in the two JSON reports change. All other recorded values, table images and embedded font receipts match. The diagnostic receives its revised navigation before final physical checks.
