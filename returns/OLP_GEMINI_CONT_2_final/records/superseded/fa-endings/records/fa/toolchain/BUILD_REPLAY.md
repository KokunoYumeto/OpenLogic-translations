# Persian reader builds

The four isolated jobs start with identical copies of the locale print inputs. The source hashes are in `build-input.tsv`. The three generated files are compared separately in `coverage-input.sha256`. The coverage tool checks all 722 units against the accepted upstream tree, including the eight inline subfiles. The Lua cache is copied privately to each build.

## How to regenerate the jobs

Use the restored TeX environment and the accepted English tree at `trees/en`. Apply the Persian release delta to its base in `work/locale/fa`. From the project root, use a fresh output directory and leave `WARM` unset. The following commands describe a clean replay. The log capture preserves the timestamps from the build observer.

```bash
set -euo pipefail
mkdir faproofs
for job in complete debug sets basics
do
  bash run/scripts/fa/build.sh "$job" >"faproofs/$job.log" 2>&1
  bash run/scripts/resources.sh "Persian native postflight $job"
  python -B run/scripts/fa/build_check.py "$job"
  bash run/scripts/fa/verify_reader.sh "$job"
done
bash run/scripts/resources.sh 'Persian font and margin evidence'
python -B run/scripts/fa/build_fonts.py
python -B run/scripts/fa/build_families.py
python -B run/scripts/fa/build_margin.py debug complete
```

`verify_reader.sh` handles machine checks and generates review sheets. Page observations require visual inspection and a separate binding step against the actual output. Generated timestamps, PDF identities and pass counts can differ in another run.

## Launch evidence

The recorded run used four concurrent jobs. The two standalones started empty. The complete and diagnostic readers were preloaded with auxiliary files from earlier calibration runs. `WARM_START.tsv` identifies the six files per job and the corresponding trial PDF digests. No trial source, layout, PDF or result was used to certify the finished jobs. A clean replay regenerates these auxiliary files. The initial complete calibration observer read the reported byte count before the file trailer had flushed. The actual first print was subsequently checked for the logged length, page count and intact trailer. The production observer waits until the driver opens the completed log before copying a pass.

`BUILD_PROGRESS.tsv` records snapshots of the live consoles. A blank page token means no complete token was detected at that observation. The token may be a printed page number and does not certify a page count. `BUILD_PASSES.tsv` lists only completed PDF snapshots. `build_progress.py` can refresh both from this running workspace. It checks the original auxiliary files and is separate from clean replay. The definitive postflight records are `NATIVE.json` and `PRINT_RUN.tsv` in each target folder, followed by the linked PDF checks in `GATES.json`.

Each final font file is tied to a pass recorder or an engine output line. The active configuration names Latin Modern Mono for typewriter text. The font declarations, output subsets, opened faces without a final subset and same-family style warnings are distinguished in the per-target font records. The preamble names no alternate code font. Outline files found in the PDF are compared before and after the link step.
