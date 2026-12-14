# Arabic catalogue card

Apply only `HUB.patch` with `git apply` against hub `a5d320026a8513f1a4c62314ad2f07c8ec0f63d8`. It changes only `catalogue/legacy/openlogic-ar.json`. The two Modern Standard Arabic PDF readers, in international and Machrek digits, precede the editable ZIP. The earlier ar-openlogic-epubs-classical-20261201 formats remain together, including all three EPUBs. The release selection names the evidence path that the publisher will populate.

## Local verification

The patch was applied in reverse and then forward. The unmodified `node scripts/validate-site.mjs` passed on the supplied tree, after the card change alone and after the offline projection. See `VALIDATION.json` for all three results, file identities and the projection inputs.

The offline check assembled the shared Arabic legacy source with the hub's registry reader and exercised the generator's release selection and rendering functions against the staged filenames, sizes and digests. It held unrelated releases and textbook sections at the supplied snapshot. This reproduced the seven original files before the change and reproduced the projected files on a second run. A one-byte change in the supplied PDF size was rejected by the generator's selection rule.

## Generated comparisons only

Do not apply or commit the files under `check-only/`. They show the expected generated catalogue, using 2026-12-13 as the local stage date. Real release time, asset metadata and intervening publications may differ. The generator also updates two HTML release lists. The validator and generator have no edits.

- `README.md` (changed)
- `catalogue/editions.json` (changed)
- `catalogue/ownership.json` (changed)
- `catalogue/release-selection.json` (changed)
- `catalogue/releases.json` (changed)
- `index.html` (changed)
- `index.ps.html` (changed)

## Combining the Arabic releases

The current primary selection names Modern Standard Arabic on the main branch. Keep `release_discovery` at `accepted-only`. Each edition has a separate key under `arabic_editions`, mirrored in `release_selection.arabic_editions`. A simulated independent classical slot gave identical full card data when added before and after this Modern Standard update. The check also rejected a missing classical slot.

When Modern Standard Arabic is first, update the classical slot later with its verified tag, release URL, evidence, profiles, credits and downloads. Include the classical profiles in the shared profiles, add the separately labelled download group with `arabic_branch` set to `ar-classical`, and update the related-edition link. Retain both Modern Standard readers, their primary selection and the historical groups.

When classical Arabic is first, retain the primary selection and the first three historical groups. Add the new classical group after those groups, along with its own nonhistorical slot. Before applying the Modern Standard update, regenerate its diff from that current hub with `preview(commit,pdfs,archive,hub=current_hub_path)`. The adapter preserves the independent slot and group. Do not apply the base patch over another branch’s update.

## At publication

`readback_preview.json` describes local bytes and a local commit. Keep it outside the hub. No public download, GitHub generation or deployment was performed. Use the published tag commit for source verification. A new Git archive can change the ZIP digest. Reconcile the actual four file hashes and sizes with the release selection and verify the ZIP contents against FILE_LIST.tsv. Record genuine anonymous retrieval and the actual publication data at `evidence/OLP_A699128F_LOCALE_AR_READBACK_20261213.json`. Mark public source sync verified only after that check.

Regenerate with `node scripts/generate-catalogue.mjs all`, then run `node scripts/generate-catalogue.mjs all --check` and `node scripts/validate-site.mjs` on the publication tree.

CC BY 4.0
