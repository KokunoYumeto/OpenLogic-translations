# Publishing the Persian reader

The local stage stops before upload. The supplied `package_fa_release.py` pins an earlier base and tag, expects the local commit at publication and rewrites the Persian card and validator from older templates (lines 50–53, 1273–1279 and 1335–1343). Its anonymous download loop skips `SHA256SUMS.txt`, and `readback_doc` omits the public mode (lines 1303–1309 and 956–976). Use the following steps with the staged package.

1. Apply `REPO_DELTA.tsv` to the supplied base at `345caf02a7da` on `KokunoYumeto/OpenLogic-fa-ir` main. Verify the complete committed tree against `FILE_LIST.tsv`. Tag that commit `fa-ir-olp-0722-a699128f-20261213`. Record the actual tag commit independently of the synthetic staging commit.
2. With `RELEASE_NOTES.md`, publish the exact three staged assets `01-open-logic-fa-complete-a699128f.pdf`, `02-open-logic-fa-repository-a699128f.zip` and `SHA256SUMS.txt`. Check each size and SHA-256 against `DRYRUN_SUMMARY.json`. The ZIP comment identifies the staging commit. Recreating the archive may change its digest even for identical contents. Verify its members under `OpenLogic-fa-ir-a699128f/` against the file list.
3. Download all three files anonymously and compare the bytes. Verify the two checksums and the ZIP CRC. At the card’s `evidence/OLP_A699128F_LOCALE_FA_READBACK_20261213.json`, save a fresh receipt with `mode` set to `public`, the exact `tag`, a 40-character lowercase hexadecimal `tag_commit` and three `files`. Record the actual UTC check time in `checked_utc`. Each file needs its `name`, canonical release download `url`, integer `bytes`, lowercase `sha256`, and boolean `anonymous` and `matches` both true. Include boolean `zip_crc_ok` true on the ZIP. Omit preview flags. Keep `readback_preview.json` outside the hub.
4. Apply `hub/HUB.patch` to the legacy card. Confirm public source sync only after verification. Apply `hub/VALIDATOR_COMPATIBILITY.patch` separately if the site still requires active R11 files. Regenerate from live data. The files under `hub/check-only/` are comparisons. Run the commands below with the hub’s CI dependencies. The last command runs `node scripts/validate-site.mjs` without the local preview flag and all three catalogue test suites.

```sh
node scripts/generate-catalogue.mjs all
node scripts/generate-catalogue.mjs all --check
node scripts/generate-catalogue.mjs migration --check
npm run check
```

CC BY 4.0
