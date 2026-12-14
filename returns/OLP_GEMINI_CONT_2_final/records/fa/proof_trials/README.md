# Persian proof and link trials

These are partial trials. No whole-reader verdict follows from them.

## Paired layout test

The same complete-reader driver loaded 32 named coverage units, rendering 45 pages in two LuaLaTeX passes per version. Omitted units leave external references unresolved. Both trials had zero missing characters and zero overfull boxes.

The control exposed 396 reversed sequent arrows, 10 reversed premise groups, 7 reversed linked implications, 5 outward tag pairs and 3 misplaced permutation arrows. The modified layout cleared all five sets of findings with matching counts of 534 implication arrows, 11 identified premise groups and 15 identified tag pairs. The seven numbered implications retained all 14 original destinations. Two numbered rule labels remained on the list side.

The driver, PDFs, coverage CSVs and measurements are under ctrl and fixed. The control style digest is for the supplied open-logic-page-layout.sty in the restored Persian repository. The edited layout sources are under fixed. CHANGES.tsv gives the two file changes installed in the edition. RESULTS.json binds the inspected files. The original reader trials started before installation and cannot be used to approve the corrected layout.

To repeat in a separate scratch directory, run the following from the workspace root with the restored runtime. Subsequent edits to other inputs can change the measurements, so preserve this trial and write fresh records to a separate destination when comparing another input tree.

```
python -B run/scripts/fa/order_probe.py probe2 ctrl
python -B run/scripts/fa/order_probe.py probe2 fixed
```

## Standalone link projection

The provisional chapter and section each passed geometry and inversion checks. The chapter had one exposed placeholder. Seven GitHub source links across both targets omitted their directories. See standalone/TRIALS.tsv and both NATIVE_FINDINGS.tsv files. The full checks remain open pending repaired inputs and new builds.

## Pending at checkpoint 02

The full readers are still in trial. Recheck the converged native logs, source paths, link geometry, page health, proof order, tag direction, diagram spacing, proof starts and all end marks on each final build. Inspect every shipped and standalone page and each diagnostic page identified by repair, change or gate. Bind observations to final PDF and page hashes. The trial files above carry no release page verdicts.
