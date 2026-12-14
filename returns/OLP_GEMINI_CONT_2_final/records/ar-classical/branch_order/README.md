# Applying the second Arabic card change

The two baseline patches both start from hub `a5d32002`. They address the same hand-maintained file, `catalogue/legacy/openlogic-ar.json`. Choose the row that matches the actual publication order.

| First publication | First patch from the delivery root | Second publication | Second patch in this directory |
|---|---|---|---|
| Modern Standard Arabic | `releases/ar/hub/HUB.patch` | Classical Arabic | `ar-classical-after-ar.patch` |
| Classical Arabic | `releases/ar-classical/hub/HUB.patch` | Modern Standard Arabic | `ar-after-ar-classical.patch` |

Check the current card with `sha256sum catalogue/legacy/openlogic-ar.json` after the first change. If it matches `after_first_sha256` in APPLY.tsv, use `git apply --check` and then `git apply` with the second patch. Check the result against `final_card_sha256`. The two orders leave the same bytes in the card. Each reverse application was also checked.

If the current card has changed in the meantime, preserve those intervening edits. Follow the corresponding branch merge procedure in `releases/ar-classical/hub/README.md`. Reconcile both file groups with the releases actually published. The local comparison includes the staged file digests. Live release dates, retrieval evidence or hashes of regenerated archives may change.

The validation report in `releases/ar-classical/hub/VALIDATION.json` gives the corresponding JSON hashes under `branch_order`. It also identifies the separate catalogue projection tested for each order. Run the live generator on the current hub and retain both branch records when recording public evidence.

CC BY 4.0
