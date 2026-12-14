# Reconstructing the TeX installation

The three Drive inputs whose names start with `OLP_WHOLE_FINISH` in the new `records/INPUTS.tsv` supply the restoration code and pinned manifests. No textbook tree from those earlier inputs enters the build. The five downloaded pieces of the two larger ZIPs matched both the split manifest and the earlier continuation's separate record. The reconstructed ZIPs matched the byte counts and SHA-256 values in this run's prompt.

Use the work root containing the uploaded prompt in `upload`, the previous continuation under `cp`, the accepted English tree in `trees/en`, and the current continuation in `run`. Place the two sets of split files and checkpoint 26 part 1 under `depot` and name the split manifest `split_toolchain.json`. The following commands verify the input archives, extract only the required restoration files, configure the runtime, and test the installed files.

```sh
bash run/scripts/resources.sh toolchain_restore
python -B run/scripts/inputs.py depot/OLP_WHOLE_FINISH_8_checkpoint_26_part1.zip
python -B run/scripts/runtime_inputs.py
python -B run/scripts/runtime_setup.py
python -B run/scripts/runtime_verify.py
source runtime/work/tex-env.sh
```

The auxiliary programs of checkpoint 09 perform the installation and bind the shared link tools to the accepted English. The current wrapper directs measurements to this run's resource log and invokes the old helper scripts at their extracted locations. The Pashto printers use the edition's link tools. The shared helper comparison in `LINK_BINDING.tsv` verifies the separate reusable installation.

## Evidence

- `PARTS.tsv` gives the manifest and five part hashes. Once both the individual part digests and whole-archive digest were verified, only the assembled archive was needed. Rereading the exact part boundaries of the assembled files reproduced the checks.
- `SOURCES.tsv` identifies eight files used from the three archives. `SOURCE_ARCHIVES.tsv` records the 25 pinned Debian packages and the separate fixtounicode ZIP. Package extraction retained 133,431 files and 1,742,597,944 bytes. The two Docstrip products have their own hash checks.
- `CP09_COMPARISON.tsv` compares three host executables, 19 package lookups, 11 font families, 25 package archives and two generated package files with checkpoint 09. Each matched. Three freshly generated TeX formats have separate digests, as expected for a new installation.
- `FONT_RESTORE_ps.tsv` covers the 298 Pashto font, metric and map rows of checkpoint 09. All 290 distribution-file rows matched by size and SHA-256. The eight remaining entries represent two generated maps in four jobs. Each retained its original size and has a different raw digest from checkpoint 09.
- `MAP_REPLAY.tsv` tests the regenerated maps under a second output directory. Only the two directory comments on lines 1 and 6 changed between these fresh runs. Both copies of the pdfTeX map contain 39,987 identical command lines. Neither copy of the DVIPDFMx map contains commands. The earlier maps survive as hashes alone, so the fresh test establishes reproducibility across locations for this installation. It does not establish a byte comparison of the earlier map bodies.
- The release font inventory retains the original standalone map identities and uses the observed conversion inputs for each freshly built reader. To bind these after the checks for both readers, run `python -B run/scripts/ps_complete_fonts.py`. The script verifies each PDF subset and its source file, then produces the inventory for Pashto. Later editions can extend the combined inventory from the per-edition files.

Code is MIT licensed. This record is CC BY 4.0.
