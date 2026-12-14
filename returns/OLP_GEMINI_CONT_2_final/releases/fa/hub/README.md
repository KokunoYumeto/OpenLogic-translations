# Persian catalogue card

Apply the card diff `HUB.patch` with `git apply` against hub `a5d320026a8513f1a4c62314ad2f07c8ec0f63d8`. It changes only `catalogue/legacy/openlogic-fa-ir.json`. The proposed download order is the complete PDF followed by its editable ZIP. The earlier PDF, source files and two single-unit samples remain together under fa-ir-olp-0722-complete-r11-20261001. The release selection names the evidence path that the publisher will populate.

## Local verification

The patch was applied in reverse and then forward. The supplied `node scripts/validate-site.mjs` passed on the original tree and with the card diff alone. That check reads the existing generated catalogue. With the new catalogue projected, the original validator **failed** because it requires the active Persian release to remain R11. The release, download order, sample readers, online guide and evidence in those checks all describe the October files.

The separate `VALIDATOR_COMPATIBILITY.patch` applies only to `scripts/validate-site.mjs` at this hub revision. It retains the R11 assertions on those files and adds checks of the new Persian catalogue, the two selected downloads and their tag. Its local check `node scripts/validate-site.mjs --fa-local-preview` passed. Without that flag the validator also requires a real anonymous public receipt. In this local rehearsal that check failed as expected because no release has been fetched. See `VALIDATION.json` for each run. The three offline Node test suites also passed (29 tests). The publisher needs this compatibility change or equivalent current hub support before checking the regenerated catalogue.

The offline check assembled the Persian legacy source with the hub's registry reader and exercised the generator's release selection and rendering functions against the staged filenames, sizes and digests. It held unrelated releases and textbook sections at the supplied snapshot. This reproduced the seven original files before the change and reproduced the projected files on a second run. A one-byte change in the supplied PDF size was rejected by the generator's selection rule.

## Generated comparisons only

Do not apply or commit the files under `check-only/`. They show the expected generated catalogue, using 2026-12-13 as the local stage date. Real release time, asset metadata and intervening publications may differ. The generator also updates two HTML release lists. The generator is unchanged.

- `README.md` (changed)
- `catalogue/editions.json` (changed)
- `catalogue/ownership.json` (changed)
- `catalogue/release-selection.json` (changed)
- `catalogue/releases.json` (changed)
- `index.html` (changed)
- `index.ps.html` (changed)

## At publication

`readback_preview.json` describes local bytes and a local commit. Keep it outside the hub. No public download, GitHub generation or deployment was performed. Use the published tag commit for source verification. A new Git archive can change the ZIP digest. Apply the validator compatibility change separately if the R11 requirement still applies. Reconcile the actual three file hashes and sizes with the release selection and verify the ZIP contents against FILE_LIST.tsv. Record genuine anonymous retrieval and the actual publication data at `evidence/OLP_A699128F_LOCALE_FA_READBACK_20261213.json`. The JSON receipt must specify mode `public`, the release tag, a 40-character `tag_commit`, and all three `files` with their names, URLs, byte sizes, SHA-256, `anonymous` and `matches` booleans set to true. Include `zip_crc_ok` for the source ZIP. Mark public source sync verified only after that check.

Regenerate with `node scripts/generate-catalogue.mjs all`, then run `node scripts/generate-catalogue.mjs all --check`, `node scripts/generate-catalogue.mjs migration --check` and `npm run check` on the publication tree. The latter includes `node scripts/validate-site.mjs` with no preview flag. The GitHub-backed checks and public receipt are pending publication. The workflow uses Node 22, Python 3.12, Poppler and a GitHub token.

CC BY 4.0
