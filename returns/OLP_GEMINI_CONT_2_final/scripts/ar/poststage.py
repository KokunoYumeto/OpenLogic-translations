# SPDX-License-Identifier: MIT
"""Read-only audit of the staged Arabic package. Run from the workspace root.

This verifier never invokes the staging adapter. It derives the file identities
from the supplied inventory, changed payloads, archive streams and Git objects.
"""
from collections import Counter
from pathlib import Path, PurePosixPath
import csv
import hashlib
import json
import re
import stat
import subprocess
import zipfile

RUN = Path("run")
L, D = RUN / "releases/ar", RUN / "records/ar"
A = L / "assets"
AR, EN = Path("work/locale/ar"), Path("trees/en")
TAG = (L/"RELEASE_TAG.txt").read_text().strip() if (L/"RELEASE_TAG.txt").exists() else ""
BASE = "3fb1de48cf722c742becf25e0cabfeaaa9b4644c"
ENGLISH = "a699128f273f258ed289b7219c29db3a037c4877"
NAMES = ("01-open-logic-ar-international-a699128f.pdf",
         "02-open-logic-ar-machrek-a699128f.pdf",
         "03-open-logic-ar-repository-a699128f.zip", "SHA256SUMS.txt")
PREFIX = "OpenLogic-ar-a699128f/"
TARGETS = ("complete", "complete_machrek", "debug")
FIELDS = ("url", "reader_doi", "emitter", "local_path", "email", "unreadable")
csv.field_size_limit(16 * 1024 ** 2)

def check(ok, why):
    if not ok:
        raise ValueError(why)

def obj(path):
    return json.loads(path.read_text(encoding="utf8"))

def rows(path):
    with path.open(newline="", encoding="utf-8-sig") as stream:
        return list(csv.DictReader(stream, delimiter="\t"))

def sha(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()

def identity(path):
    check(path.is_file() and not path.is_symlink(), "Expected a regular file for " + path.name)
    return path.stat().st_size, sha(path)

def key(r):
    return int(r["bytes"]), r["sha256"]

def safe(name):
    p = PurePosixPath(name)
    check(p.parts and not p.is_absolute() and p.as_posix() == name and ".." not in p.parts
          and "\\" not in name and not re.match("^[A-Za-z]:", name), "Non-canonical file name")
    return name

def git(*args):
    return subprocess.check_output(["git", "--no-optional-locks", "-C", str(AR), *args])

def manifest(path, prefix=""):
    items = [r for r in rows(path) if not (prefix and r["path"] == "REPO.json")]
    files = {safe(r["path"].removeprefix(prefix)): key(r) for r in items}
    check(len(files) == len(items) > 0 and all(r["path"].startswith(prefix) for r in items),
          "Duplicate or misplaced entry in " + path.name)
    return files

def reconstruct():
    files = manifest(L / "FILE_LIST.tsv")
    old = manifest(Path("depot/ar/FILE_LIST.tsv"), "repo/")
    delta = rows(L / "REPO_DELTA.tsv")
    changed = {n for n in (files.keys() | old.keys()) if old.get(n) != files.get(n)}
    check(len(delta) == len(changed) == len(set(r["reason"] for r in delta))
          and {r["path"] for r in delta} == changed, "Delta coverage or reasons")
    payload = L / "repo"
    check({p.relative_to(payload).as_posix() for p in payload.rglob("*") if p.is_file() or p.is_symlink()}
          == changed & files.keys(), "Changed payload inventory")
    for r in delta:
        n = r["path"]
        mode = "deleted" if n not in files else "added" if n not in old else "modified"
        check(r["change"] == mode and r["reason"].strip()
              and r["sha256_before"] == old.get(n, (0, ""))[1]
              and r["sha256_after"] == files.get(n, (0, ""))[1], "Delta metadata for " + n)
        if mode == "deleted":
            del old[n]
        else:
            old[n] = identity(payload / n)
    check(old == files, "The submitted inventory and delta do not reproduce the release")
    return files, delta

def compare_passage(row):
    for lang, tree in (("english", EN), ("arabic", AR)):
        span = row[lang + "_lines"]
        path = tree / safe(row["file"])
        if span:
            lo, hi = map(int, span.split("-"))
            lines = path.read_text(encoding="utf-8-sig").splitlines()
            check(1 <= lo <= hi <= len(lines), "Line range in " + row["file"])
            passage = "\n".join(lines[lo - 1:hi])
        else:
            check(row.get("hunk") in {"391-02", "392-01"} and not path.is_file(), "Unexpected missing passage")
            passage = ""
        check(passage == json.loads(row[lang]), f"{lang} reading in {row['file']} at {span}")
        if lang + "_sha256" in row:
            check(hashlib.sha256(passage.encode()).hexdigest() == row[lang + "_sha256"], "Passage hash " + row["hunk"])

def passages():
    sizes = {"ENGLISH_HUNKS_ar":551, "OPEN_PR_HUNKS_ar":921, "PROPAGATION":1565,
             "UNCLEAR":79, "RESIDUAL_TEXT":92, "CARRIED_NON_PR":21, "ENGLISH_ERRATA":6}
    items = {}
    for name, count in sizes.items():
        data = rows(L / (name + ".tsv"))
        check(len(data) == len({r["reason"].strip() for r in data}) == count
              and all(r["reason"].strip() for r in data), "Missing or duplicate reasons in " + name)
        items[name] = data
    sync = items["PROPAGATION"]
    check(items["UNCLEAR"] == [r for r in sync if r["triage"] == "UNCLEAR"]
          and all(r == sync[int(r["row"]) - 1] for r in items["RESIDUAL_TEXT"]), "Stale synchronization subset")
    pairs = 0
    for i, (decision, text) in enumerate(zip(sync, rows(L / "PASSAGES.tsv"), strict=True), 1):
        check(int(decision["row"]) == i and all(text[k] == decision[k] for k in
              ("file", "row", "english_lines", "arabic_lines")), f"Synchronization coordinates {i}")
        compare_passage(text)
        pairs += 1
    for h, text in zip(items["OPEN_PR_HUNKS_ar"], rows(L / "OPEN_PR_PASSAGES_ar.tsv"), strict=True):
        check(h["hunk"] == text["hunk"], "Proposal order")
        compare_passage(h | text)
        pairs += bool(h["english_lines"])
    for entry in items["CARRIED_NON_PR"] + items["ENGLISH_ERRATA"]:
        compare_passage(entry)
        pairs += 1
    check(pairs == 2511, "Bilingual text pair count")
    return pairs

def commit_blobs(summary):
    commit = summary["commit_sha"]
    check(not git("remote") and re.fullmatch("[0-9a-f]{40}", commit)
          and git("rev-list", "HEAD").decode().splitlines() == [commit, summary["synthetic_base_commit"]],
          "Local commit ancestry")
    check(git("show", "-s", "--format=%B", commit).strip() == (L / "COMMIT_MESSAGE.txt").read_bytes().strip(),
          "Local commit message")
    result = {}
    for raw in git("ls-tree", "-rz", commit).split(b"\0"):
        if raw:
            head, path = raw.split(b"\t", 1)
            mode, kind, oid = head.split()
            check(kind == b"blob" and mode in {b"100644", b"100755"}, "Unexpected Git object")
            result[safe(path.decode())] = oid.decode()
    return result

def archive(path, commit, files, blobs):
    check(files.keys() == blobs.keys(), "Git and FILE_LIST paths differ")
    members = {}
    seen = set()
    with zipfile.ZipFile(path) as z:
        check(z.comment == commit.encode(), "Git archive comment")
        for entry in z.infolist():
            full = entry.filename
            safe(full.removesuffix("/"))
            check(full.startswith(PREFIX) and full not in members and entry.orig_filename == full
                  and not (entry.flag_bits & 1) and stat.S_IFMT(entry.external_attr >> 16)
                  in (0, stat.S_IFREG, stat.S_IFDIR), "Unexpected ZIP entry")
            name = full.removeprefix(PREFIX)
            h = hashlib.sha256()
            g = hashlib.sha1(f"blob {entry.file_size}\0".encode())
            total = 0
            with z.open(entry) as stream:
                for chunk in iter(lambda: stream.read(1 << 20), b""):
                    h.update(chunk)
                    g.update(chunk)
                    total += len(chunk)
            members[full] = (total, h.hexdigest())
            check(total == entry.file_size, "ZIP member size")
            if entry.is_dir():
                check(not total, "Directory contains data")
                continue
            check(files.get(name) == members[full] and blobs[name] == g.hexdigest(), "Source ZIP mismatch for " + name)
            seen.add(name)
    check(seen == files.keys(), "Source archive coverage")
    return members

def scanned(directory, meta, expected):
    check(obj(directory / "SUMMARY.json") == meta and meta["result"] == "pass"
          and not meta["failed_assets"] and not any(meta[k] for k in FIELDS), "Asset gate summary")
    top = rows(directory / "ASSETS.tsv")
    allrows = rows(directory / "MEMBERS.tsv")
    check(len(top) == len(expected) == meta["assets"] and {r["member"]:key(r) for r in top} == expected
          and len(allrows) == len(top) + meta["members"]
          and sum(int(r["descendants"]) for r in top) == meta["members"], "Asset and member coverage")
    check(all(r["result"] == "pass" and not any(int(r[k]) for k in FIELDS) for r in top + allrows),
          "Blocked or unscanned item")
    for k in ("pdf_pages", "pdf_links", "record_doi", "noreply_commit"):
        check(sum(int(r[k]) for r in allrows) == meta[k], "Gate count for " + k)
    check(all(r["category"] in ("record_doi", "noreply_commit") for r in rows(directory / "HITS.tsv")),
          "Unexpected asset hit")
    roots = [r for r in allrows if r["depth"] == "0"]
    check([r["member"] for r in roots] == [r["member"] for r in top] and
          {r["member"]:key(r) for r in roots} == expected, "Top-level gate records")
    return allrows

def check_scans(s, files, staged, members):
    extras = [L / "COMMIT_MESSAGE.txt", L / "RELEASE_TAG.txt"]
    extras.extend(L / "builds" / t / r["pdf"] for t,r in s["readers"].items())
    extras.extend(L / "builds" / t / r["pdf"] for t,r in s["standalone"].items())
    pre = scanned(D / "precommit", s["precommit_scan"], files | {p.name:identity(p) for p in extras})
    final = scanned(L / "asset_gate", s["asset_gate"], staged)
    prefix = NAMES[2] + "!"
    direct = [r for r in final if r["depth"] == "1" and r["member"].startswith(prefix)]
    check(len(direct) == len(members) and {r["member"][len(prefix):]:key(r) for r in direct} == members,
          "Not all source archive entries have a matching scan")
    root = prefix + PREFIX
    # Pair the recursive scan performed inside the release ZIP with the
    # independent precommit scan, including all nested compressed streams.
    inside = Counter((r["member"][len(root):], int(r["depth"])-1, *key(r)) for r in final
                     if r["member"].startswith(root) and not (r["kind"]=="directory" and r["depth"]=="1"))
    before = Counter((r["member"], int(r["depth"]), *key(r)) for r in pre
                     if r["member"].split("!",1)[0] in files)
    check(inside == before, "Recursive source and packaged scans differ")
    return len(inside) - len(files)

def readers(s):
    check(set(s["readers"]) == set(TARGETS) and set(s["pdfs"]) == {"international","machrek"}, "Reader targets")
    counts, fresh = {}, {}
    for target in TARGETS:
        r = s["readers"][target]
        d = L / "builds" / target
        pdf = d / safe(r["pdf"])
        rec = L / f"PAGE_RECORDS_{target}.tsv"
        gate = obj(d / "GATES.json")
        check(all(r[k] == v for k,v in gate.items()) and r["target"] == target and r["automatic_gate"]
              and r["olp_links"] and r["proof_endings"]["pass"] and r["design"]["pass"], target + " gates")
        for path,field in ((pdf,"pdf"),(pdf.with_suffix(".log"),"saved_log"),
                           (pdf.with_suffix(".olp-links.json.gz"),"audit"),(rec,"review"),
                           (d/"PAGE_HEALTH.tsv","health"),(d/"GATES.json","gate")):
            check(sha(path) == r[field + "_sha256"], target + " " + field + " hash")
        n = r["pages"]
        counts[target] = n
        views = rows(rec)
        changed = rows(D / "comparison" / (target + ".tsv"))
        check(n == r["pages_reviewed"] == r["log_pages"] == len(views) == len(changed)
              == len({v["observations"] for v in views}), target + " page records")
        fresh[target] = 0
        for i, (v, a, c) in enumerate(zip(views, rows(d/"PAGE_HEALTH.tsv"), changed, strict=True), 1):
            check(v["edition"] == "ar" and v["pdf"] == pdf.name and v["verdict"] == "pass"
                  and v["page"] == a["page"] == c["page"] == str(i) and v["observations"].strip()
                  and v["pdf_sha256"] == r["pdf_sha256"] == c["new_pdf_sha256"]
                  and v["image_sha256"] == a["image_sha256"] == c["image_sha256"] == sha(d/f"view/{i:04d}.png")
                  and a["plain_rgb108_sha256"] == c["rgb108_sha256"], f"{target} page {i}")
            if c["comparison"] == "identical at both sizes":
                check(c["prior_image_sha256"] == v["image_sha256"] and c["prior_rgb108_sha256"] == c["rgb108_sha256"],
                      f"{target} image binding {i}")
            else:
                fresh[target] += 1
        if target != "debug":
            x = s["pdfs"][r["profile"]]
            check(x["asset"] == NAMES[TARGETS.index(target)] and x["pages"] == n and x["staged"]
                  and x["final"] and not x["placeholder"] and x["sha256"] == r["pdf_sha256"]
                  and key(x) == key(s["assets"][TARGETS.index(target)]), target + " download")
    return counts, fresh

def hub(s, counts):
    # Use the supplied tree and the recorded outputs only. The stage adapter is not imported.
    import shutil, tempfile
    base = L / "hub"
    src = Path("trees/hub2")
    edition = "openlogic-ar"
    legacy = "catalogue/legacy/openlogic-ar.json"
    repo = "https://github.com/KokunoYumeto/OpenLogic-ar"
    valid = "scripts/validate-site.mjs"
    doc = obj(base / "readback_preview.json")
    validation = obj(base / "VALIDATION.json")
    projection = validation["offline_projection"]
    patch = base / "HUB.patch"
    check(validation == s["hub"] and validation["pass"] and validation["local_only"]
          and validation["final_inputs"] and not validation["skipped"]
          and validation["base_commit"] == obj(Path("depot/hub2/REPO.json"))["commit"] == "a5d320026a8513f1a4c62314ad2f07c8ec0f63d8"
          and all(validation[k]["status"] == "NOT RUN" and validation[k]["reason"].strip()
                  for k in ("anonymous_public_readback","live_generation"))
          and validation["negative_control"] == "One-byte PDF size discrepancy rejected during release selection"
          and "missing ar-classical slot was rejected" in validation["branch_order"]
          and validation["patch"] == patch.name and validation["changed_paths"] == [legacy]
          and identity(patch) == (validation["patch_bytes"],validation["patch_sha256"])
          and sha(src / legacy) == validation["card_before_sha256"]
          and sha(RUN/"scripts/ar/hub_ar.py") == validation["staging_adapter_sha256"]
          and sha(Path("inputs/ar/package_ar_release.py")) == validation["original_packager_sha256"]
          and sha(src / valid) == projection["validator_sha256"]
          and sha(src / "scripts/generate-catalogue.mjs") == projection["generator_sha256"],
          "Hub inputs, receipts or patch changed")
    check(doc["mode"] == "local-stage" and doc["preview_not_a_readback"] and not doc.get("fixture")
          and doc["branch"] == "main" and doc["repository"] == repo and doc["edition"] == edition
          and doc["language_tag"] == "ar" and doc["tag"] == TAG and doc["tag_commit"] == s["commit_sha"]
          and doc["upstream_english_commit"] == ENGLISH[:8] and doc["files"][2]["zip_crc_ok"]
          and doc["book"] == dict(units_included=722,engine="LuaLaTeX",international_pages=counts["complete"],
                                  machrek_pages=counts["complete_machrek"]), "Local hub receipt")
    for x,y in zip(doc["files"], s["assets"], strict=True):
        check((x["name"],key(x)) == (y["name"],key(y)) and x["url"] == repo+"/releases/download/"+TAG+"/"+y["name"],
              "Hub download " + y["name"])
    check([x["name"] for x in doc["files"]] == list(NAMES), "Hub asset order")
    expected={"README.md","catalogue/editions.json","catalogue/ownership.json","catalogue/releases.json",
              "catalogue/release-selection.json","index.html","index.ps.html"}
    projected=base / "check-only"
    snapshots=projection["generated_check_only"]
    check({p.relative_to(projected).as_posix() for p in projected.rglob("*") if p.is_file()} == expected
          and len(snapshots) == len(expected) and {r["path"] for r in snapshots} == expected
          and all(set(projection[k]["generated"]) == expected for k in ("original_reproduced","projection","repeat"))
          and not projection["original_reproduced"]["changed"] and not projection["repeat"]["changed"]
          and set(projection["projection"]["changed"]) == {r["path"] for r in snapshots if r["changed"]},
          "Unexpected generated comparisons")
    for r in snapshots:
        path=r["path"]
        check(identity(projected/path) == key(r) and sha(src/path) == r["base_sha256"]
              and r["changed"] == (r["base_sha256"] != r["sha256"]), "Stale hub projection "+path)
    diff=patch.read_bytes()
    check([line for line in diff.splitlines() if line.startswith(b"diff --git ")] ==
          [("diff --git a/"+legacy+" b/"+legacy).encode()], "Hub patch must target one legacy card")
    with tempfile.TemporaryDirectory(dir="runtime",prefix="ar-check-") as tmp:
        root=Path(tmp)/"hub"
        shutil.copytree(src,root,ignore=shutil.ignore_patterns(".git"))
        def verify_site(state):
            r=validation[state]
            checked=subprocess.run(["node",valid],cwd=root,stdout=subprocess.PIPE,stderr=subprocess.PIPE,check=True)
            result=json.loads(checked.stdout)
            check(r["rc"] == 0 and r["pass"] and r["command"] == "node "+valid
                  and r["result"] == result and result["status"] == "PASS" and result["failures"] == [],
                  "Independent validator on "+state)
        def apply(*opts):
            subprocess.run(["git","apply","--no-index",*opts,"-"],cwd=root,input=diff,check=True)
        verify_site("baseline")
        apply()
        check(sha(root/legacy) == validation["card_after_sha256"], "Proposed card identity")
        card=obj(root/legacy)
        verify_site("card_only")
        apply("--reverse")
        check((src/legacy).read_bytes() == (root/legacy).read_bytes(), "Inverse hub patch mismatch")
        apply()
        for path in expected:
            shutil.copyfile(projected/path,root/path)
        check(not (root/validation["readback_rel"]).exists(), "Preview receipt installed in hub")
        verify_site("simulated")
    e, = [v for v in obj(projected/"catalogue/editions.json")["editions"] if v["id"]==edition]
    release, = [v for v in obj(projected/"catalogue/releases.json")["editions"] if v["id"]==edition]
    choice = obj(projected/"catalogue/release-selection.json")["promotions"][edition]
    check(choice == card["release_selection"] and card["release_discovery"] == "accepted-only"
          and choice["readback"] == validation["readback_rel"] == e["evidence"]["current_format_readback"]
          and choice["tag"] == TAG == card["edition"]["release_tag"] == e["release_tag"]
          and e["release"] == repo+"/releases/tag/"+TAG and not e["current_local_configured_reader"]["public_release_sync_verified"]
          and e["repository"] == repo and e["source_units_translated"] == e["standalone_reader_units"] == 722,
          "Arabic release selection")
    check(release["listed"] == release["available"] == e["release_facts"] == e["available_release"]
          and release["listed"]["assets"] == [{k:v for k,v in a.items() if k!="zip_crc_ok"} for a in doc["files"]]
          and release["listed"]["date"] == projection["stage_date"] == s["staged_utc"][:10], "Hub release metadata")
    slots = e["arabic_editions"]
    downloads = e["ordered_downloads"]
    check(slots == choice["arabic_editions"] == card["edition"]["arabic_editions"]
          and set(slots)=={"main","ar-classical"} and slots["main"]["release_tag"] == TAG
          and slots["main"]["downloads"] == downloads == card["edition"]["ordered_downloads"]
          and e["readers"] == downloads[:2] and e["source_archive"] == downloads[2]
          and [d["format"] for d in downloads] == ["PDF","PDF","ZIP"]
          and [d["profile"] for d in downloads[:2]] == ["international","machrek"]
          and [d["pages"] for d in downloads[:2]] == [counts["complete"],counts["complete_machrek"]]
          and [{k:v for k,v in d.items() if k!="url"} for d in downloads] == choice["assets"]
          and all(d["source_units"]==722 and d["url"]==a["url"] and key(d)==key(a)
                  for d,a in zip(downloads,doc["files"][:3],strict=True)), "Arabic reader and archive identity")
    other = slots["ar-classical"]
    old, = [v for v in obj(src/"catalogue/editions.json")["editions"] if v["id"] == edition]
    historical = [g["downloads"] for g in e["supplementary_downloads"] if not g.get("arabic_branch")]
    check(other["branch"] == "ar-classical" and other["historical"]
          and other["release_tag"] == old["release_tag"] != TAG and other["release"] == old["release"]
          and other["evidence"] == old["evidence"]["current_format_readback"] != choice["readback"]
          and historical == [old["ordered_downloads"], *[g["downloads"] for g in old["supplementary_downloads"]]]
          and other["downloads"] == historical[3] and other["release"] == e["related_editions"][0]["url"],
          "Independent classical branch and previous publications")

def verify():
    dossier = L / "RELEASE_DOSSIER.md"
    summary = L / "DRYRUN_SUMMARY.json"
    s = obj(summary)
    check(s["local_only"] and s["pdfs_final"] and s["final"] and s["gates_green"]
          and s["publication"]["status"] == "NOT RUN" and s["publication"]["reason"].strip()
          and s["upstream"] == ENGLISH and s["base_commit"] == BASE
          and (L / "RELEASE_TAG.txt").read_text().strip() == s["tag"] == TAG,
          "Incorrect release identity, scope or status")
    check(sha(L/"FILE_LIST.tsv") == s["file_list_sha256"] and sha(L/"REPO_DELTA.tsv") == s["repo_delta_sha256"]
          and sha(RUN/"scripts/ar/stage_ar.py") == s["stage_adapter_sha256"]
          and sha(Path("inputs/ar/package_ar_release.py")) == s["supplied_packager_sha256"], "Stale stage inventory")
    files, delta = reconstruct()
    check((len(files),len(delta)) == (s["tracked_files"],s["delta_entries"]), "Manifest counts")
    check(set(p.name for p in A.iterdir()) == set(NAMES)
          and [r["name"] for r in s["assets"]] == list(NAMES) and s["release_notes"]["name"] == "RELEASE_NOTES.md",
          "Asset names or order")
    staged = {}
    for item in s["assets"] + [s["release_notes"]]:
        name = item["name"]
        dest = (A if name in NAMES else L) / name
        staged[name] = identity(dest)
        check(staged[name] == key(item) and item["asset_gate"] == "pass", name + " identity")
    check((A / NAMES[3]).read_bytes() == "".join(f"{staged[n][1]}  {n}\n" for n in NAMES[:3]).encode(),
          "Checksum content")
    check(s["zip"]["crc_ok"] and s["zip"]["asset"] == NAMES[2] and key(s["zip"]) == staged[NAMES[2]],
          "ZIP metadata")
    members = archive(A/NAMES[2], s["commit_sha"], files, commit_blobs(s))
    check(len(members) == s["zip"]["entries"] and len(files) == s["zip"]["files"], "ZIP entry counts")
    nested = check_scans(s, files, staged, members)
    check(TAG=="ar-olp-0722-a699128f-"+s["staged_utc"][:10].replace("-",""),"Staging date")
    from standalone_check import verify as verify_example
    check(s["standalone"]=={t:verify_example(t) for t in ("sets","basics")},"Standalone receipts")
    check(s["carried_proposals"]["rows"]==len(rows(AR/"PROPOSED_CORRECTIONS_CARRIED.tsv"))==13,"Register count")
    counts, fresh = readers(s)
    hub(s, counts)
    pairs = passages()
    text = dossier.read_text(encoding="utf8")
    check(TAG in text and all(n in text and h in text for n,(_,h) in staged.items()),
          "Dossier must identify the tag, four assets and release notes with exact SHA-256 digests")
    return dict(tag=TAG, commit_sha=s["commit_sha"], tracked_files=len(files), delta_entries=len(delta),
                zip_files=s["zip"]["files"], zip_entries=len(members), nested_members=nested, pages=counts,
                total_pages=sum(counts.values()), new_view_required=fresh, assets=s["assets"],
                release_notes=s["release_notes"], publication=s["publication"], passage_pairs=pairs,
                dossier_sha256=sha(dossier), summary_sha256=sha(summary), result="pass")

if __name__ == "__main__":
    print(json.dumps(verify(),indent=2,ensure_ascii=False))
