# SPDX-License-Identifier: MIT
"""Verify and stage the Modern Standard Arabic release in the isolated workspace.

Run from the workspace root. The default and --check are read-only. Only
'stage' can write a local commit and a package. There is no publication mode.
"""
from __future__ import annotations
import argparse
from collections import Counter
import csv
import datetime
import gzip
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import zipfile

sys.dont_write_bytecode = True
csv.field_size_limit(16 * 1024**2)
from pages import pdfpaths

SCRIPTS = Path("run/scripts")
RECORD = Path("run/records/ar")
ROOT = Path("work/locale/ar")
OUT = Path("run/releases/ar")
ASSETS = OUT / "assets"
BASE = "3fb1de48cf722c742becf25e0cabfeaaa9b4644c"
ENGLISH = "a699128f273f258ed289b7219c29db3a037c4877"
PROFILES = {"international": "complete", "machrek": "complete_machrek"}
TARGETS = (*PROFILES.values(), "debug")
SOURCE = Path("inputs/ar/package_ar_release.py")
SPEC = importlib.util.spec_from_file_location("package_ar_release", SOURCE)
mp = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(mp)
mp.ROOT, mp.OL, mp.AR = Path("."), Path("work"), Path("inputs/ar")
mp.LOC = mp.PUB = ROOT
mp.STG, mp.ASSETS, mp.HUBP = OUT.resolve(), ASSETS.resolve(), (OUT/"hub").resolve()
mp.WORK = mp.STG / "work"
mp.VERIFICATION_EXTRA = mp.STG / "VERIFICATION_EXTRA.json"
mp.TOOLS = Path("inputs/tools")
import credits
mp.HUB = Path("trees/hub2")
mp.TAG = credits.TAG
mp.PKG_ROOT, mp.PKG = mp.AR/"layout", mp.AR/"layout/ar"
mp.GATE = SCRIPTS/"ar/ar_asset.py"
sha, rows = mp.sha256_file, mp.read_tsv

def require(test, message):
    if not test:
        raise ValueError(message)

def load(p):
    return json.loads(p.read_text(encoding="utf-8"))

def save(p, text):
    p.write_text(text,encoding="utf-8",newline="\n")

def measure(step):
    subprocess.run(["bash",str(SCRIPTS/"measure.sh"),"Modern Standard Arabic local stage, "+step],check=True)
    return shutil.disk_usage(".").free

def git(*args):
    return mp.git(ROOT,"-c","core.autocrlf=false","-c","core.hooksPath="+os.devnull,*args).stdout.strip()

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
    require(mp.BASE_COMMIT==BASE and git("rev-parse","--show-toplevel")==str(ROOT.resolve()),"Wrong Arabic checkout")
    require(not git("remote"),"Staging must use the isolated local repository")
    require(load(Path("depot/ar/REPO.json"))["head_commit"]==BASE,"Wrong input revision")
    require(load(Path("depot/en/REPO.json"))["head_commit"]==ENGLISH,"Wrong English revision")
    ancestry = git("rev-list","--reverse","HEAD").splitlines()
    require(len(ancestry) in (1,2) and git("show","-s","--format=%s",ancestry[0])=="Input tree "+BASE,
            "Unexpected synthetic base or local history")
    before = manifest(Path("depot/ar/FILE_LIST.tsv"),"repo/")
    after = manifest(OUT/"FILE_LIST.tsv")
    require(list_tree(ROOT)==after.keys(),"FILE_LIST.tsv and working tree have different paths")
    for tree,inventory in [(Path("trees/ar"),before),(ROOT,after)]:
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

def verify_layout(files):
    info = load(RECORD/"layout_ar/SUMMARY.json")
    require(info["result"]=="pass" and info["edition"]=="ar" and info["base_commit"]==BASE,"Layout check")
    for path in (OUT/"FILE_LIST.tsv", OUT/"REPO_DELTA.tsv", Path("depot/ar/FILE_LIST.tsv")):
        require(info["inputs"][str(path)]==sha(path),"Stale layout receipt for "+path.name)
    actual = info["updated_layout_result"]
    fp = hashlib.sha256()
    for k,(size,h) in sorted(files.items()):
        fp.update(f"{k}\t{size}\t{h}\n".encode())
    require(actual==info["post_layout_result"] and not actual["mismatches"] and
            actual["files"]==len(files) and actual["tree_sha256"]==fp.hexdigest(),
            "Layout replay and release tree differ")
    return info

def check_passage(r):
    for k,tree in (("english",Path("trees/en")),("arabic",ROOT)):
        p,span = tree/r["file"],r[k+"_lines"]
        if span:
            lo,hi=map(int,span.split("-"))
            lines=p.read_text(encoding="utf-8-sig").splitlines()
            require(1<=lo<=hi<=len(lines),"Passage coordinates in "+r["file"])
            text="\n".join(lines[lo-1:hi])
        else:
            require(r.get("hunk") in ("391-02","392-01") and not p.is_file(),"Unbound source passage")
            text=""
        require(json.loads(r[k])==text,f"Stale {k} passage in {r['file']} {span}")
        if k+"_sha256" in r:
            require(hashlib.sha256(text.encode()).hexdigest()==r[k+"_sha256"],"Proposal hash "+r["hunk"])

def verify_propagation(files):
    # Compare release copies with the full line-indexed bilingual evidence.
    for path in [Path("run/ENGLISH_HUNKS_ar.tsv"),*(RECORD/"proposals").glob("*_ar.tsv"),
                 RECORD/"proposals/CARRIED_NON_PR.tsv",
                 *(RECORD/"sync"/(f+".tsv") for f in ("PROPAGATION","PASSAGES","UNCLEAR","RESIDUAL_TEXT","ENGLISH_ERRATA"))]:
        require(sha(path)==sha(OUT/path.name),"Refresh release evidence "+path.name)
    history = rows(OUT/"ENGLISH_HUNKS_ar.tsv")
    require(len(history)==len({r["id"] for r in history})==551 and
            all(r["result"] in ("renders","does not reach translation","repaired")
                and r["reason"].strip() and r["edition_lines"] for r in history),"Accepted English hunk coverage")
    sources = rows(RECORD/"hunks/PASSAGE_FILES.tsv")
    require({r["file"] for r in sources}=={r["file"] for r in history},"Accepted file index")
    for r in sources:
        require(sha(Path("trees/en")/r["file"])==r["English_SHA256"] and files[r["edition_file"]][1]==r["edition_SHA256"],
                "Changed source for accepted hunk "+r["file"])
    pr = rows(OUT/"OPEN_PR_HUNKS_ar.tsv")
    require(len(pr)==len({r["hunk"] for r in pr})==921,"Open PR ledger")
    for a,b in zip(pr,rows(OUT/"OPEN_PR_PASSAGES_ar.tsv"),strict=True):
        require(a["hunk"]==b["hunk"] and a["reason"].strip() and
                a["result"] in ("accepted reading","proposed file absent","documentation pointer","carried proposal in part"),"Open PR "+a["hunk"])
        check_passage(a|b)
    for f,count in (("PROPOSED_CORRECTIONS_INDEX_ar",955),("DRAFT_INDEX_ar",1138)):
        index = rows(OUT/(f+".tsv"))
        require(len(index)==len({r["source_row"] for r in index})==count and
                all(r["evidence"] and r["keys"] for r in index),"Unmapped inherited proposals in "+f)
    raw = rows(Path("trees/ar/evidence/sync-20261130/PROPAGATION.tsv"))
    sync = rows(OUT/"PROPAGATION.tsv")
    require(len(sync)==len(raw)==len({r["reason"] for r in sync})==1565,"November ledger")
    for n,(a,b,c) in enumerate(zip(raw,sync,rows(OUT/"PASSAGES.tsv"),strict=True),1):
        require(a["path"]==b["file"]==c["file"] and a["change_id"]==b["change_id"] and
                int(b["row"])==n and b["reason"].strip() and (b["decision"].startswith("accepted ") or b["decision"]=="carried proposal in part") and
                all(b[k]==c[k] for k in ("row","english_lines","arabic_lines")),f"November row {n}")
        check_passage(c)
    unclear = rows(OUT/"UNCLEAR.tsv")
    require(unclear==[r for r in sync if r["triage"]=="UNCLEAR"],"UNCLEAR ledger mismatch")
    for f,count in (("CARRIED_NON_PR",21),("ENGLISH_ERRATA",6)):
        entries=rows(OUT/(f+".tsv"))
        require(len(entries)==count and all(r["reason"].strip() for r in entries),"Incomplete "+f)
        for r in entries:
            check_passage(r)
    return {"pass":True,"rows":len(sync),"unclear":len(unclear),"errata":6,"non_pr":21,
            "decisions":dict(Counter(r["decision"] for r in sync)),
            "triage":dict(Counter(r["triage"] for r in sync)),
            "accepted_hunks":dict(Counter(r["result"] for r in history)),
            "open_pr_hunks":len(pr),"unmerged_changes_carried":mp.carried_counts()[0]}

def verify_evidence(files):
    import ar_proposals
    count,num_files,h=ar_proposals.verify()
    require(mp.carried_counts()==(count,num_files) and h==files["PROPOSED_CORRECTIONS_CARRIED.tsv"][1],"Incorrect proposal register")
    require(len(rows(RECORD/"proposals/CARRIED_EDITS.tsv"))==count,"Missing bilingual evidence")
    base=RECORD/"structure/current"
    inventory=rows(base/"INVENTORY.tsv")
    units={r["file"]:r["unit"] for r in inventory}
    require(len(units)==len(inventory)==len(set(units.values()))==722,"Bilingual unit coverage")
    for r in inventory:
        f=r["file"]
        require(r["ar_sha256"]==files[f][1] and r["en_sha256"]==sha(Path("trees/en")/f)
                and r["en_dependencies"]==r["ar_dependencies"],"Stale bilingual evidence "+f)
    struct=load(base/"SUMMARY.json")
    require(not struct["unpaired"] and not struct["missing_unit"] and not struct["missing_import_targets"],"Coverage gaps")
    deps=rows(base/"IMPORTS.tsv")
    require(len(deps)==734 and all(r["ar_exists"]==r["en_exists"]=="1" and r["ar_count"]==r["en_count"] for r in deps),
            "Incomplete import graph")
    checks=rows(base/"IN031.tsv")
    require(len(checks)==3*722 and {(r["file"],r["test"]) for r in checks}
            =={(n,t) for n in units for t in ("formula","label","ref")},"in_031 coverage")
    diffs={(r["file"],r["test"]) for r in checks if int(r["ar_only"])+int(r["en_only"])}
    nested=rows(base/"NESTED.tsv")
    verbatim=rows(base/"VERBATIM.tsv")
    require({r["file"] for r in nested}=={r["file"] for r in verbatim}==units.keys(),"Nested or verbatim coverage")
    literal=rows(base/"VERBATIM_REVIEW.tsv")
    require(all(r["literal_equal"]=="True" and r["en_count"]==r["ar_count"] and
                r["en_sha256"]==r["ar_sha256"] for r in verbatim)
            and len(literal)==sum(int(r["ar_count"]) for r in verbatim)
            and all(r["reason"].strip() and r["en_sha256"]==r["ar_sha256"] for r in literal),
            "Unverified verbatim text or program")
    diffs.update((r["file"],"nested") for r in nested if r["ar_only"] or r["en_only"])
    reviewed={(r["file"],r["test"]) for r in rows(base/"REVIEWED_DIFFERENCES.tsv") if r["reason"].strip()}
    require(diffs==reviewed,"Unreviewed mathematical or cross-reference difference")
    features=rows(base/"STRUCTURE.tsv")
    flags={r["file"] for r in features if r["flags"]}
    require({r["file"] for r in features}==units.keys() and flags <=
            {r["file"] for r in rows(base/"FLAG_REVIEW.tsv") if r["evidence"].strip()},"Unreviewed structure flags")
    applications=rows(OUT/"READER_INPUTS.tsv")
    require(len(applications)==len(units) and {r["file"] for r in applications}==units.keys(),"Missing reader inputs")
    for r in applications:
        f=r["file"]
        expected_debug="yes" if r["complete_context"]=="normal" and f!="content/open-logic-about.tex" else "no"
        require(r["unit"]==units[f] and r["sha256"]==files[f][1] and r["complete_context"]==r["machrek_context"]
                and r["complete_recorder"]==r["complete_machrek_recorder"]=="yes" and r["debug_recorder"]==expected_debug,
                "Reader input coverage "+f)
    return {"in031_gate":{"pass":True,"units":len(units),"tests":len(checks),"nested_tests":len(nested),
            "verbatim_files_checked":len(verbatim),"reviewed":dict(Counter(t for _,t in diffs)),"unresolved":0,
            "reader_inputs_sha256":sha(OUT/"READER_INPUTS.tsv"),"structural_flags_reviewed":len(flags)},
            "propagation":verify_propagation(files),"carried_proposals":{"rows":count,"files":num_files,"register_sha256":h}}

def verify_credits(files):
    import credits
    root=RECORD/"attribution"
    info=load(root/"SUMMARY.json")
    require(not info["preliminary"] and info["residual_hits"]==info["unresolved_credit_settings"]==0,"Unresolved credit wording")
    documents={n:(ROOT/n).read_text(encoding="utf-8-sig") for n in ("README.md","README.en.md","CONTRIBUTING.md")}
    require(mp.TAG==credits.TAG and all(credits.AI in text for text in documents.values()) and
            all(credits.AR in documents[n] for n in ("README.md","CONTRIBUTING.md")) and
            all(mp.TAG in documents[n] for n in ("README.md","README.en.md")),"Missing Arabic credit or release tag")
    records=rows(root/"PRESERVED.tsv")
    require(len(records)==info["earlier_READMEs_identical"]==3,"Original README coverage")
    for r in records:
        require(files[r["file"]][1]==r["prepared_sha256"]==r["final_sha256"] and r["migration_sha256"]==r["reconstructed_sha256"],"Earlier README altered "+r["file"])
    current=rows(root/"CURRENT_SWEEP.tsv")
    require(len(current)==info["current_text_files"],"Current credit sweep count")
    for r in current:
        require(not int(r["final_in041_hits"]) and files[r["file"]][1]==r["scanned_sha256"],
                "Stale credit sweep for "+r["file"])
    return info

def verify_proofs(t,g):
    d=RECORD/"structure/qed"/t
    q=load(d/"QED.json")
    marks=rows(d/"QED.tsv")
    binding=rows(d/"QED_BINDINGS.tsv")
    require(g["pdf_sha256"]==q["pdf_sha256"] and g["source_pdf_sha256"]==q["compiled_pdf_sha256"]
            and q["equal_counts"] and not q["proof_page_flags"] and not q["other_pairs"]
            and len(binding)==len(marks)==q["located"]==q["numbered_proofs"]>0
            and q["horizontal_pair_screen"]=={"left":len(marks)},t+" proof ending count, placement or side")
    for a,b in zip(marks,binding,strict=True):
        require((a["page"],a["marker"])==(b["physical_end"],b["page_marker"]) and
                b["start_end_order"]=="within" and a["sha256"]==g["pdf_sha256"],t+" proof sequence mismatch")
    flags=[r for r in marks if r["decision"]!="left-clear"]
    notes=rows(d/"QED_REVIEW.tsv")
    for f,r in zip(flags,notes,strict=True):
        n,k=r["page"],r["marker"]
        require(r["observations"].strip() and r["verdict"]=="pass" and (n,k)==(f["page"],f["marker"]) and
                (d/"closeups"/f"page-{int(n):04d}-mark-{int(k):02d}.png").is_file(),
                f"{t} proof ending on page {n}, mark {k} needs inspection")
    return {**q,"magnified":len(notes),"right_qeds":0,"pass":True,"review_sha256":sha(d/"QED_REVIEW.tsv")}

def verify_design(t,g):
    d=RECORD/"structure"
    tag=d/"math_tags/after"
    tags=load(tag/(t+".json"))
    latin=load(d/"latin_order/after"/(t+".json"))
    refs=load(d/"align_refs/after"/(t+".json"))
    delim=load(d/"align_refs/after"/(t+"_delimiters.json"))
    edge=load(RECORD/"links/edges"/t/"EDGES.json")
    figures=load(RECORD/"links/figures/after"/t/"SUMMARY.json")
    photo=load(RECORD/"comparison"/(t+"_CREDITS.json"))
    compare=load(RECORD/"comparison"/(t+"_PAGINATION.json"))
    h=g["pdf_sha256"]
    require(h==tags["sha256"]==latin["pdf_sha256"]==refs["pdf_sha256"]==delim["pdf_sha256"]==
            edge["sha256"]==figures["sha256"]==photo["current"]==compare["replacement_pdf_sha256"],
            t+" design check hashes differ")
    require(not tags["outward_or_malformed"] and latin["status"]=="pass" and not latin["reverse"]
            and not refs["outward"] and not delim["outward_aligned_references"] and not delim["outward_tags"],
            t+" direction failure")
    views=rows(tag/(t+"-VIEWS.tsv"))
    require(views and all(r["pdf_sha256"]==h and r["image_sha256"]==sha(tag/r["image"]) and
            r["observations"].strip() and r["verdict"]=="pass" for r in views),t+" manual tag inspection")
    require(not edge["exception_details"] and not figures["other_near"] and not compare["changed_pages"]
            and photo["identical_text"] and photo["identical_pixels_144"] and photo["identical_rectangles_and_actions"],
            t+" figure, pagination or credit comparison")
    proof=rows(RECORD/("PROOFTREES_"+t+".tsv"))
    require(all(r["pdf_sha256"]==h and r["verdict"]=="pass" for r in proof),t+" tableau alignment")
    order_dir=d/"proof_order"
    order=load(order_dir/(t+".json"))
    prior=load(Path("cp/records/superseded/ar-tables/builds")/t/"GATES.json")
    old,new=order["before"],order["after"]
    prior_dir=Path('cp/records/superseded/ar-fcenter/impact')
    kinds=("PAGES","ARROWS","PREMISES","LINKED","ITEMS")
    reports={f"{t}_after_{kind}.tsv" for kind in kinds}
    impact={f"{t}_{k}.tsv" for k in kinds+("IMPACT","CONVERSIONS",)}|{t+".json"}
    control=load(prior_dir/(t+".json"))
    require(order["checkpoint_controls"]=={p:sha(prior_dir/p) for p in impact}
            and control["prior_sha256"]==old["sha256"] and control["prior"]=={k:v for k,v in old.items() if k!="sha256"}
            and order["intermediate"]==control["native"],t+" archived proof-order and conversion receipts")
    require(order["status"]=="pass" and order["target"]==t and order["pdf_sha256"]==new["sha256"]==h
            and old["sha256"]==prior["pdf_sha256"] and old["pages"]==new["pages"]==g["log_pages"]
            and set(order["files"])==reports and all(sha(order_dir/f)==order["files"][f] for f in reports)
            and old["arrows"]==new["arrows"] and old["rule_groups"]==new["rule_groups"]>0
            and new["linked_pairs"]==old["linked_pairs"]==old["reversed_pairs"]==7
            and old["sequent_reversals"]==(300 if t=="debug" else 431)
            and old["reversed_rules"]==18 and new["reversed_pairs"]==new["reversed_rules"]==new["sequent_reversals"]==0
            and new["numbered_rules"]==2 and new["misplaced_numbers"]==0
            and not new["flagged_pages"],t+" proof order or numbered implication verification failed")
    cv=load(order_dir/"conversions"/(t+".json"))
    cv_path=order_dir/"conversions"/(t+".tsv")
    cv_rows=rows(cv_path)
    native,=rows(Path("cp/records/superseded/ar-before-item1")/t/"PASS.tsv")
    require(cv["status"]=="pass" and cv["pdf_sha256"]==h and cv["before_sha256"]==native["sha256"]==control["native"]["sha256"]
            and cv["tsv_sha256"]==sha(cv_path) and cv["permutation"]==3 and cv["reduction"]==13
            and [r["case"] for r in cv_rows]==["permutation"]*3+["reduction"]*13
            and all(r["verdict"]=="pass" and float(r["source_right_origin_pt"])<float(r["shaft_x_pt"])<float(r["point_x_pt"])
                    for r in cv_rows),t+" order of conversion or reduction arrows failed")
    if g["overfull"]:
        width=rows(RECORD/("WIDTH_"+t+".tsv"))
        require(len(width)==g["overfull"] and all(r["pdf_sha256"]==h and r["result"]=="pass" and
                r["detail_sha256"]==sha(Path("run")/r["detail"]) for r in width),t+" subthreshold overruns")
    return {"tag_pairs":tags["tag_pairs"],"aligned_references":refs["inward"],"latin_runs":latin["latin_runs"],
            "tableau_checks":len(proof),"credit_entries":photo["credit_entries"],"arrows":new["arrows"],
            "rule_groups":new["rule_groups"],"linked_pairs":new["linked_pairs"],"conversion_arrows":len(cv_rows),"pass":True}

def verify_inputs(t,d,g,files):
    f=RECORD/"toolchain"
    binding=f/("INPUT_BINDING_"+t+".tsv")
    cert=load(f/("INPUT_SUMMARY_"+t+".json"))
    require(cert["pdf_sha256"]==g["pdf_sha256"] and cert["source_pdf_sha256"]==g["source_pdf_sha256"]
            and cert["input_ledger_sha256"]==sha(binding) and cert["original_log_sha256"]==g["original_log_sha256"]
            and cert["certificate_sha256"]==g["audit_sha256"] and cert["status_sha256"]==files["STATUS.tsv"][1]
            and cert["coverage_sha256"]==files["COVERAGE.json"][1] and cert["notation"]==g["profile"]
            and cert["inventory_sha256"]==sha(RECORD/"structure/current/INVENTORY.tsv"),t+" build input receipt")
    wanted={r["file"]:r["sha256"] for r in rows(OUT/"READER_INPUTS.tsv") if r[t+"_recorder"]=="yes"}
    observed={}
    for r in rows(binding):
        role,n,h=r["scope"],r["project_path_or_font"],r["sha256"]
        if role in ("build","locale") or (role=="engine-font" and n.startswith("fonts/")):
            require(files[n][1]==h,t+" source changed after build "+n)
            if role=="locale" and n.startswith("content/") and n.endswith(".tex"):
                observed[n]=h
        elif role in ("accepted","bibtex"):
            require(sha(Path("trees/en")/n)==h,t+" accepted input changed "+n)
    require(observed==wanted and len(wanted)==cert["recorder_units"]>0,t+" missing unit in recorder")
    fonts=rows(d/"FONTS.tsv")
    fontmap=f/("ENGINE_FONTS_"+t+".tsv")
    emitted={(r["path"],r["sha256"]) for r in rows(fontmap) if int(r["engine_output"])}
    require(fonts and sha(fontmap)==cert["engine_font_sha256"] and all(int(r["embedded_bytes"])>0 and
            (r["input_file"],r["input_sha256"]) in emitted for r in fonts),t+" unbound font")
    if t!="debug":
        coverage=load(d/"COVERAGE_AUDIT.json")
        events=d/Path(g["pdf"]).with_suffix(".coverage.csv")
        require(g["coverage"]==cert["included"]==cert["completed"]==len(observed)==722 and g["defIff"]
                and coverage["status"]=="PASS" and not any(coverage["errors"].values())
                and sha(events)==cert["events_sha256"] and sha(d/"COVERAGE_AUDIT.json")==cert["audit_sha256"],
                t+" full coverage, defIff or recorder")
    return {"recorder_units":len(wanted),"embedded_subsets":len(fonts),"input_ledger_sha256":sha(binding)}

def check_reader(t,files):
    native,_,d=pdfpaths(t)
    g=load(d/"GATES.json")
    saved=d/native.name
    h=sha(saved)
    pages=mp.pdf_pages(saved)
    require(g["target"]==t and g["pdf"]==native.name and g["pdf_sha256"]==h and g["automatic_gate"] is True
            and g["olp_links"] is True and g["profile"]==("machrek" if t=="complete_machrek" else "international")
            and g["pages"]==g["log_pages"]==pages>0,t+" automatic or profile gate")
    require(all(g[k]==0 for k in ("tex_errors","missing_character","undefined_ref","undefined_citation","duplicate_label",
            "over_2pt","notdef","raw_markers","empty_pages")) and 0<=g["max_pt"]<=2,t+" final counts")
    raw=load(d/"NATIVE.json")
    require(raw["sha256"]==g["source_pdf_sha256"] and raw["engine_log"]==g["original_log_sha256"] and
            raw["pages"]==pages and raw["job_status"] and all(s.endswith(" 0") for s in raw["job_status"])
            and sha(saved.with_suffix(".log"))==g["saved_log_sha256"],t+" native PDF or producing log")
    for p,key in ((native,"source_pdf_sha256"),(native.with_suffix(".log"),"original_log_sha256")):
        if p.exists():
            require(sha(p)==g[key],t+" raw build changed "+p.suffix)
    audit=saved.with_suffix(".olp-links.json.gz")
    require(sha(audit)==g["audit_sha256"],t+" link audit hash")
    with gzip.open(audit,"rt",encoding="utf8") as stream:
        links=json.load(stream)
    require(links["status"]=="pass" and links["final_pdf_sha256"]==h and links["source_pdf_sha256"]==raw["sha256"]
            and links["link_count"]==g["rectangles"] and links["all_glyphs_covered_and_foreign_ink_disjoint"]
            and links["both_complete_byte_inverses_verified"] and not links["unresolved"],t+" link audit")
    with saved.open("rb") as stream:
        for prefix in ("source","marked"):
            stream.seek(0)
            require(hashlib.sha256(stream.read(links[prefix+"_bytes"])).hexdigest()==links[prefix+"_pdf_sha256"],
                    t+" PDF prefix "+prefix)
    guard=load(d/"RENDER_GUARD.json")
    second=load(d/"SECOND_PARSE.json")
    require(guard["flagged_pages"]==guard["overflow_threshold_commands"]==0 and guard["pdf_sha256"]==h
            and guard["bound_inputs_sha256"]==sha(RECORD/"toolchain"/("INPUT_BINDING_"+t+".tsv"))
            and guard["pages_compared_at_108dpi"]==pages and guard["links"]==g["rectangles"] and
            second["matches_current_gate"] and second["original_log_sha256"]==g["original_log_sha256"],
            t+" geometry, overflow settings or second parse")
    bib=load(d/"BIBLIOGRAPHY.json")
    require(bib["pdf_sha256"]==h and bib["engine_log_sha256"]==raw["engine_log"]
            and not bib["missing_clicks"] and not bib["natbib_warnings"],t+" bibliography")
    offset=load(d/"MARGINS.json")
    require(offset["sha256"]==h and offset["flags"]==0 and offset["pages"]==pages and
            offset["spans"]==offset["left"]+offset["right"] and offset["boxes_sha256"]==sha(d/"MARGIN_BOXES.tsv")
            and offset["margins_sha256"]==sha(d/"MARGINS.tsv") and (t!="debug" or 0<offset["placements"]<=offset["spans"]),
            t+" margin placements")
    if (d/"OUTLINE.json").exists() or t!="debug":
        outline=load(d/"OUTLINE.json")
        require(outline["final_sha256"]==h and outline["changes_sha256"]==sha(d/"OUTLINE.tsv") and
                outline["all_existing_objects_identical_except_listed_titles"] and
                outline["unchanged_link_actions_and_108dpi_images"],t+" outline revision")
    review=OUT/f"PAGE_RECORDS_{t}.tsv"
    health=d/"PAGE_HEALTH.tsv"
    seen,scans=rows(review),rows(health)
    require(pages==len(seen)==len(scans)==len(links["pages"]),t+" missing page records")
    for i,(r,a,j) in enumerate(zip(seen,scans,links["pages"],strict=True),1):
        require(int(r["page"])==int(a["page"])==j["physical_page"]==i and not int(a["notdef"])
                and not int(a["raw_markers"]) and int(a["ink_pixels"])>0 and j["RGB_sha256"]==a["plain_rgb108_sha256"]
                and r["edition"]=="ar" and r["pdf"]==saved.name and r["pdf_sha256"]==h and
                r["image_sha256"]==a["image_sha256"]==sha(d/f"view/{i:04d}.png") and r["verdict"]=="pass"
                and r["observations"].strip(),f"{t} page {i} health or inspection")
    return {**g,**verify_inputs(t,d,g,files),"proof_endings":verify_proofs(t,g),"design":verify_design(t,g),
            "pages_reviewed":pages,"gate_sha256":sha(d/"GATES.json"),"health_sha256":sha(health),"review_sha256":sha(review)}

def preflight():
    require(__debug__,"The supplied packager uses assertions. Run with normal Python checks.")
    files,blobs,history,delta=verify_source()
    evidence=verify_evidence(files)
    from standalone_check import verify as verify_example
    evidence['standalone']={t:verify_example(t) for t in ('sets','basics')}
    readers={}
    for t in TARGETS:
        readers[t]=check_reader(t,files)
        print(t,readers[t]["pages_reviewed"],"reviewed pages",flush=True)
    variants=load(RECORD/"toolchain/variants/SUMMARY.json")
    require(variants["pdf_sha256"]=={k:readers[t]["pdf_sha256"] for k,t in PROFILES.items()} and
            variants["international"]["profile_glyphs"]==0<variants["machrek"]["profile_glyphs"],
            "Digit profile comparison")
    evidence.update(in041=verify_credits(files),layout_ar=verify_layout(files),variants=variants)
    return files,blobs,history,delta,evidence,readers

def message(readers):
    import credits
    total=sum(r["pages_reviewed"] for r in readers.values())
    return f"""Align the Modern Standard Arabic edition with Open Logic a699128f

Finish the common 26.12 layout for all 722 units. Preserve the
{mp.carried_counts()[0]} recorded corrections still under review. Fix RTL layout, references,
mathematical tags, diagrams and proof endings in the LuaLaTeX readers.
Separate historical downloads from the current sources and update the
translator and revision credits from the Arabic edition's own records.

The international reader has {readers['complete']['pages']} pages and the Machrek reader has
{readers['complete_machrek']['pages']} pages. The three builds have {total} recorded page reviews.
The chapter and section examples have seven further page reviews.
The release tag is {mp.TAG}.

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

def scan(paths,output):
    measure("asset gate "+output.name)
    p = subprocess.run([sys.executable,"-B",str(mp.GATE),*map(str,paths),"--out",str(output)])
    summary = load(output/"SUMMARY.json")
    require(p.returncode==0 and summary["result"]=="pass",f"Inspect {output}/HITS.tsv")
    return summary,rows(output/"ASSETS.tsv")

def reader_status(key,readers):
    cfg=mp.READERS[key]
    r=readers[PROFILES[key]]
    require(r["profile"]==key and r["pdf"]==cfg["output_name"] and sha(cfg["pdf"])==r["pdf_sha256"],
            "Reader identity "+key)
    # Map the linked-reader checks into the fields consumed by stage_pdfs.
    metrics=load(cfg["metrics"].parent/"NATIVE.json")
    result={k:metrics[k] for k in ("tex_errors","missing_glyphs","undefined_references",
        "undefined_citations","multiply_defined_labels","overfull_gt_2pt","overfull_max_pt",
        "unique_coverage_units","defIff_tag_set","notation_profile","pages")}
    result.update(exit_code=0,sha256=r["pdf_sha256"],bytes=cfg["pdf"].stat().st_size,
                  right_qeds=r["proof_endings"]["right_qeds"],zenodo_gate_pass=True)
    return {"key":key,"source":cfg["pdf"].name,"output_name":cfg["output_name"],"final":True,
            "problems":[],"metrics":result,"visual_records_rows":r["pages_reviewed"]}

def stage():
    import credits
    import hub_ar
    import release_ar
    measure("prerequisites")
    files,blobs,history,delta,evidence,readers=preflight()
    free=measure("precommit checks")
    require(free>sum(n for n,_ in files.values()) + sum(p.stat().st_size for p in mp.HUB.rglob("*") if p.is_file())
            + 256*1024**2,"Insufficient space for local archive and simulated catalogue")
    require(set(mp.READERS)==PROFILES.keys(),"Unexpected reader profiles")
    bound={}
    for t in TARGETS:
        d=OUT/"builds"/t
        bound[t]=d/readers[t]["pdf"]
        cfg=mp.DEBUG if t=="debug" else mp.READERS[readers[t]["profile"]]
        cfg.update(pdf=bound[t],metrics=d/"GATES.json",records=OUT/f"PAGE_RECORDS_{t}.tsv")
    for t,r in evidence['standalone'].items():
        bound[t]=OUT/'builds'/t/r['pdf']
    msg=message(readers)
    save(OUT/"COMMIT_MESSAGE.txt",msg)
    save(OUT/"RELEASE_TAG.txt",mp.TAG+"\n")
    extras=[*bound.values(),OUT/"COMMIT_MESSAGE.txt",OUT/"RELEASE_TAG.txt"]
    before,checks=scan([ROOT,*extras],RECORD/"precommit")
    expected={**files,**{p.name:(p.stat().st_size,sha(p)) for p in extras}}
    inspected={r["member"]:(int(r["bytes"]),r["sha256"]) for r in checks}
    require(inspected==expected and len(inspected)==len(checks)==len(files)+len(extras) and
            all(r["result"]=="pass" for r in checks),"Precommit scan differs from approved files")
    mp.pdf_status=lambda key:reader_status(key,readers)
    ASSETS.mkdir(parents=True,exist_ok=True)
    pdfs,final=mp.stage_pdfs(placeholder=False)
    require(final and all(pdfs[k]["staged"] and not pdfs[k]["placeholder"] and
            pdfs[k]["pages"]==readers[t]["pages"] and pdfs[k]["sha256"]==readers[t]["pdf_sha256"]
            for k,t in PROFILES.items()),"Staged reader differs from approved PDF")
    measure("Git commit and git archive")
    commit,sync=commit_local(blobs,history,msg)
    archive=mp.build_zip(commit)
    verify_zip(commit,files)
    sums=mp.write_sums(pdfs,archive)
    listed=[mp.INTL_NAME,mp.MACH_NAME,mp.ZIP_NAME]
    require((ASSETS/mp.SUMS_NAME).read_bytes()==sums.encode() and
            sums=="".join(f"{sha(ASSETS/n)}  {n}\n" for n in listed),"SHA256SUMS bytes or order")
    release=release_ar.notes(pdfs,archive,readers,commit,mp.in031_sentences(mp.carried_counts()[0]),evidence["standalone"])
    require(all(k in release for k in (credits.AR,credits.AI,mp.TAG,*listed,mp.SUMS_NAME,*mp.in031_sentences(mp.carried_counts()[0]))),
            "Missing role-specific credits, tag or filenames in release notes")
    require(not credits.badlines(release) and not credits.badlines(msg),"Stale credit wording in release or commit")
    save(OUT/"RELEASE_NOTES.md",release)
    offered=[ASSETS/n for n in [*listed,mp.SUMS_NAME]]
    require(set(ASSETS.iterdir())==set(offered),"Unexpected staged file")
    gate,inspected=scan([*offered,OUT/"RELEASE_NOTES.md"],OUT/"asset_gate")
    require(len(inspected)==5 and all(r["result"]=="pass" and r["sha256"]==sha(p) and r["member"]==p.name and
            int(r["bytes"])==p.stat().st_size for r,p in zip(inspected,[*offered,OUT/"RELEASE_NOTES.md"],strict=True)),
            "Staged asset and release note gate records")
    assets=[{"name":r["member"],"bytes":int(r["bytes"]),"sha256":r["sha256"],"asset_gate":r["result"]}
            for r in inspected]
    measure("shared Arabic hub preview")
    hub=hub_ar.preview(commit,pdfs,archive)
    require(hub["simulated"]["pass"] and hub["pass"] and (OUT/"hub/HUB.patch").stat().st_size,
            "Local shared Arabic hub preview")
    receipt=load(OUT/"hub/readback_preview.json")
    require([{k:r[k] for k in ("name","bytes","sha256")} for r in receipt["files"]]==[
            {k:r[k] for k in ("name","bytes","sha256")} for r in assets[:4]],"Hub receipt disagrees with staged files")
    retired=[r["path"] for r in delta if r["change"]=="deleted" and r["path"].lower().endswith((".pdf",".zip"))]
    summary={"tag":mp.TAG,"base_commit":BASE,"upstream":ENGLISH,**sync,"tracked_files":len(files),
        "file_list_sha256":sha(OUT/"FILE_LIST.tsv"),"repo_delta_sha256":sha(OUT/"REPO_DELTA.tsv"),
        "delta_entries":len(delta),"retired_legacy_files":retired,
        "removed_blocking_legacy_files":sorted(set(retired)&set(mp.BLOCKING_LEGACY_FILES)),
        "stage_adapter_sha256":sha(Path(__file__)),"supplied_packager_sha256":sha(SOURCE),
        "supplied_functions":["carried_counts","stage_pdfs","build_zip","write_sums","commit_domains"],
        "stage_scope":"Local stage on the verified working snapshot, including its inherited unpublished changes. "
            "The two independently replayed layouts and current Arabic credit census replace the Windows checkout refresh. "
            "Linked-reader gates and observations replace the supplied PDF locators. The diagnostic PDF remains build evidence.",
        "readers":readers,**evidence,"precommit_scan":before,"asset_gate":gate,"pdfs":pdfs,"zip":archive,
        "assets":assets[:4],"release_notes":assets[4],"hub":hub,
        "local_only":True,"pdfs_final":final,"gates_green":True,"final":True,
        "publication":{"status":"NOT RUN","reason":"Offline package only. No remote tag check, push, upload, anonymous readback or deployed-site validation."},
        "staged_utc":datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")}
    save(OUT/"DRYRUN_SUMMARY.json",json.dumps(summary,ensure_ascii=False,indent=2)+"\n")
    print("Modern Standard Arabic stage complete",commit,mp.TAG,flush=True)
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
