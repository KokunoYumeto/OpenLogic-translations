# Classical Arabic reader checks

Run the commands below from the scratch root holding the pinned TeX environment and the calibrated fonts. Use the source manifest and pass log in the corresponding build directory to identify each printing. The work tree must be the Classical Arabic edition. Its native contract uses TRT mathematics, Eastern counter digits, physical left display tags and left-pointing implications. A Latin rule name reads left to right within that arrangement.

## Reproduce a clean reader

Use the edition build and recorder scripts first. The verification step needs the native PDF, exact log, auxiliary file, recorder bindings, CONVERGED marker and NATIVE.json. Supply empty review and release-output paths for a new printing, keeping any earlier records separately. The two standalone drivers exclude the normalization module.

```bash
s=run/scripts/ac
for t in sets basics
do
    BUILD_ROOT=acresolved bash "$s/verify_reader.sh" "$t"
done
for t in complete debug
do
    BUILD_ROOT=acresolved bash "$s/verify_reader.sh" "$t"
done
```

The PDF audit first marks the original annotations, then computes rectangles from painted glyphs and outlines. It preserves the native action, destination and all page streams, checks all glyph coverage, compares native, marked and final raster bytes at 108 dpi, then tests both byte inverses. The four-worker planner and verifier assign each physical page to one process. The merge checks global annotation and object changes. The compressed certificate records page and byte hashes. The health scan independently recomputes linked stream and raster digests, checks destinations, page and outline bounds, page ink, missing glyphs, visible placeholders, source URLs and the ASCII-bounded placeholder probe. It uses three independent workers for long readers.

The final 72 dpi PNGs are in builds/TARGET/view. Review sheets group twelve pages numbered from one. SOURCE.tsv records the page image hashes. SHEETS.tsv records the grouped previews. IDENTITY.tsv connects each native PNG and each final linked PNG to the rendered 108 dpi identity check, native and linked PDF hashes, and sheet. Identical native and linked files may share storage after this check. A different page number or image requires a fresh observation.

## Evidence supplied by a reader

Open the numbered sheets under the build root at TARGET/review/sheets, enlarging the full page or rendering at higher resolution where needed. Review the complete book, both standalones and all new diagnostic pages. Place each observation on its own line in TARGET/review/notesNNN.txt. Start with the physical page number followed by a space and the specific observation. A finding needs an explicit verdict and a new printing before release.

The magnified endmark sheets are in the structure/qed/TARGET/closeups directory. For each flagged mark, in QED.tsv order, enter its physical page, marker number, verdict and observation separated by spaces. The 1728 dpi clearance measure uses a 0.075 point raster tolerance and requires a white interior inset. An apparent gap no larger than 0.22 point triggers a separate outline test and 65-fold magnification. The test encloses all four flat-ended lines inside the marker bounds with 0.001 point of extra margin. It then requires a further clear band of 0.070 point on every side, using Bézier subdivision and winding against every adjacent glyph. Any unaccounted path remains a failure. NARROW.tsv records the raster alert, band certificate and image hash. Start and end pages are paired with the physical named destinations in the native auxiliary file.

Each table in structure/bars/TARGET/DETAILS.tsv points to a page with a baseline reversal candidate, including compound accents, upright Latin labels and grid columns. Inspect each crop and its context. The observations for these start with the page number and a space. Use one separate line per sheet for proof and tag detail observations. The required order is VIEWS, IMPLICATIONS, ITEMS, PREMISES, CONVERSIONS, each followed by the first and last row joined with a hyphen and the specific reading. Use the sheets listed under structure/math_tags and structure/proof_order. The linked item check independently resolves both ends of each of seven linked pairs in the native and annotated PDFs. It also verifies their spacing, the unlinked shaft, page and physical anchor coordinates.

Under structure/relations/TARGET, inspect each sheet of transverse strokes. Enter its first and last numbers joined with a hyphen, a space and the observation. Each mark must have an interior witness shared with the intended relation contour. A semantic tack has two horizontal strokes and a vertical bar. Use the horizontal component for this comparison. For figures/TARGET/CONTACTS.tsv enter one line per ambiguous contour, starting with its one-based row number and a space. A dotted boundary or clipped path can overlap the conservative bounding rectangle without obscuring any sign. Every candidate requires an individual enlarged inspection.

To replay the observation binding, set the shell variable `t` to the target and `BUILD_ROOT` to the directory used above. The endmark and detail commands accept empty input when the corresponding index is empty. For the bar index use only the two books. Keep all earlier observations on their own printing.

```bash
export BUILD_ROOT
python -B "$s/pages.py" bind "$t"
python -B "$s/relations.py" record "$t" < "$t.relations"
python -B "$s/figures.py" review "$t" < "$t.figures"
python -B "$s/st_qed_notes.py" record "$t" < "$t.endings"
python -B "$s/reader_checks.py" details "$t" < "$t.details"
if [ "$t" = complete ] || [ "$t" = debug ]
then
    python -B "$s/inference_bars.py" review "$t" < "$t.bars"
fi
python -B "$s/reader_checks.py" gate "$t"
```

The final command rechecks the receipt, PDF, auxiliary, page, image and observation identities. It requires clear physical proof and figure checks, all obligatory visual records, no outstanding position issue and an exact count match. The resulting READER_CHECKS.json lists the evidence digests. A preliminary scan of a printing still awaiting references is for triage alone.

## Earlier printing reviewed at the same physical page

Use an earlier printing only when its PDF is preserved. In this case set `k` to the printing number under `acrepair/complete/passes` or `acresolved/debug/passes` and run `python -B "$s/warm_review.py" prepare "$t" "$k"`. The input is retained under records/superseded/ar-classical-warm. Enter page observations in the review directory beside that printing. Use the register operation with the same target and printing to bind those notes. Once both the original and converged reader previews exist, use the compare operation. A note is carried forward only when physical number, 72 dpi PNG hash and 108 dpi RGB hash all agree. Store fresh views in separate numbered notes files in the converged review directory. The final gate compares both image hashes against the linked PDF a second time. RETAINED_VIEWS.tsv distinguishes transferred records from fresh observations.

## Isolated directions and symbol extraction

The earlier layout supplied a sparse compatibility map that the pinned engine interpreted positionally. The paired 43-page trials in proof_trials demonstrate the glyph-name remedy with identical font origins. The only active preamble change is recorded in CHANGES.tsv there. The subsequent proof_trials/PERMUTATION.tsv gives the original restored rule labels, a temporary layout-only experiment, and the final source form with the two explicit native identifier wrappers. Only the source solution is used for the book. Both corrected pages have identical 108 dpi samples across the two solutions. The paired-label check runs separately on each final linked book.

The relation trial covers seven units. Under proof_trials/overlay, control keeps the original math callback. The intermediate short-tack experiment offsets the overprint by the width of the next glyph, which leaves seven split tacks wrong. The selected callback measures the full composite. It also prevents the bidi scanner from treating legacy CMSY symbol positions 48 through 57 as ASCII digits. The driver commands are `python -B "$s/overlay_probe.py" 7 ctrl`, then the same with `7 fixed` and `8 fixed`. Use `python -B "$s/relations.py" pilot` only in a clean comparison workspace retaining the old reader PDFs and both original standalone readers. The authoritative preprint comparisons and visual observations are in PAIRS.tsv and INSPECTIONS.tsv. A generated page preview before convergence cannot certify a link or an ending. The actual reader gate requires resolved anchors, converged proof locations and the final release digests.

## Additional controls on the last two impressions

Run `python -B "$s/interim_links.py" slash-debug mark-debug slash-complete mark-complete` to compare the first diagnostic margin calibration with the following impression and with both contemporaneous complete printings. This plans rectangles against the original paint in the four preserved PDFs. Only the first diagnostic has unresolved contacts, at physical pages 148, 348 and 365. The native, marked and projected files for release require the full coverage test and byte inverses in the final gate.

The next complete impression introduced one additional combining stroke in the now populated pages. Of 334 marks, the only remaining misplaced sign lay before a scoped entailment box on page 271. The diagnostic had the same exception on page 258 among 310 marks. To check the narrowed unit, restore the earlier Lua file from the superseded ar-classical-mark support and run the two commands `python -B "$s/boxed_relation.py" ctrl` and `python -B "$s/boxed_relation.py" fixed` with that file available in the earlier build root. Check the two sheets and the three position pairs for each run in proof_trials/overlay/boxed. The fixed variant measures the next horizontal box as well as a simple glyph advance. The final mandatory link, proof and shape probes apply to the full readers.

For the earlier full-book scans, use `BUILD_ROOT=acrepair python -B "$s/initial_reader.py" "$t" 1` and `python -B "$s/mark_checks.py" "$t"` with each book target. Each enlarged contour observation uses its row number and a space as for the current reader. Submit them with `python -B "$s/mark_checks.py" record "$t"`. Output is tied to the earlier PDF in records/superseded/ar-classical-mark. The intermediate complete and diagnostic proof counts are short by fourteen and thirteen respectively. In the reduced runs, compare each context twice in toolchain/ending_trials. TRIALS.tsv lists the style, trace and PDF hashes. VIEWS.tsv identifies the exact seven repaired terminal crops per context. The production vertical-mode terminal applies only at the end of an open proof.

## Intermediate preview registration

In the first preview, `warm_review.py` computes a SHA-256 for each 72 dpi image and the corresponding 108 dpi RGB sample array, checks the physical sequence and stores the native PDF and two image indexes. Use `python -B "$s/warm_review.py" archive "$t" "$k"` to check the preserved preview files separately. If a checkpoint falls during inspection, the `partial` operation records just the observed pages in INSPECTED.tsv. Running `register` afterwards checks agreement with every earlier note before it emits READINGS.tsv. The `compare` command must follow creation of the converged preview. It writes only approved matches to notes-retained.txt. A former finding must be replaced by a changed image or removed page and every changed page present in the new PDF must have a new observation. The last gate checks the same comparison against the annotated PDF, with a separate proof row for each physical page.

Run `python -B "$s/terminal_scan.py" "$t"` when replaying the first corrected impressions preserved under records/superseded/ar-classical-terminal. This requires the original output and auxiliary file at acresolved/TARGET/passes/1 and registers the first corrected proof and overlay counts. Its outputs remain distinct from the final linked reader checks. The ledger helper `detail_ledger.py` separates the reduced trials, the physical early readings, and the final proof and contact details. A ledger entry binds one inspected page, closure, issue, or detailed image sheet. The final book step uses `python -B "$s/detail_ledger.py" complete debug` after both targets pass, including their margin and font checks.

## Detailed ledger bindings

After each final READER_CHECKS.json exists, revalidate its entire reports map and add the page health, physical link, overflow-control and Latin-order checks using `python -B "$s/detail_ledger.py" "scan_$t"`. For each book this also verifies the two page hashes and classifications in RETAINED_VIEWS.tsv. For a proof flagged by the raster check the exact contour certificate gives a lower bound on separation. At the second marker of diagnostic page 122 the 0.070 point band leaves the bottom dot outside the upper right corner. The recorded number is the width of that certified band.

After both sets of tableau crops and the two split valuations have their observations, `python -B "$s/detail_ledger.py" warnings tables` binds the five merged justifications in each book and the independently calculated nine rows of each valuation table. The warnings are checked against the saved log of each producing build. The two companion excluded-middle readings, calibrated margin positions and restored terminal comparisons use the separate build detail script.

## Both sides of the double arrows

The original arrow index uses text-transition for a character following an arrow in the Scheherazade font. That font also supplies the Arabic mathematical initial made from alif with hamza, so the category alone does not distinguish mathematics and prose. The supplemental index under structure/arrow_neighbors records the two neighboring positions of every double arrow, skipping the painted label and shaft of an extensible composite. Its code fields use the matching alphabet in st_fcenter.py. INITIALS.tsv independently reads the original accent and base glyphs before any alias. At a line or proof-level break the next painted character can lie on the opposite side. Each such apparent reversal gets a crop. Use the full numbered page alongside it where line wrapping calls for more context.

Run these checks for each book after the proof_order report exists. Each review line starts with the range from SHEETS.tsv, a hyphen between first and last and a space before the specific observation. Only a cleared sheet belongs in the successful review file.

```bash
python -B "$s/arrow_neighbors.py" sides "$t"
python -B "$s/arrow_neighbors.py" raw "$t"
python -B "$s/arrow_neighbors.py" record "$t" < "$t.neighbors"
python -B "$s/arrow_neighbors.py" verify "$t"
python -B "$s/arrow_neighbors.py" register "$t"
```

One diagnostic position has no following glyph on its page. Physical page 169 ends immediately after the double arrow in the conclusion of the cut tree. The check compares the last nine painted characters in context, the page and arrow numbers, the baseline, and line 37 of the first-order sequent calculus unit provability-consistency.tex. The source also ends that sequent immediately after the arrow. The proof continues in prose on page 170. All other missing-neighbor cases remain errors.

## Navigation titles and preserved observations

For both books, `verify_reader.sh` runs `outline_apply.py` between link projection and the health scan. It recovers the missing identifiers in 23 complete and 21 diagnostic navigation entries from the exact heading and destination pairs selected by `outline_titles.py`. The output records are OUTLINE.tsv and OUTLINE.json in each build. The earlier reader PDF and compressed link certificate are under records/superseded/ar-classical-outline/TARGET/builds. Each revised file starts with the entire earlier PDF. The inverse uses the previous byte count in OUTLINE.json followed by the marked and native byte counts in the earlier certificate. Object comparisons allow changes only in the listed title fields and the new cross-reference stream. All named destinations, actions, page contents, and 108 dpi page renders are compared again. Run `python -B "$s/outline_ledger.py" complete debug` to check the two title lists and their inverse receipts against the actual files.

During this run the complete reader had already passed printed-page inspection when the navigation issue arose. Before revising its titles, `python -B "$s/outline_archive.py" complete` saved the old reader records and image index. Earlier digest-specific reports were set aside before regenerating their replacements. On a fresh build the navigation pass runs before first review and needs no historical transfer. To follow the transfer recorded here, use the retained pre-revision records and the finished build in a separate verification copy. Use `python -B "$s/outline_rebind.py" review` to check all 1,109 earlier PNG hashes, including each numbered page, and both page identity tables. This step recomputes the page bindings and reader gate. Its ledger operation uses the current navigation identifiers for the checks on the revised complete reader, preserving the earlier statements. After the printed page registrations, `python -B "$s/outline_rebind.py" check` validates the 1,613 pairs in structure/navigation/CHECK_LINKS.tsv. Do not register the revised complete reader under any of the earlier identifiers. The diagnostic views were first bound to the reader with its revised titles.

CC BY 4.0
