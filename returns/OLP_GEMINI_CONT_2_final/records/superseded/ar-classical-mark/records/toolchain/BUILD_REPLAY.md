# Classical Arabic print sequence

Use the workspace root with the accepted English tree in `trees/en`, the Classical Arabic source in `work/locale/ar-classical`, the pinned runtime and the recorded comparison inputs. The build folder must be new. Source files remain outside it. The common restoration instructions are in `records/toolchain/RESTORE.md`. The three additional Computer Modern extension outlines in `CM_EXTENSION.tsv` were read directly from the pinned base archive to verify their hashes.

## Reproduce the TeX runs

The following sequence describes an independent cold run in a fresh replay workspace.

```sh
export BUILD_ROOT=acrepair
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

The two standalone jobs used fresh auxiliary directories. To retain cross-references in the two long jobs, this run used the first saved pass after restoring the native discharge pair. The immediately preceding run had used the first saved pass of the original print. Both earlier editions of the print layout are superseded.

| Earlier proof | Setup script in `scripts/ac/` | Evidence in `records/superseded/` |
|---|---|---|
| Before restoring the discharge pair | `build_reprint.py` | `ar-classical-discharge/` |
| After the pair and before repositioning relation marks, table descenders and tape labels | `build_restart.py` | `ar-classical-slash/` |

For each reader the earlier proof directory identifies its source changes, log, saved native PDF and individual starting file digests. In the final run the two long jobs set `WARM=acrewarm` after preparing those files. The bibliography output, auxiliary files, outline and table of contents were the only candidate inputs from earlier printings. No earlier page stream was inserted into the new output. The source and coverage files of all four final jobs come from the same edition. The progress records preserve the reported runs and page counts at each measurement.

## Verify the physical PDFs

After link processing and the reader gates, run `build_fonts.py`, `build_families.py` and `build_font_check.py` in that order from `run/scripts/ac/` using the workspace root as the working directory. The first reads every saved print recorder, verifies font-file provenance, and binds final PDF objects. The other two check named families, outputs and substitutions. The physical table tests are in `build_table.py` and `build_font_arrays.py`. The latter checks which columns are filled in each of three right-to-left pairing arrays where the engine ignores a size switch in math mode. The margin test in `build_margin.py debug` uses the final auxiliary positions and diagnostic PDF traces together.

The two reader logs each identify five rows in which the tableau package merged justifications. Use `build_justifications.py --draft` for the final proof crops and compare them with their source rules. After a direct reading is bound to each crop in `structure/justifications/VIEWS.tsv`, the same script without the option checks the stored observations and image hashes. Three separate clearance probes and their four-page controls are under `rims/`.
