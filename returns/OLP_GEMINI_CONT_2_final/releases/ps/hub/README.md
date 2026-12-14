# Pashto catalogue card

Apply only `HUB.patch` with `git apply` against hub `a5d320026a8513f1a4c62314ad2f07c8ec0f63d8`. It changes only `catalogue/legacy/openlogic-ps-arab-pk.json`. The proposed download order is the complete PDF followed by its editable ZIP. The four earlier formats remain together under v1.1.2. The release selection names the evidence path that the publisher will populate.

## Local verification

The patch was applied in reverse and then forward. The unmodified `node scripts/validate-site.mjs` passed on the supplied tree, after the card change alone and after the offline projection. See `VALIDATION.json` for all three results, file identities and the projection inputs.

The offline check assembled the Pashto legacy source with the hub's registry reader and exercised the generator's release selection and rendering functions against the staged filenames, sizes and digests. It held unrelated releases and textbook sections at the supplied snapshot. This reproduced the seven original files before the change and reproduced the projected files on a second run. A one-byte change in the supplied PDF size was rejected by the generator's selection rule.

## Generated comparisons only

Do not apply or commit the files under `check-only/`. They show the expected generated catalogue, using 2026-12-13 as the local stage date. Real release time, asset metadata and intervening publications may differ. The generator also updates two HTML release lists. The validator and generator have no edits.

- `README.md` (changed)
- `catalogue/editions.json` (changed)
- `catalogue/ownership.json` (changed)
- `catalogue/release-selection.json` (changed)
- `catalogue/releases.json` (changed)
- `index.html` (changed)
- `index.ps.html` (changed)

## At publication

`readback_preview.json` describes local bytes and a local commit. Keep it outside the hub. No public download, GitHub generation or deployment was performed. Use the published tag commit for source verification. A new Git archive can change the ZIP digest. Reconcile the actual three file hashes and sizes with the release selection and verify the ZIP contents against FILE_LIST.tsv. Record genuine anonymous retrieval and the actual publication data at `evidence/OLP_A699128F_LOCALE_PS_READBACK_20261213.json`. Mark public source sync verified only after that check.

Regenerate with `node scripts/generate-catalogue.mjs all`, then run `node scripts/generate-catalogue.mjs all --check` and `node scripts/validate-site.mjs` on the publication tree.

CC BY 4.0
