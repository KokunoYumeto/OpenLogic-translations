# SPDX-License-Identifier: MIT
"""Join final Modern Standard Arabic change, attribution and release evidence.

Call claims(add, manual) from checks.py. This module has no file-writing
operations. The CLI exercises the same validations without editing the ledger.
"""
from collections import Counter
from pathlib import Path
import hashlib
import sys

from poststage import AR, A, D, L, RUN, TAG, TARGETS, check, key, manifest, obj, rows, sha, verify

def short(s):
    return hashlib.sha256(s.encode()).hexdigest()[:16]

def attribution(add, manual, files, stats):
    from credits import AI, AR as arabic, PRO_RECORD, PRO, badlines
    base = D / "attribution"
    check(obj(base/"SUMMARY.json") == stats and stats["reader_inputs_edited"] == 0
          and stats["unresolved_credit_settings"] == 0, "Arabic attribution report")
    edits = rows(D/"CREDIT_EDITS.tsv")
    check(len(edits) == stats["current_documents_updated"] == 5, "Credit document coverage")
    edited = {r["path"] for r in edits}
    for r in edits:
        f = r["path"]
        check(sha(Path("trees/ar")/f) == r["sha256_before"] and files[f][1] == r["sha256_after"],
              "Stale credit edit " + f)
        add("credit-doc-"+short(f), "attribution or edition label", f, "pass",
            "records/ar/CREDIT_EDITS.tsv " + r["sha256_after"], r["reason"] + " Arabic document " + f + ".", manual)
    sources = rows(base/"SOURCES.tsv")
    for i,r in enumerate(sources, 1):
        f = r["input_file"]
        p = (Path("trees/ar") if f in edited else AR) / f
        line = int(r["line"])
        text = p.read_text(encoding="utf-8-sig").splitlines()[line-1]
        check(sha(p) == r["sha256"] and hashlib.sha256(text.encode()).hexdigest() == r["line_sha256"],
              "Attribution witness " + f)
        add(f"credit-source-{i}", "Arabic attribution evidence", f, "pass",
            f"records/ar/attribution/SOURCES.tsv line {line} SHA-256 {r['line_sha256']}",
            f"{r['evidence']} Checked {f} at line {line}.", manual)
    previous = rows(base/"PRESERVED.tsv")
    check(len(previous) == stats["earlier_READMEs_identical"] == 3, "Saved Arabic README snapshots")
    for r in previous:
        f = r["file"]
        check(files[f] == key({"bytes":r["bytes"], "sha256":r["final_sha256"]})
              and r["prepared_sha256"] == r["final_sha256"]
              and r["migration_sha256"] == r["reconstructed_sha256"], "Saved Arabic guide " + f)
        add("credit-prior-"+short(f), "earlier README identity", f, "pass",
            f"records/ar/attribution/PRESERVED.tsv {r['migration_sha256']}",
            f"The {r['bytes']} bytes in {f} match the prepared snapshot. " + r["check"])
    settings = rows(base/"SETTINGS.tsv")
    check(len(settings) == stats["checked_current_document_occurrences"]
          and len({r["file"] for r in settings}) == stats["current_credit_documents_reconciled"] == 3,
          "Credit setting counts")
    occurrences = Counter((r["file"],int(r["line"]),r["normalized_setting"]) for r in settings)
    for (name,i,model), count in occurrences.items():
        phrase = PRO if model == PRO_RECORD else model
        check((AR/name).read_text(encoding="utf-8-sig").splitlines()[i-1].count(phrase) == count,
              "Setting on line " + str(i) + " of " + name)
    roles = rows(base/"ROLES.tsv")
    check(len(roles) == 7 and {r["setting"] for r in roles} == {r["normalized_setting"] for r in settings}
          and all(r["work"] and r["evidence"] for r in roles), "Model and role mapping")
    runtime = rows(base/"RUNTIME_RECORDS.tsv")
    check(len({r["file"] for r in runtime}) == stats["provenance_records_checked"]
          and all(files[r["file"]][1] == r["sha256"] for r in runtime), "Dated Arabic runtime manifests")
    add("credits", "translator and revision history", "Modern Standard Arabic", "pass",
        "records/ar/attribution/SOURCES.tsv, ROLES.tsv, RUNTIME_RECORDS.tsv and SETTINGS.tsv",
        f"The Arabic release records separate the original translation from indexing, EPUB preparation and later corrections. "
        f"The {len(sources)} source passages and {len(runtime)} manifest entries support seven role assignments. "
        f"Checked all {len(settings)} model and setting occurrences in the current guides.", manual)
    current = rows(base/"CURRENT_SWEEP.tsv")
    archived = rows(base/"ARCHIVAL_SWEEP.tsv")
    check(len(current) == stats["current_text_files"] and stats["residual_hits"] == 0
          and all(files[r["file"]][1] == r["scanned_sha256"] and int(r["final_in041_hits"]) == 0 for r in current),
          "Current wording sweep")
    check(sum(int(r["historical_lines"]) for r in archived) == stats["archival_lines_in_separate_records"]
          == len(rows(base/"EARLIER_HITS.tsv")) and all(files[r["archival_record"]][1] == r["scanned_sha256"]
          for r in archived), "Historical wording records")
    add("in041", "in_041 section 2", "current Arabic text and tools", "pass",
        "records/ar/attribution/CURRENT_SWEEP.tsv and ARCHIVAL_SWEEP.tsv",
        f"All {len(current)} current files match the scanned hashes and have zero residual hits. "
        f"The earlier records list {stats['archival_lines_in_separate_records']} historical lines separately across "
        f"{stats['archival_files_with_hits']} archived files.")
    patch = (L/"hub/HUB.patch").read_text(encoding="utf-8")
    release = (L/"RELEASE_NOTES.md").read_text(encoding="utf-8")
    check(AI in patch and arabic in patch and AI in release and arabic in release
          and not badlines(release) and "ar-classical" in patch and "ar-classical" in release, "Public credit phrases")
    add("credit-release", "release attribution", "release notes and joint Arabic card", "pass",
        "releases/ar/RELEASE_NOTES.md and hub/HUB.patch",
        "Both the Arabic and English accounts of the translation and subsequent work appear in the notes and card. "
        "The separately named heritage branch keeps its own release record.", manual)

def changes(add, files, stats):
    delta = rows(L/"REPO_DELTA.tsv")
    for i,r in enumerate(delta,1):
        name = r["path"]
        action = r["change"]
        proof = {"added":"new " + r["sha256_after"], "deleted":"prior " + r["sha256_before"],
                 "modified":r["sha256_before"] + " to " + r["sha256_after"]}[action]
        add("delta-"+short(name), "repository " + action + " path", name, "pass",
            f"releases/ar/REPO_DELTA.tsv entry {i}, {proof}", r["reason"] + f" Verified the {action} path {name} in the Arabic delta.")
    check(stats == obj(D/"layout_ar/SUMMARY.json") and stats["result"] == "pass"
          and stats["inputs"][str(L/"FILE_LIST.tsv")] == sha(L/"FILE_LIST.tsv")
          and stats["inputs"][str(L/"REPO_DELTA.tsv")] == sha(L/"REPO_DELTA.tsv"), "Arabic layout receipt")
    root = stats["updated_layout_result"]
    h = hashlib.sha256()
    for name, (length, digest) in sorted(files.items()):
        h.update(f"{name}\t{length}\t{digest}\n".encode())
    check(root == stats["post_layout_result"] and not root["mismatches"]
          and root["files"] == len(files) and root["tree_sha256"] == h.hexdigest(), "Layout replay tree")
    check(stats["historical_result"] == stats["base"] and not stats["base"]["mismatches"]
          and stats["unmodified_historical_apply"]["postflight"] == "pass", "Original layout control")
    add("layout-historical", "unmodified layout control", "Modern Standard Arabic starting snapshot", "pass",
        "records/ar/layout_ar/SUMMARY.json and RECOVERED_SUPPORT.tsv",
        f"The original layout reproduced {stats['base']['files']} prepared paths from "
        f"{stats['exact_content_preimages']} exact content inputs and {stats['exact_support_preimages']} exact support inputs. "
        f"All {stats['matched_layout_destinations']} original destinations were matched.")
    add("layout-release", "independent layout replays", "Arabic release tree", "pass",
        "records/ar/layout_ar/SUMMARY.json " + h.hexdigest(),
        f"The updated migration applies {stats['updated_layout']['apply']['moves']} moves and "
        f"{stats['updated_layout']['apply']['changed']} changed paths. The separate overlay starting after migration "
        f"produces exactly the same {root['files']} files totaling {root['bytes']} bytes.")
    if (D/"RESTORE_TEST.tsv").is_file():
        r, = rows(D/"RESTORE_TEST.tsv")
        check(r["verdict"] == "pass" and sha(Path("cp")/r["script"]) == r["script_sha256"]
              and sha(L/"REPO_DELTA.tsv") == r["delta_sha256"] and sha(L/"FILE_LIST.tsv") == r["inventory_sha256"]
              and int(r["files"]) == len(files), "Distribution restore receipt")
        add("clean-restore", "independent delta restoration", TAG, "pass",
            "records/ar/RESTORE_TEST.tsv " + r["inventory_sha256"],
            f"The distribution recovery script reproduced all {len(files)} Arabic files from the submitted tree and "
            f"the {len(delta)} release changes.", "independent re-proof")

def privacy(add, files):
    failed = {r["member"]:r for r in rows(D/"asset_preflight/ASSETS.tsv") if r["result"] == "fail"}
    locations = Counter(r["path"] for r in rows(D/"ASSET_LOCATIONS.tsv"))
    actions = rows(D/"ASSET_REMEDIATION.tsv")
    binary = rows(D/"BINARY_REGIONS.tsv")
    check(len(failed) == len(actions) + len(binary) == 141
          and set(failed) == {r["path"] for r in actions} | {r["file"] for r in binary}, "Preflight dispositions")
    for r in binary:
        name = r["file"]
        start, pos, length, end = map(int, (r["start"], r["offset"], r["length"], r["exclusive_end"]))
        check(files[name][1] == failed[name]["sha256"] == r["sha256"] and start <= pos < pos + length <= end,
              "Classified binary region " + name)
        with (AR/name).open("rb") as stream:
            stream.seek(pos)
            check(hashlib.sha256(stream.read(length)).hexdigest() == r["sequence_sha256"], "Binary region bytes")
        add("binary-"+short(name), "binary scan classification", name, "pass",
            "records/ar/BINARY_REGIONS.tsv " + r["sequence_sha256"],
            f"The {length} bytes beginning at offset {pos} lie within {r['table']} data for {r['payload']} "
            f"between offsets {start} and {end} in {name}. The scanner checks this exact sequence and file digest.")
    for n,r in enumerate(actions,1):
        name = r["path"]
        check(failed[name]["sha256"] == r["sha256_before"] and files.get(name,(0,""))[1] == r["sha256_after"],
              "Unconfirmed remediation " + name)
        if r["sha256_after"]:
            check(locations[name] > 0, "No line-level evidence for " + name)
            note = f"Verified {locations[name]} affected positions in {name} and the replacement digest."
        else:
            check(not locations[name] and name not in files, "Prior binary still present")
            note = f"The release tree excludes the earlier {failed[name]['bytes']}-byte file."
        add("scrub-"+short(name), "preflight remediation", name, "pass",
            f"records/ar/ASSET_REMEDIATION.tsv entry {n}, original {r['sha256_before']}", r["reason"] + " " + note)
    add("preflight-closure", "historical asset dispositions", "Modern Standard Arabic working tree", "pass",
        "records/ar/ASSET_LOCATIONS.tsv, ASSET_REMEDIATION.tsv and BINARY_REGIONS.tsv",
        f"All {len(failed)} flagged input paths have dispositions. The ledger records {sum(locations.values())} changes "
        f"across {len(locations)} files, {sum(not r['sha256_after'] for r in actions)} retired files and "
        f"{len(binary)} parsed binary regions retained byte for byte.")

def package(add, s, result):
    for target in TARGETS:
        n = result["pages"][target]
        changed = result["new_view_required"][target]
        add("delivery-views-"+target, "page identity at packaging", target, "pass",
            f"releases/ar/PAGE_RECORDS_{target}.tsv and records/ar/comparison/{target}.tsv",
            f"In {target}, {n-changed} earlier observations bind to identical images at both resolutions. "
            f"The {changed} pages requiring a new observation and the other pages all have passing records "
            f"bound to the staged {n}-page PDF.")
    add("bilingual-copy", "independent verification of released passages", "Arabic source evidence", "pass",
        "releases/ar/PASSAGES.tsv, OPEN_PR_PASSAGES_ar.tsv, ENGLISH_ERRATA.tsv and CARRIED_NON_PR.tsv",
        f"The {result['passage_pairs']} English and Arabic passage pairs match their exact line ranges. "
        "The two empty comparisons concern the absent proposal file and the documentation pointer.")
    gate = s["asset_gate"]
    details = [
        "The international reader matches the linked complete build, with " + str(result["pages"]["complete"]) + " pages.",
        "The second reader matches the Machrek build and its verified Arabic-Indic mathematical digit profile.",
        f"Reading every entry reproduced the SHA-256 values and Git blob identities of all {result['zip_files']} files.",
        "The checksum file gives two PDF digests and the Git archive digest, in download order with the expected line endings.",
        "The bilingual notes distinguish both current readers, the separate branch and the original translation credit."
    ]
    for i,(asset,reason) in enumerate(zip(result["assets"]+[result["release_notes"]],details,strict=True),1):
        name = asset["name"]
        add("asset-"+str(i), "staged file scan", name, "pass",
            f"releases/ar/asset_gate/ASSETS.tsv {asset['sha256']}",
            f"Checked {name} at {asset['bytes']} bytes. " + reason)
    add("assets", "recursive release scan", "four downloads and release notes", "pass",
        "releases/ar/asset_gate/SUMMARY.json and MEMBERS.tsv",
        f"All {gate['assets']} top-level files and {gate['members']} descendants passed. "
        f"The scan examined {gate['pdf_pages']} PDF pages and {gate['pdf_links']} links. "
        f"The separate historical identifier count is {gate['record_doi']}.")
    add("scan-replay", "recursive member identities", "source tree and archive", "pass",
        "records/ar/precommit/MEMBERS.tsv and releases/ar/asset_gate/MEMBERS.tsv",
        f"Every source file and {result['nested_members']} deeper members agree in size and digest between "
        f"the independent scans. The packaged ZIP accounts for {result['zip_entries']} direct entries including directories.")
    hub = s["hub"]
    add("hub", "joint Arabic hub preview", "Modern Standard Arabic and the separate heritage branch", "pass",
        "releases/ar/hub/HUB.patch and VALIDATION.json " + hub["patch_sha256"],
        f"The {hub['patch_bytes']}-byte patch reversed to the supplied hub and reapplied. "
        "The local validator accepted the two notation profiles and independent branch records. "
        "It separately rejected a one-byte size error and a missing heritage branch.")
    add("publication", "public release status", TAG, "finding",
        "releases/ar/DRYRUN_SUMMARY.json and hub/VALIDATION.json",
        "Public publication was not run. The preview carries local file hashes and a synthetic commit. "
        "The validator passed on the supplied snapshot, the card alone and its offline projection. No upload or anonymous retrieval took place.")
    add("package", "offline release package", TAG, "pass",
        "releases/ar/DRYRUN_SUMMARY.json " + result["summary_sha256"] + " and RELEASE_DOSSIER.md " + result["dossier_sha256"],
        f"Local commit {result['commit_sha']} contains all {result['tracked_files']} Modern Standard Arabic source paths. "
        f"The delivery includes two complete readers and the separate diagnostic evidence. "
        f"All {result['total_pages']} long-reader pages and seven standalone pages have passing observations. The dossier lists the staged digests.")

def claims(add, manual):
    if not (L/"RELEASE_DOSSIER.md").is_file() or not (L/"DRYRUN_SUMMARY.json").is_file():
        return
    result = verify()
    s = obj(L/"DRYRUN_SUMMARY.json")
    files = manifest(L/"FILE_LIST.tsv")
    attribution(add, manual, files, s["in041"])
    changes(add, files, s["layout_ar"])
    privacy(add, files)
    package(add, s, result)

if __name__ == "__main__":
    ids, reasons = set(), set()
    def show(k, kind, target, result, evidence, reason, *_):
        check(k not in ids and reason not in reasons and reason.strip() and evidence.strip(), "Duplicate claim " + k)
        ids.add(k)
        reasons.add(reason)
    claims(show, "targeted proof check")
    print(len(ids), "Arabic release claims validated without changing the ledger")
