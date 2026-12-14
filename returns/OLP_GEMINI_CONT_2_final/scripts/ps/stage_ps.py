# SPDX-License-Identifier: MIT
"""Local Pashto staging from the workspace root. --check reads only. stage makes a local release commit."""
from __future__ import annotations
import argparse
import csv
from collections import Counter
import datetime
import hashlib
import importlib.util
import json
from pathlib import Path
import shutil
import subprocess
import sys
import zipfile

import credits
import certificates
import hub_ps
from pages import pdfpaths

SCRIPTS = Path("run/scripts")
RECORD = Path("run/records/ps")
ROOT = Path("work/locale/ps")
OUT = Path("run/releases/ps")
ASSETS = OUT / "assets"
BASE = "3d1bd1743d7792b0a07024a0092350c4db22f157"
ENGLISH = "a699128f273f258ed289b7219c29db3a037c4877"
TARGETS = ("basics", "sets", "complete", "debug")
SOURCE = Path("inputs/ps/package_ps_release.py")
SPEC = importlib.util.spec_from_file_location("package_ps_release", SOURCE)
mp = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(mp)
mp.ROOT = Path(".")
mp.PS = Path("inputs/ps")
mp.LOC = mp.PUB = ROOT
mp.BASE_COMMIT = BASE
mp.STG, mp.ASSETS, mp.HUBP = OUT.resolve(), ASSETS.resolve(), (OUT/"hub").resolve()
mp.WORK = mp.STG/"work"
mp.TOOLS = Path("inputs/tools")
mp.HUB = Path("trees/hub2")
mp.PKG_ROOT, mp.PKG = mp.PS/"layout", mp.PS/"layout/ps"
mp.GATE = SCRIPTS/"ps/ps_asset.py"
sha = mp.sha256_file
rows = mp.read_tsv

def require(test, message):
    if not test:
        raise ValueError(message)

def load(p):
    return json.loads(p.read_text(encoding="utf-8"))

def save(p, text):
    p.write_text(text,encoding="utf-8",newline="\n")

def measure(step):
    subprocess.run(["bash",str(SCRIPTS/"measure.sh"),"Pashto local stage, "+step],check=True)
    return shutil.disk_usage(".").free

def git(*args):
    return mp.git(ROOT,"-c","core.autocrlf=false","-c","core.hooksPath=/dev/null",*args).stdout.strip()

def tracked(revision):
    data = subprocess.check_output(["git","-C",str(ROOT),"ls-tree","-rz",revision])
    result = {}
    for line in data.split(b"\0"):
        if not line:
            continue
        head,path = line.split(b"\t",1)
        mode,kind,oid = head.decode().split()
        require(kind=="blob" and mode in ("100644","100755"),"Non-file Git entry")
        result[path.decode("utf8")] = oid
    return result

def hash_file(path):
    size = path.stat().st_size
    blob = hashlib.sha1(f"blob {size}\0".encode())
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda:f.read(1024*1024),b""):
            blob.update(chunk)
            h.update(chunk)
    return (size,h.hexdigest()),blob.hexdigest()

def list_tree(base):
    return {p.relative_to(base).as_posix() for p in base.rglob("*")
            if ".git" not in p.relative_to(base).parts and (p.is_file() or p.is_symlink())}

def manifest(path, prefix=""):
    data = [r for r in rows(path) if not (prefix and r["path"]=="REPO.json")]
    out = {r["path"].removeprefix(prefix):(int(r["bytes"]),r["sha256"]) for r in data}
    require(len(out)==len(data)>0 and all(r["path"].startswith(prefix) for r in data),"Invalid manifest")
    return out

def verify_source():
    require(not git("remote"),"Staging must use the isolated local repository")
    require(load(Path("depot/ps/REPO.json"))["head_commit"]==BASE,"Wrong input revision")
    require(load(Path("depot/en/REPO.json"))["head_commit"]==ENGLISH,"Wrong English revision")
    ancestry = git("rev-list","--reverse","HEAD").splitlines()
    require(len(ancestry) in (1,2) and git("show","-s","--format=%s",ancestry[0])=="Input tree "+BASE,
            "Unexpected synthetic base or local history")
    before = manifest(Path("depot/ps/FILE_LIST.tsv"),"repo/")
    after = manifest(OUT/"FILE_LIST.tsv")
    require(list_tree(ROOT)==after.keys(),"FILE_LIST.tsv and working tree have different paths")
    for tree,inventory in [(Path("trees/ps"),before),(ROOT,after)]:
        blobs = {}
        for name,identity in inventory.items():
            p = tree/name
            require(p.is_file() and not p.is_symlink(),f"Expected a regular file for {name}")
            actual,blobs[name] = hash_file(p)
            require(actual==identity,f"Manifest size or SHA-256 mismatch for {name}")
        if tree!=ROOT:
            require(blobs==tracked(ancestry[0]),"Local input commit differs from the verified repository ZIP tree")
    delta = rows(OUT/"REPO_DELTA.tsv")
    diffs = {n for n in before.keys()|after.keys() if before.get(n)!=after.get(n)}
    require(len(delta)==len(diffs) and {r["path"] for r in delta}==diffs,"Delta path coverage")
    require(list_tree(OUT/"repo")==diffs & after.keys(),"Delta payload file set")
    for r in delta:
        name = r["path"]
        action = "deleted" if name not in after else ("added" if name not in before else "modified")
        require(r["change"]==action and r["reason"].strip() and r["sha256_before"]==before.get(name,(0,""))[1]
                and r["sha256_after"]==after.get(name,(0,""))[1],f"Delta mismatch for {name}")
        if name in after:
            require(sha(OUT/"repo"/name)==after[name][1],f"Delta bytes differ for {name}")
    return after,blobs,ancestry,delta

def verify_evidence(files):
    from ps_register import carry
    registered=carry()
    counts=(len(registered),len({r['file_and_line'].split(':')[0] for r in registered}))
    require(mp.carried_counts()==counts,"Pashto carry count has changed. Reconcile it with the final text.")
    base = RECORD/"structure/current"
    inventory = rows(base/"INVENTORY.tsv")
    units = {r["file"]:r["unit"] for r in inventory}
    require(len(units)==len(inventory)==len(set(units.values()))==722,"Unit inventory")
    for r in inventory:
        fn = r["file"]
        require(r["ps_sha256"]==files[fn][1] and r["en_sha256"]==sha(Path("trees/en")/fn)
                and r["en_dependencies"]==r["ps_dependencies"],f"Stale bilingual evidence for {fn}")
    struct = load(base/"SUMMARY.json")
    require(struct["unpaired"]==0 and not struct["missing_unit"] and not struct["missing_import_targets"],"Coverage gaps")
    compares = rows(base/"IN031.tsv")
    require(len(compares)==3*722 and {(r["file"],r["test"]) for r in compares}
            =={(n,t) for n in units for t in ("formula","label","ref")},"in_031 coverage")
    diffs = {(r["file"],r["test"]) for r in compares if int(r["ps_only"])+int(r["en_only"])}
    reviewed = {(r["file"],r["test"]) for r in rows(base/"REVIEWED_DIFFERENCES.tsv") if r["reason"].strip()}
    require(diffs==reviewed,"Unreviewed formula, label or reference differences")
    features = rows(base/"STRUCTURE.tsv")
    flags = {r["file"] for r in features if r["flags"]}
    require({r["file"] for r in features}==units.keys() and flags <= {
        r["file"] for r in rows(base/"FLAG_REVIEW.tsv") if r["evidence"].strip()},"Unreviewed structure flags")
    builds = rows(RECORD/"BUILD_INPUTS.tsv")
    for target in ("complete","debug"):
        bound = [r for r in builds if r["target"]==target]
        require(len(bound)==722 and {r["file"] for r in bound}==units.keys(),f"{target} input scope")
        for r in bound:
            require(r["unit"]==units[r["file"]] and r["build_sha256"]==r["expected_sha256"]==files[r["file"]][1],
                    f"{target} build inputs differ for {r['file']}")
    accepted = rows(Path("run/ENGLISH_HUNKS_ps.tsv"))
    require(len(accepted)==len({r["id"] for r in accepted})==551 and
            all(r["result"] in {"renders","does not reach translation","repaired"} and r["reason"].strip()
                for r in accepted),"English hunk ledger")
    proposed = rows(RECORD/"proposals/OPEN_PR_HUNKS_ps.tsv")
    require(len(proposed)==len({r["hunk"] for r in proposed})==921,"Open PR hunk ledger")
    for r in proposed:
        require(r["reason"].strip() and r["result"] in {"accepted reading","carried proposal","proposed file absent",
                "documentation pointer"},"Incomplete proposal decision")
        for tree,prefix in [(ROOT,"pashto"),(Path("trees/en"),"english")]:
            span = r[prefix+"_lines"]
            p = tree/r["file"]
            if span:
                start,end = map(int,span.split("-"))
                passage = "\n".join(p.read_text(encoding="utf-8-sig").splitlines()[start-1:end])
            else:
                require(not p.is_file(),"Unbound proposal passage")
                passage = ""
            require(hashlib.sha256(passage.encode()).hexdigest()==r[prefix+"_sha256"],
                    f"Stale {prefix} proposal span {r['hunk']}")
    accepted_sources=rows(RECORD/"hunks/PASSAGE_FILES.tsv")
    require(len(accepted_sources)==len({r["file"] for r in accepted}),"English source record count")
    for r in accepted_sources:
        require(r["edition_SHA256"]==files[r["edition_file"]][1] and r["English_SHA256"]==sha(Path("trees/en")/r["file"]),
                "Stale accepted source coverage for "+r["file"])
    source_digest=sha(RECORD/"COMPLETE_INCLUSION.json")
    with (OUT/"builds/complete/INCLUSION.csv").open(encoding="utf-8-sig",newline="") as f:
        included={r["unit"] for r in csv.DictReader(f) if r["event"]=="include"}
    require(included==set(units.values()),"Complete reader inclusion log differs from source inventory")
    documents = {n:(ROOT/n).read_text(encoding="utf8") for n in ("README.md","README.en.md","CONTRIBUTING.md","README.ps-Arab-PK.md")}
    require(all(credits.AI in documents[n] for n in ("README.md","README.en.md","CONTRIBUTING.md"))
            and all(credits.PS in documents[n] for n in ("README.md","README.ps-Arab-PK.md","CONTRIBUTING.md"))
            and all(mp.TAG in documents[n] for n in ("README.md","README.en.md")),"Role-specific credits or release tag")
    verify_credits(files)
    return {"in031_gate":{"pass":True,"units":len(units),"tests":len(compares),"reviewed":dict(Counter(t for _,t in diffs)),
            "unresolved":0,"complete_inclusion_sha256":source_digest,"structural_flags_reviewed":len(flags)},
            "propagation":{"pass":True,**certificates.sync(),"accepted_hunks":dict(Counter(r["result"] for r in accepted)),
            "open_pr_hunks":len(proposed),"unmerged_changes_carried":counts[0]},
            "carried_proposals":{"rows":counts[0],"files":counts[1],"ids":sorted({r["proposal"] for r in registered}),"register_sha256":sha(ROOT/"PROPOSED_CORRECTIONS_CARRIED.tsv")}}

def verify_credits(files):
    root=RECORD/"attribution"
    info=load(root/"SUMMARY.json")
    require(info["residual_hits"]==info["unresolved_credit_settings"]==0,"Unresolved in_041 wording")
    records=rows(root/"PRESERVED.tsv")
    require(len(records)==info["earlier_READMEs_identical"]==5,"Original README coverage")
    for r in records:
        require(files[r["file"]][1]==r["migration_sha256"]==r["final_sha256"],"Changed preserved README "+r["file"])
    current=rows(root/"CURRENT_SWEEP.tsv")
    require(len(current)==info["current_text_files"],"Text sweep count")
    for r in current:
        f=r["file"]
        digest=files[f][1]
        if f=="SOURCE_CORRECTIONS.md":
            original=(Path("trees/ps")/f).read_bytes()
            annotated=(ROOT/f).read_bytes()
            require(annotated.endswith(original),"Historical source corrections changed")
            digest=hashlib.sha256(annotated[:-len(original)]).hexdigest()
        require(not int(r["final_in041_hits"]) and r["scanned_sha256"]==digest,"Refresh credit sweep for "+f)
    return info

def check_reader(target):
    original,_,d = pdfpaths(target)
    need = [d/"GATES.json",d/"PAGE_HEALTH.tsv",OUT/f"PAGE_RECORDS_{target}.tsv",d/original.name,d/original.with_suffix(".log").name]
    missing = [str(p.relative_to(OUT)) for p in need if not p.is_file()]
    require(not missing,"Missing " + ", ".join(missing))
    g = load(need[0])
    require(g["target"]==target and g["pdf"]==original.name and g["automatic_gate"] is True and g["olp_links"] is True,
            f"{target} automatic or link gate")
    require(all(g[k]==0 for k in ("tex_errors","missing_character","undefined_ref","undefined_citation","duplicate_label",
             "over_2pt","notdef","raw_markers","empty_pages")) and 0<=g["max_pt"]<=2,f"{target} final counts")
    if target in ("complete","debug"):
        directed=rows(d/"ITEM_ARROWS.tsv")
        require(len(directed)==7 and all(x["pdf_sha256"]==g["pdf_sha256"] and x["verdict"]=="pass" and
                x["driver_sha256"]==sha(ROOT/("open-logic-"+target+".tex")) and x["log_sha256"]==g["original_log_sha256"]
                for x in directed),"Unverified order of the seven proof steps")
    if target=="complete":
        require(g["coverage"]==722 and g["defIff"] is True,"Complete reader coverage or defIff")
    require(sha(need[3])==g["pdf_sha256"] and sha(need[4])==g["saved_log_sha256"],f"{target} build bytes")
    for suffix,k in ((".log","original_log_sha256"),(".xdv","xdv_sha256"),(".olp-links.json.gz","audit_sha256")):
        p = original.with_suffix(suffix)
        if p.exists():
            require(sha(p)==g[k],f"{target} mismatch for {suffix}")
    for name in ("RENDER_GUARD.json", "LINK_EVIDENCE.json", "SECOND_PARSE.json"):
        require((d/name).is_file(), f"Missing {target} secondary check {name}")
    guard=load(d/"RENDER_GUARD.json")
    links=load(d/"LINK_EVIDENCE.json")
    second=load(d/"SECOND_PARSE.json")
    require(guard["flagged_pages"]==guard["overflow_threshold_commands"]==0 and guard["pdf_sha256"]==g["pdf_sha256"]
            and guard["bound_inputs_sha256"]==sha(RECORD/"toolchain"/("INPUT_BINDING_"+target+".tsv")),
            f"{target} positions or active overflow settings need examination")
    require(links["unresolved"]==0 and links["final_pdf_sha256"]==g["pdf_sha256"] and links["link_actions_preserved"]
            and links["equal_rgb_and_text"] and second["matches_current_gate"]
            and second["original_log_sha256"]==g["original_log_sha256"],f"{target} link certificate or independent parse")
    offset=load(d/"MARGINS.json")
    require(offset["sha256"]==g["pdf_sha256"] and offset["flags"]==0 and
            offset["pages"]==g["pages"] and offset["spans"]==offset["left"]+offset["right"] and
            offset["boxes_sha256"]==sha(d/"MARGIN_BOXES.tsv") and offset["margins_sha256"]==sha(d/"MARGINS.tsv") and
            (target=="complete" or 0<offset["placements"]<=offset["spans"]), f"{target} label placement")
    frame=load(d/"FRAMES.json")
    require(frame["pdf_sha256"]==g["pdf_sha256"] and frame["pages"]==g["pages"] and not frame["empty_segments"]
            and frame["frame_details_sha256"]==sha(d/"WIDE_FRAMES.tsv"),f"{target} wide frame segments")
    pages = mp.pdf_pages(need[3])
    health,review = rows(need[1]),rows(need[2])
    require(pages==g["pages"]==len(health)==len(review)>0,
            f"{target} has {len(review)} recorded page views for {pages} pages")
    by_page = {int(r["page"]):r for r in review}
    require(set(by_page)==set(range(1,pages+1)),f"{target} page coverage")
    for i,r in enumerate(health,1):
        obs = by_page[i]
        require(int(r["page"])==i and not int(r["notdef"]) and not int(r["raw_markers"]) and int(r["ink_pixels"])>0,
                f"{target} page {i} health")
        require(obs["edition"]=="ps" and obs["pdf"]==g["pdf"] and obs["pdf_sha256"]==g["pdf_sha256"] and
                r["image_sha256"]==obs["image_sha256"]==sha(d/f"view/{i:04d}.png") and
                obs["verdict"]=="pass" and obs["observations"].strip(),f"{target} page {i} review")
    return {**g,"proof_endings":certificates.proof(target),"pages_reviewed":pages,"gate_sha256":sha(need[0]),"health_sha256":sha(need[1]),"review_sha256":sha(need[2])}

def preflight():
    files,blobs,history,delta = verify_source()
    evidence = verify_evidence(files)
    readers,errors = {},[]
    for t in TARGETS:
        try:
            readers[t] = check_reader(t)
            print(f"{t}: {readers[t]['pages_reviewed']} pages checked")
        except (ValueError,OSError) as e:
            errors.append(f"{t}: {e}")
    require(not errors,"\n".join(errors))
    return files,blobs,history,delta,evidence,readers

def message(readers):
    total = sum(r["pages_reviewed"] for r in readers.values())
    return f"""Align the Pashto edition with Open Logic a699128f

Align all 722 units with the accepted English and keep the numbered
implications in source order. Retain the common 26.12 layout and the earlier release history.
Update Pashto references, diagram spacing and unit digests. Identify the
original translators and subsequent review from the Pashto release records.

The complete reader has {readers['complete']['pages']} pages. The four local builds have
{total} recorded page reviews. The release tag is {mp.TAG}.
The release register identifies {mp.carried_counts()[0]} proposed corrections under review.

{credits.AI}
"""

def commit_local(blobs,history,msg):
    if len(history)==1:
        git("add","--all","--force","--",".")
        tree = git("write-tree")
        require(tracked(tree)==blobs,"Git index differs from FILE_LIST.tsv")
        git(*mp.IDENT,"commit","--quiet","--no-gpg-sign","--cleanup=verbatim","-F",str((OUT/"COMMIT_MESSAGE.txt").resolve()))
    commit = git("rev-parse","HEAD")
    require(git("show","-s","--format=%P",commit)==history[0] and tracked(commit)==blobs
            and git("show","-s","--format=%B",commit)==msg.strip(),"Local release commit mismatch")
    domains = mp.commit_domains(ROOT,commit)
    require(domains["pass"] and domains["author_domain"]==domains["committer_domain"]=="users.noreply.github.com",
            "Commit identity check")
    return commit,{"commit_sha":commit,"commit_reused":len(history)==2,
        "synthetic_base_commit":history[0],"input_history":"The isolated base is a single local commit of the verified repository ZIP.",
        "diff_shortstat":git("diff","--shortstat",history[0],commit),
        "commit_domains":{"author":domains["author_domain"],"committer":domains["committer_domain"]}}

def verify_zip(commit,files):
    with zipfile.ZipFile(ASSETS/mp.ZIP_NAME) as z:
        require(z.comment==commit.encode(),"git archive source commit mismatch")
        observed = set()
        for item in z.infolist():
            require(item.filename.startswith(mp.ZIP_PREFIX),"Unprefixed source entry")
            if item.is_dir():
                continue
            name = item.filename[len(mp.ZIP_PREFIX):]
            require(name in files and name not in observed,"Duplicate or unexpected source file")
            h = hashlib.sha256()
            with z.open(item) as member:
                for block in iter(lambda:member.read(1024*1024),b""):
                    h.update(block)
            require((item.file_size,h.hexdigest())==files[name],f"ZIP member differs for {name}")
            observed.add(name)
        require(observed==files.keys(),"Source ZIP is incomplete")

def notes(pdf,archive,readers):
    count = pdf["pages"]
    total = sum(r["pages_reviewed"] for r in readers.values())
    number = lambda n:str(n).translate(str.maketrans("0123456789","۰۱۲۳۴۵۶۷۸۹"))
    prior = f"{mp.REPO_URL}/releases/tag/{mp.PREV_TAG}"
    return f"""# Open Logic — پښتو / Pashto

`{mp.TAG}`

دا پښتو خپرونه د اوپن لاجک پروژې د منل شوي انګرېزي متن `a699128f` ټول ۷۲۲ واحدونه رانغاړي۔ بشپړ کتاب {number(count)} مخونه لري۔ په دې پښتو ګڼه کښې د انګرېزي متن {number(mp.carried_counts()[0])} وړانديز شوي سمونونه شته چې لا هم د اصلي پروژې تر کتنې لاندې دي او په `PROPOSED_CORRECTIONS_CARRIED.tsv` کښې لست شوي دي۔

This Pashto edition covers all 722 source units in the accepted English revision `a699128f`. The complete reader has {count} pages. This edition carries {mp.carried_counts()[0]} proposed corrections to the English that are still under upstream review and are listed in `PROPOSED_CORRECTIONS_CARRIED.tsv`.

## لوستل او سمول / Reading and editing

| دوتنه / File | منځپانګه / Contents | بايټونه / Bytes | SHA-256 |
| --- | --- | ---: | --- |
| `{pdf['asset']}` | بشپړ پښتو کتاب / Complete reader | {pdf['bytes']} | `{pdf['sha256']}` |
| `{archive['asset']}` | د سمولو وړ سرچينې او اسناد / Editable sources and records | {archive['bytes']} | `{archive['sha256']}` |

د دواړو دوتنو د تاييد دپاره د `SHA256SUMS.txt` شمېرې وکاروئ۔ د سرچينو په بسته کښې د 26.12 بڼې LaTeX دوتنې او په `BUILD.md` کښې د کتاب د جوړولو لارښوونې شته۔ د پخوانۍ خپرونې بشپړ LaTeX او EPUB په هماغه خپرونه کښې موندلے شئ۔

Use `{mp.SUMS_NAME}` to verify the downloads. The ZIP contains the LaTeX sources in the 26.12 locale layout and build instructions in `BUILD.md`. The [earlier release]({prior}) retains its cumulative LaTeX and EPUB.

## کتنه / Checks

د بشپړ کتاب، د تېروتنو د موندنې د نسخې، د سټونو د څپرکي او د بنسټونو د برخې ټول {number(total)} مخونه کتل شوي دي۔ د څلورو واړو PDF دوتنو د تړنو او مخونو کتنه بريالۍ وه۔ د XeLaTeX د وروستي ځل د چلولو په رپوټونو کښې تېروتنه، ورک تورى، ناتعريف شوې حواله يا ماخذ، تکراري نښه او له ټاکلې پولې څخه تر دوو ټکو زيات وتلے بکس نشته۔ د لوستلو دپاره يوازې د بشپړ کتاب PDF ورکړل شوے دے۔

The visual review covered {total} pages across the complete reader, the debug reader, the sets chapter and the basics section. All four PDFs passed the link and page checks. The final XeLaTeX logs show no TeX errors, missing characters, undefined references or citations, duplicate labels or boxes overfull by more than 2 pt. The complete PDF is the reader offered here.

## ونډه او جواز / Credits and licence

اصلي متن او پښتو ژباړه د CC BY 4.0 له مخې خپرېږي۔ د انځورونو، عکسونو او ليکبڼو جلا شرطونه او د ونډې يادونې پر ځاے پاتې دي۔

{credits.PS}

The text and the Pashto adaptation are licensed under CC BY 4.0. The separate notices and licences for figures, photographs and fonts continue to apply.

{credits.AI}
"""

def scan(paths,output):
    measure("asset gate "+output.name)
    p = subprocess.run([sys.executable,"-B",str(mp.GATE),*map(str,paths),"--out",str(output)])
    summary = load(output/"SUMMARY.json")
    require(p.returncode==0 and summary["result"]=="pass",f"Inspect {output}/HITS.tsv")
    return summary,rows(output/"ASSETS.tsv")

def stage():
    require(__debug__,"The supplied packager uses assertions. Run with normal Python checks.")
    measure("prerequisites")
    files,blobs,history,delta,evidence,readers = preflight()
    layout=load(RECORD/"layout_ps/SUMMARY.json")
    require(layout["result"]=="pass" and layout["inputs"][str(OUT/"REPO_DELTA.tsv")]==sha(OUT/"REPO_DELTA.tsv")
            and layout["inputs"][str(OUT/"FILE_LIST.tsv")]==sha(OUT/"FILE_LIST.tsv"),"Layout manifest or replay disagreement")
    credit = verify_credits(files)
    complete = readers["complete"]
    reader = OUT/"builds/complete"/complete["pdf"]
    free = measure("precommit checks")
    require(free>sum(n for n,_ in files.values()) + sum(p.stat().st_size for p in mp.HUB.rglob("*") if p.is_file()) + 256*1024**2,
            "Insufficient space for local archive and scratch hub")
    msg = message(readers)
    save(OUT/"COMMIT_MESSAGE.txt",msg)
    save(OUT/"RELEASE_TAG.txt",mp.TAG+"\n")
    before,checks = scan([ROOT,reader,OUT/"COMMIT_MESSAGE.txt",OUT/"RELEASE_TAG.txt"],RECORD/"precommit")
    inspected = {r["member"]:r["sha256"] for r in checks}
    require(inspected[reader.name]==complete["pdf_sha256"] and all(inspected[n]==v[1] for n,v in files.items()),
            "Precommit scan does not match approved source and PDF")
    mp.pdf_status = lambda:({"source":reader.name,"final":True,"problems":[],"metrics":complete},reader)
    ASSETS.mkdir(parents=True,exist_ok=True)
    pdf,final = mp.stage_pdf(placeholder=False)
    require(final and pdf["staged"] and pdf["pages"]==complete["pages"] and pdf["sha256"]==complete["pdf_sha256"],
            "Staged PDF differs from approved reader")
    measure("Git commit and git archive")
    commit,sync = commit_local(blobs,history,msg)
    archive = mp.build_zip(commit)
    verify_zip(commit,files)
    sums = mp.write_sums(pdf,archive)
    require((ASSETS/mp.SUMS_NAME).read_bytes()==sums.encode(),"Checksum list bytes")
    release = notes(pdf,archive,readers)
    require(credits.PS in release and credits.AI in release and not credits.old.search(release),"Release note credit check")
    save(OUT/"RELEASE_NOTES.md",release)
    offered = [ASSETS/n for n in (mp.PDF_NAME,mp.ZIP_NAME,mp.SUMS_NAME)]
    require(set(ASSETS.iterdir())==set(offered),"Unexpected staged file")
    gate,inspected = scan([*offered,OUT/"RELEASE_NOTES.md"],OUT/"asset_gate")
    require(len(inspected)==4 and all(r["result"]=="pass" and r["sha256"]==sha(p) and r["member"]==p.name and
            int(r["bytes"])==p.stat().st_size for r,p in zip(inspected,[*offered,OUT/"RELEASE_NOTES.md"],strict=True)),
            "Asset scan records differ from staged files")
    assets = [{"name":r["member"],"bytes":int(r["bytes"]),"sha256":r["sha256"],"asset_gate":r["result"]} for r in inspected]
    measure("hub validation")
    hub = hub_ps.preview(commit,pdf,archive)
    require(hub["simulated"]["pass"] and hub["pass"],"Local hub preview")
    receipt = load(OUT/"hub/readback_preview.json")
    require([{k:r[k] for k in ("name","bytes","sha256")} for r in receipt["files"]]==[
            {k:r[k] for k in ("name","bytes","sha256")} for r in assets[:3]],"Hub receipt disagrees with staged files")
    summary = {"tag":mp.TAG,"base_commit":BASE,"upstream":ENGLISH,**sync,"tracked_files":len(files),
        "file_list_sha256":sha(OUT/"FILE_LIST.tsv"),"repo_delta_sha256":sha(OUT/"REPO_DELTA.tsv"),
        "delta_entries":len(delta),"retired_legacy_zips":[r["path"] for r in delta if r["change"]=="deleted" and r["path"].endswith(".zip")],
        "stage_adapter_sha256":sha(Path(__file__)),"supplied_packager_sha256":sha(SOURCE),
        "supplied_functions":["carried_counts","stage_pdf","build_zip","write_sums","commit_domains"],
        "stage_scope":"Offline stage. Paths rebound to the verified locale tree. The final GATES.json and page records replace the original metrics locator. The input already uses the common 26.12 layout.",
        "readers":readers,"layout":layout,**evidence,"in041":credit,"precommit_scan":before,"asset_gate":gate,
        "pdf":pdf,"zip":archive,"assets":assets[:3],"release_notes":assets[3],"hub":hub,
        "local_only":True,"pdf_final":final,"gates_green":True,"final":True,
        "publication":{"status":"NOT RUN","reason":"Local stage only. No remote tag check, push, upload, anonymous readback or deployed-site validation."},
        "staged_utc":datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")}
    save(OUT/"DRYRUN_SUMMARY.json",json.dumps(summary,ensure_ascii=False,indent=2)+"\n")
    print("Local stage complete",commit,mp.TAG,flush=True)
    return summary

if __name__=="__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check",action="store_true",help="read-only check of inputs, final builds and all page records")
    parser.add_argument("action",nargs="?",choices=["stage"])
    args = parser.parse_args()
    if args.check and args.action:
        parser.error("Select --check or stage")
    try:
        if args.action=="stage":
            stage()
        else:
            preflight()
            print("Preconditions passed. No commit or staging action taken.")
    except (ValueError,FileNotFoundError) as exc:
        print(exc,file=sys.stderr)
        raise SystemExit(1)
