<!-- SPDX-License-Identifier: CC-BY-4.0 -->
# Modern Standard Arabic distribution review

All 137 remediation entries agree with the supplied baseline, preflight findings, candidate and release delta. No edit in this ledger removed textbook prose, a contributor credit or a licence condition. The source status hashes match all 722 translated units.

## Changes to retained files

The comparison covered 13,262,992 original lines in 121 files, including all six decompressed review indexes. Each of the 12,268 recorded positions has a matching pair of hashes. Of those positions, 12,242 change machine prefixes only and 14 repair malformed path escapes in agreement with a separate September 7 witness. Four log records cover 13 user-directory prefixes across wrapped lines. Two Python byte tests have identical syntax trees, two archival publication lines now take addresses from the environment, and three examples describe user directories in words. One contact address was removed from the copyright comment in the proof style. Richard Zach’s name, the copyright year, the licence notice and all executable style lines remain. The complete per-file results are in `MODIFICATIONS.tsv`.

## Older distributions

`RETIREMENTS.tsv` identifies six retired PDFs and ten ZIPs from earlier distribution routes. The supplied packager names eleven. The five additional ZIPs are the September 12 Sets supplement and four September 27 review bundles. The PDF creation dates and ZIP member timestamps distinguish earlier material and are not treated as publication dates. The ten archives passed CRC checks across 2,941 members, including 1,580 earlier TeX inputs. The five embedded licence copies agree with the retained root licence after line-ending normalization. These retired files remain identifiable by their original hashes in the supplied tree at `3fb1de48cf72`.

## Dependencies

A search of 18,013 candidate files, with gzip and EPUB contents expanded as streams, found 81 occurrences of retired filenames in 39 files. `REFERENCES.tsv` identifies each document or tool and its purpose. The September 30 review replay and publication checks consume the original review ZIP. The migration inventory describes the publication tool as a live script because it received a path update. Historical verification requires the archived distribution. The current release instructions explain that distinction. Archived checksums remain records of earlier packages.

The current README files and contribution guide have valid local links. The current build entry points and the five TeX recorder files identified in `BUILD_INPUTS.tsv` contain no dependency on a retired filename. No old publishing script was executed. This check covers the recorded builds and literal filenames in the candidate tree. It does not certify that arbitrary historical build routes can be replayed from the new tree alone.

Run `python -B run/scripts/ar_remediation_review.py` from the restored workspace with its original Arabic baseline, working candidate, release inventories and five job recorders. Only the four TSV files in this review directory are regenerated. After another typesetting pass, append `--refresh-inputs` to repeat only the five dependency checks and update `BUILD_INPUTS.tsv`.
