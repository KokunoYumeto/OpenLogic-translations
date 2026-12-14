# Classical Arabic on the shared Arabic card

The patch targets hub `a5d320026a8513f1a4c62314ad2f07c8ec0f63d8`. Use `git apply HUB.patch` in a checkout with the original `catalogue/legacy/openlogic-ar.json`. This is the only file in the patch. The Classical Arabic branch `ar-classical` offers the full PDF followed by its source ZIP. Modern Standard Arabic on `main` retains the primary catalogue selection.

## Using either release order

On this baseline the selected primary tag remains `ar-openlogic-epubs-classical-20261201`. The first three supplementary groups preserve the December EPUBs, Machrek files and earlier Classical material. A new fourth group identifies the Classical release `ar-classical-olp-0722-a699128f-20261213`. This arrangement keeps the previous files verifiable and the new Classical files separately accessible. The generated release index follows the primary selection.

If Classical Arabic goes first, use this patch on the original card. When the Modern Standard edition is published, its adapter reads the new Classical slot and preserves its own group. The new Classical group moves to the front, ahead of the older files.

If Modern Standard Arabic goes first, merge the branch information into the updated card. Keep its primary tag, release, main-branch attribution, primary reader files, promotions, historical groups and other metadata. Take the `ar-classical` object and the one supplementary group marked `arabic_branch` from the card produced by applying this patch on a separate clean baseline. The function `rebase_card(current, staged_slot, staged_group)` in `hub_ac.py` returns this merged legacy record without writing to the hub. It places the new group first and mirrors the slot and profiles in the selector. Review the resulting legacy diff against the current checkout.

The two staged adapters were exercised with the actual Modern Standard stage and these Classical files in both orders. Each run produced equivalent JSON objects for the full card and generated Arabic entry. The comparison hashes sort object keys and preserve array order. The unmodified site validator passed in both orders.

## Local checks

The original card was recovered byte for byte by reversing the patch. Forward application reproduced the new card. The supplied `node scripts/validate-site.mjs` passed on the original hub, with the legacy change alone and on the projected catalogue. The unchanged generator routines used the saved release facts plus the staged Classical file information in an isolated exercise. They first reproduced the snapshot and subsequently reproduced the projection. The node test suites passed. Details and hashes are in `VALIDATION.json`.

GitHub release selection verifies the primary release. For the separate Classical group, the adapter compared filenames, sizes, digests, pages, target URLs, edition credits and source identity to the staged files. A one-byte mismatch in the Classical PDF size was rejected. Historical identities come from the earlier receipts.

## Generated files for comparison

Keep these files under `check-only/` out of the patch. They show the projected result from the supplied snapshot. Intervening catalogue changes and actual publication data can change the generated files.

- `README.md` (changed)
- `catalogue/editions.json` (changed)
- `catalogue/ownership.json` (changed)
- `catalogue/release-selection.json` (changed)
- `catalogue/releases.json` (changed)
- `index.html` (changed)
- `index.ps.html` (changed)

## Publisher checks

`readback_preview.json` describes the local staging commit and file metadata. Keep it outside the hub. No public release, anonymous retrieval, remote generation or deployment was run.

Verify that the public tag resolves to the intended Classical branch commit and compare the source archive contents with `FILE_LIST.tsv`. Recreating a Git archive under a different commit may change the ZIP digest. Match the PDF, ZIP and checksum file to the exact bytes offered, download all three anonymously and check the ZIP CRC. Record the public result at `evidence/OLP_A699128F_LOCALE_AR_CLASSICAL_READBACK_20261213.json`, or change both branch evidence pointers to the dated publication receipt.

Use the schema `openlogic.locale-release-readback.v1` with checked UTC time, edition `openlogic-ar`, sub-edition and branch `ar-classical`, repository, language tag, full public tag commit, tag, English revision, layout, units, PDF pages, LuaLaTeX engine and the three file records. Include names, URLs, byte sizes, SHA-256 hashes, actual anonymous and match results, and the ZIP CRC result. The original release driver can construct a receipt with these fields. Its old card and validator rewrites predate the independent branch updates. Use the shared legacy card procedure above.

After publication, regenerate from the actual hub using `node scripts/generate-catalogue.mjs all`. Run `node scripts/generate-catalogue.mjs all --check`, `node scripts/generate-catalogue.mjs migration --check` and `npm run check`. Reconcile the Classical group itself with the three verified assets, since the main release remains the generator's promotion.

CC BY 4.0
