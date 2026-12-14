# SPDX-License-Identifier: MIT
"""Bind the Pashto implication tests, superseded clicks and current reader receipts.

Use claims(add, manual) in checks.py. Running this module directly checks the
same files and prints the local results without updating the ledger.
"""
from collections import Counter
from contextlib import ExitStack
from pathlib import Path
import hashlib
import json
import fitz
from edits import R, D, EN, root, read, digest
from arrow_check import PAIRS, PATCH, SECTIONS, clicks, destinations

OLD = R/"records/superseded/ps-pairs"
PROBE = R/"records/superseded/ps-arrows"
LIVE = R/"releases/ps"
BOOKS = ("complete","debug")
DRIVERS = {f"open-logic-{t}.tex" for t in BOOKS}
PAGES = {"complete":(706,724), "debug":(678,694)}
MODES = ("ctrl","babel","driver")

def load(path):
    return json.loads(path.read_text(encoding="utf-8"))

def rel(path):
    return path.resolve().relative_to(R.resolve()).as_posix()

def check(ok, why):
    if not ok:
        raise ValueError(why)

def number_map():
    return {k:str(i) for _,keys in SECTIONS for i,k in enumerate(keys,1)}

def driver_scope(add):
    def files(base):
        rows = read(base/"FILE_LIST.tsv")
        result = {r["path"]:(int(r["bytes"]),r["sha256"]) for r in rows}
        check(len(rows) == len(result), "Duplicate Pashto manifest path")
        return result
    previous, current = files(OLD), files(LIVE)
    check(previous.keys() == current.keys() and {n for n in previous if previous[n] != current[n]} == DRIVERS,
          "The Pashto direction correction must affect just the two book drivers")
    fragment = PATCH.read_bytes()
    key = rb"\begin{document}"
    for t in BOOKS:
        name = f"open-logic-{t}.tex"
        saved, now = OLD/"repo"/name, root/name
        original = saved.read_bytes()
        check((len(original),digest(saved)) == previous[name] and original.count(key) == 1 and fragment not in original,
              "Prior driver " + t)
        check(now.read_bytes() == original.replace(key,fragment+key)
              and (now.stat().st_size,digest(now)) == current[name] and digest(LIVE/"repo"/name) == current[name][1],
              "Exact Pashto driver insertion " + t)
        add("arrow-driver-"+t, "book driver insertion", name, "pass",
            f"{rel(saved)} {previous[name][1]}, {rel(PATCH)} {digest(PATCH)} and releases/ps/repo/{name} {current[name][1]}",
            f"Replaying the {len(fragment)}-byte direction fragment at the single document opening in the backed-up "
            f"{t} driver reproduces all {current[name][0]} bytes. The prior file had {len(original)} bytes.")
    add("arrow-scope", "dependency impact", "Pashto repository", "pass",
        f"{rel(OLD)}/FILE_LIST.tsv and releases/ps/FILE_LIST.tsv {digest(LIVE/'FILE_LIST.tsv')}",
        f"Comparing {len(current)} paths leaves exactly the complete and diagnostic drivers changed. "
        "The shared page layout, the translated passages and both standalone entry points retain their earlier digests.")
    for t in ("sets","basics"):
        manifest = D/f"toolchain/INPUT_BINDING_{t}.tsv"
        inputs = read(manifest)
        book = LIVE/"builds"/t
        gate = load(book/"GATES.json")
        guard = load(book/"RENDER_GUARD.json")
        check(guard["bound_inputs_sha256"] == digest(manifest) and gate["automatic_gate"] and gate["olp_links"]
              and guard["pdf_sha256"] == gate["pdf_sha256"] == digest(book/gate["pdf"])
              and guard["pages_compared_at_108dpi"] == gate["pages"] and not guard["flagged_pages"],
              "Standalone recorder link " + t)
        counts = Counter(r["scope"] for r in inputs)
        check(set(counts) == {"locale","accepted","revision"} and counts["revision"] == 1
              and guard["project_files_inspected"] == counts["locale"] + counts["accepted"], "Unexpected inputs " + t)
        for r in inputs:
            n, h = r["project_path_or_font"], r["sha256"]
            if r["scope"] == "locale":
                check(n not in DRIVERS and previous[n][1] == current[n][1] == h == digest(root/n),
                      "Standalone uses a changed input " + n)
            elif r["scope"] == "accepted":
                check(digest(EN/n) == h, "Standalone English input " + n)
            else:
                f = Path("psbuilds")/t/"locale/ps"/n
                check(f.name == "gitHeadInfo.gin" and (not f.is_file() or digest(f) == h), "Standalone revision marker")
        add("arrow-independent-"+t, "standalone dependencies", t, "pass",
            f"{rel(manifest)} {digest(manifest)} and {rel(book)}/RENDER_GUARD.json {gate['pdf_sha256']}",
            f"The {gate['pages']}-page {t} reader uses {counts['locale']} localized files and "
            f"{counts['accepted']} accepted English files. Rechecking those hashes and the recorder confirms that "
            "neither book driver participates. The separate revision marker belongs to this standalone job.")

def pair_order(group, ok, target):
    numbers = number_map()
    check([(r["expected_left"],r["expected_right"]) for r in group] == PAIRS, "Incorrect pairs " + target)
    anchors = {}
    for r,(left,right) in zip(group,PAIRS,strict=True):
        check(r["verdict"] == ("pass" if ok else "fail") and
              float(r["left_numeral_x_pt"]) < float(r["arrow_x_pt"]) < float(r["right_numeral_x_pt"]),
              "Implication geometry " + target)
        for side, name in zip(("left","right"),(left,right) if ok else (right,left),strict=True):
            check(r[side+"_paint"] == "("+numbers[name]+")", "Numeral or brackets " + target)
            address = (r[side+"_anchor"],r[side+"_page"])
            check(anchors.setdefault(name,address) == address, "Inconsistent destinations " + target)
    check(len(anchors) == len({k for k,n in anchors.values()}) == 7, "Seven separate item anchors " + target)
    return anchors

def confirm_pdf(pdf, aux, report, ok):
    check(__debug__, "The geometric tests require normal Python checks")
    actual = clicks(pdf,aux.read_text(encoding="utf8"),strict=ok)
    for measured, saved in zip(actual,report,strict=True):
        check(all(str(v) == saved[k] for k,v in measured.items()), "Glyph or annotation mismatch in " + pdf.name)
    anchors = pair_order(report,ok,pdf.name)
    check(all(anchors[k][0] == a for k,(n,a) in destinations(aux.read_text(encoding="utf8")).items()),
          "Reference binding in " + pdf.name)
    return anchors

def check_probe_link(doc, r):
    page = doc[int(r["page"])-1]
    y, x = float(r["baseline_pt"]), float(r["arrow_x_pt"])
    links = page.get_links()
    letters = [(ord_,X,Y,box[2]) for span in page.get_texttrace() for ord_,_,(X,Y),box in span["chars"]
               if abs(y-Y)<.25 and abs(x-X)<35]
    end, = [e for u,X,Y,e in letters if u==0x21D2 and abs(X-x)<.002]
    check(not any(a["from"].contains(fitz.Point((x+end)/2,y-2)) for a in links), "Covered arrow in probe")
    for side in ("left","right"):
        ids = set(map(int,r[side+"_xrefs"].split(",")))
        areas = [l for l in links if l["xref"] in ids]
        check(len(areas)==len(ids)>0 and all(l["nameddest"] == r[side+"_anchor"] and
              l["page"]+1 == int(r[side+"_page"]) for l in areas), "Probe link action")
        text = sorted((X,chr(u)) for u,X,Y,e in letters
                      if any(z["from"].contains(fitz.Point((X+e)/2,Y-2)) for z in areas))
        check("".join(c for X,c in text) == r[side+"_paint"] and abs(text[1][0]-float(r[side+"_numeral_x_pt"]))<.002,
              "Probe glyphs under the affected link")

def trials(add):
    records = read(PROBE/"PROBES.tsv")
    summary = read(PROBE/"PAGINATION.tsv")
    raw = read(PROBE/"CLICKS.tsv")
    check(len(records)==6 and len(raw)==42 and len(summary)==6, "Probe receipts incomplete")
    for t in BOOKS:
        tests = {r["mode"]:r for r in records if r["target"] == t}
        check(set(tests)==set(MODES), "Probe variants for " + t)
        notes = [r for r in summary if r["target"] == t]
        with ExitStack() as stack:
            docs = {}
            for mode in MODES:
                r = tests[mode]
                pdf = PROBE/r["pdf"]
                h = digest(pdf)
                doc = docs[mode] = stack.enter_context(fitz.open(pdf))
                check(h == r["pdf_sha256"] and len(doc) == int(r["pages"]) == len(notes), "Trial PDF hash or pages")
                group = [z for z in raw if z["pdf_sha256"] == h and z["pdf"] == pdf.name]
                ok = mode != "ctrl"
                anchors = pair_order(group,ok,pdf.name)
                if not ok:
                    reference = anchors
                check(anchors==reference and int(r["pairs_correct"]) == (7 if ok else 0), "Trial item checks")
                for row in group:
                    check_probe_link(doc,row)
            check(tests["ctrl"]["driver_sha256"] == tests["babel"]["driver_sha256"] != tests["driver"]["driver_sha256"]
                  and tests["babel"]["style_sha256"] != tests["ctrl"]["style_sha256"] == tests["driver"]["style_sha256"]
                  == digest(root/"open-logic-page-layout.sty") and tests["driver"]["aux_sha256"]==tests["babel"]["aux_sha256"],
                  "Scope of the Pashto probes")
            for i,z in enumerate(notes,1):
                check(int(z["page"])==i and z["driver_rgb108"] == z["style_rgb108"], "Probe page match")
                for mode,field in (("ctrl","control"),("babel","style"),("driver","driver")):
                    page = docs[mode][i-1]
                    check(hashlib.sha256(page.get_pixmap(dpi=108).samples).hexdigest() == z[field+"_rgb108"],
                          f"Probe raster {t} {mode} {i}")
                    glyphs = [(u,s["font"],round(s["size"],3),pos[1]) for s in page.get_texttrace()
                              for u,_,pos,_ in s["chars"]]
                    check(len(glyphs) == int(z["glyphs"]), "Probe glyph total")
                    if mode=="ctrl":
                        prior=glyphs
                    else:
                        shift = max(abs(a[3]-b[3]) for a,b in zip(prior,glyphs,strict=True))
                        check(Counter(v[:3] for v in glyphs) == Counter(v[:3] for v in prior) and shift<.002
                              and (mode!="driver" or shift==float(z["max_baseline_shift_pt"])), "Glyph or baseline change")
        count = sum(int(q["glyphs"]) for q in notes)
        peak = max(float(q["max_baseline_shift_pt"]) for q in notes)
        reasons = {
            "ctrl":f"The {t} control on {len(notes)} pages puts all five ordinal premises and both Hartogs premises "
                   "on the right. Their numbers remain clickable and open the appropriate items.",
            "babel":f"The shared-style test for {t} restores the seven pairs. Each of the fourteen references covers "
                    "the two parentheses and its numeral. The arrows remain outside those links.",
            "driver":f"The {t} driver gives the same 108 dpi page images as the shared-style test. It retains the "
                     f"control inventory of {count} glyphs with a maximum baseline shift of {peak:.6f} PDF points."}
        for mode,r in tests.items():
            add("arrow-probe-"+t+"-"+mode, "isolated implication test", r["pdf"], "fail" if mode=="ctrl" else "pass",
                f"{rel(PROBE)}/PROBES.tsv, CLICKS.tsv and PAGINATION.tsv {r['pdf_sha256']}", reasons[mode])

def books(add):
    earlier = read(PROBE/"PRIOR_READER_CLICKS.tsv")
    check(len(earlier)==14, "Old reader link count")
    for t in BOOKS:
        before = OLD/"builds"/t
        older = load(before/"GATES.json")
        pdf = before/older["pdf"]
        oldaux = D/"arrow_input"/t/pdf.with_suffix(".aux").name
        oldrows = [r for r in earlier if r["profile"]==t]
        oldhash,auxhash = digest(pdf),digest(oldaux)
        check(older["pdf_sha256"] == oldhash and all(r["pdf"]==pdf.name and r["pdf_sha256"]==oldhash
              and r["aux_sha256"]==auxhash for r in oldrows), "Prior reader identity " + t)
        oldanchors = confirm_pdf(pdf,oldaux,oldrows,False)
        p,q = PAGES[t]
        check([int(r["page"]) for r in oldrows] == [p]*5+[q]*2, "Earlier implication pages")
        add("arrow-prior-"+t, "superseded numbered implications", f"{t} pp. {p} and {q}", "fail",
            f"{rel(PROBE)}/PRIOR_READER_CLICKS.tsv {oldhash} and {rel(oldaux)} {auxhash}",
            f"The earlier {t} puts the five ordinal steps on page {p} and both Hartogs steps on page {q} "
            "in backward implication order. All seven item anchors still agree with the earlier auxiliary file.")
        d = LIVE/"builds"/t
        f = d/"ITEM_ARROWS.tsv"
        if not f.is_file():
            continue
        data = read(f)
        g = load(d/"GATES.json")
        out = d/g["pdf"]
        actual = Path("psreaders")/t/"locale/ps"/out.name
        aux = actual.with_suffix(".aux")
        driver = root/f"open-logic-{t}.tex"
        driverhash = digest(driver)
        check(digest(out) == g["pdf_sha256"] and g["automatic_gate"] and g["olp_links"] and
              g["saved_log_sha256"] == digest(out.with_suffix(".log")), "Current reader gate")
        check(len(data) == 7 and all(r["profile"]==t and r["pdf_sha256"]==g["pdf_sha256"] and
              r["xdv_sha256"]==g["xdv_sha256"] and r["log_sha256"]==g["original_log_sha256"] and
              r["driver_sha256"]==driverhash for r in data), "Item-arrow receipt " + t)
        if aux.exists():
            auxhash=digest(aux)
            check(all(r["aux_sha256"]==auxhash for r in data), "Current auxiliary file " + t)
        else:
            check(len({r["aux_sha256"] for r in data})==1, "Auxiliary receipt consistency")
            aux = oldaux
        anchors = confirm_pdf(out,aux,data,True)
        check(anchors==oldanchors, "Changed item destinations in " + t)
        places = ", ".join(str(n) for n in sorted({int(r["page"]) for r in data}))
        add("arrow-final-"+t, "restored proof order and destinations", f"{t} pp. {places}", "pass",
            f"{rel(f)} {digest(f)} and {rel(d)}/GATES.json {g['pdf_sha256']}",
            f"On {t} pages {places}, all seven premise numbers now precede their arrows. Fourteen parenthesized "
            "links retain their original item anchors and target pages. Each arrow center is clear of the links.")

def claims(add, manual):
    driver_scope(add)
    trials(add)
    books(add)

if __name__ == "__main__":
    keys, reasons = set(), set()
    def show(k, kind, title, status, evidence, why, *_):
        check(k not in keys and why not in reasons and why and evidence, "Missing or duplicate result")
        keys.add(k)
        reasons.add(why)
        print(k,status)
    claims(show, "targeted proof check")
