# SPDX-License-Identifier: MIT
"""Check Modern Standard Arabic credits using this edition's own release history."""
from pathlib import Path
import argparse, csv, hashlib, json, re, unicodedata

BASE = Path("trees/ar")
WORK = Path("work/locale/ar")
D = Path("run/records/ar")
OUT = D / "attribution"
import datetime
SOURCE_TAG = "ar-olp-0722-a699128f-20261211"
TAG = SOURCE_TAG[:-8]+datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%d")
EPUB_TAG = "ar-openlogic-epubs-classical-20261201"
REPO = "https://github.com/KokunoYumeto/OpenLogic-ar"
ONE = "GPT-5.6 Sol in OpenAI Codex at reasoning effort ultra"
TWO = "GPT-6 Sol in OpenAI Codex at reasoning effort ultra"
THREE = "GPT-6.1 Sol in OpenAI Codex at reasoning effort ultra"
PRO = "GPT-6 Astra (ChatGPT Pro mode)"
GEM = "Gemini 4 Neon (Google) at extra high effort"
OP = "Claude Opus 5.5 (Anthropic) at effort max"
AI = (
    f"The Open Logic Project contributors wrote the English text. {ONE} translated the original text into Modern Standard Arabic. "
    f"{TWO} documented translation choices, indexed them and completed the earlier EPUB. "
    f"{THREE} compared the texts again, corrected two passages on quantifier rules, rebuilt both standard Arabic readers and checked the corresponding EPUB corrections. "
    f"{PRO} translated the November 2026 English changes and later prepared the layout migration and documentation. "
    f"{OP} integrated, built and checked the November update. "
    f"{GEM} prepared the initial update to a699128f, LuaLaTeX typesetting fixes and packaging tools. "
    f"{PRO} checked the translation against the accepted English text, restored divergent passages and prepared this release. "
    "This is an AI translation. No independent human or native-speaker review is claimed."
)
AR = (
    f"ألّف المساهمون في مشروع المنطق المفتوح النص الإنجليزي، وترجمه إلى العربية الفصحى المعاصرة {ONE}. "
    f"ووثّق {TWO} اختيارات الترجمة وفهرسها وأتمّ كتاب EPUB السابق. "
    f"وأعاد {THREE} مقابلة النصين، وصحّح موضعين في قواعد المكمّمات، وأعاد بناء النسختين المعياريتين، وتحقّق من التصحيحين في كتب EPUB. "
    f"وترجم {PRO} تغييرات النص الإنجليزي في نوفمبر 2026، ثم أعدّ الانتقال إلى البنية الجديدة ووثّقها. "
    f"وتولّى {OP} دمج تحديث نوفمبر وبناء النسختين والتحقّق منهما. "
    f"وأعدّ {GEM} التحديث الأوّلي إلى a699128f وإصلاحات التنضيد بنظام LuaLaTeX وأدوات إعداد حزمة الإصدار. "
    f"وقابل {PRO} الترجمة بالنص الإنجليزي المعتمد، وأعاد المواضع التي خالفته إلى ما يوافقه، وأعدّ هذا الإصدار. "
    "هذه ترجمة بالذكاء الاصطناعي، ولا ندّعي أنّها خضعت لمراجعة بشرية مستقلّة أو لمراجعة مستقلّة من ناطق بالعربية لغةً أمًّا."
)

# Only these top-level files may be updated. All source and prior release records stay intact.
REASONS = {
    "README.md": "Identify the Modern Standard text on main in Arabic and English, credit the original translator separately from later contributors and replace the obsolete list of proposed changes with the accepted source status.",
    "README.en.md": "Explain both mathematical digit profiles, correct the English translation and revision credits from the saved Arabic release record and link the historical instructions without claiming their older hashes apply today.",
    "CONTRIBUTING.md": "Give contributors the same bilingual credit history as the readers, name the revision to check out and show the Machrek target alongside the international and diagnostic commands.",
    "EDITIONS.tsv": "Label each Arabic asset by its edition and notation and tie the three older EPUB filenames to their own December release tag.",
    "CITATION.cff": "Retain the project as author, distinguish the Modern Standard edition from the heritage branch and replace the September citation with the prepared version without assigning a publication date."
}
AR_FIRST = (
    "يضمّ فرع `main` الطبعة العربية الفصحى المعاصرة، وللطبعة العربية التراثية فرع مستقلّ اسمه `ar-classical`. "
    "في النسختين المعياريتين نصّ واحد، وتُكتب الأرقام في الصيغ الرياضية بالترميز الدولي (0–9) أو بترميز المشرق (٠–٩). "
    "توافق الوحدات الـ722 جميعها النص الإنجليزي المعتمد في المراجعة `a699128f`، وترد التصحيحات المقترحة التي أبقيناها ريثما ينتهي النظر فيها في ملفّ `PROPOSED_CORRECTIONS_CARRIED.tsv`."
)
EN_FIRST = (
    "The `main` branch holds the Modern Standard Arabic edition. The Classical Arabic edition has its own branch, `ar-classical`. "
    "Both Modern Standard readers contain the same text. The international reader uses 0–9 in mathematical formulas and the Machrek reader uses ٠–٩. "
    "All 722 units follow the accepted English text at `a699128f`. See `PROPOSED_CORRECTIONS_CARRIED.tsv` for the proposed corrections retained during upstream review."
)
BUILD_AR = (
    "استخدم المراجعة `a699128f` من مشروع OpenLogic وضع هذا المستودع في `OpenLogic/locale/ar`. "
    "شغّل الأوامر الثلاثة الأولى من ذلك المجلّد لبناء نسختي القراءة ونسخة التنقيح. وتبيّن الأوامر الباقية كيفية بناء فصل المجموعات وقسمه الأوّل على حدة. "
    "للتصحيح أرسل طلب دمج يعدّل الملف المعنيّ في `content/`. ولتعديل مصطلح راجع `TERMS.tsv` ثم افتح مسألة توضح فيها المصطلح والترجمة المقترحة."
)
BUILD_EN = (
    "Check out upstream OpenLogic at `a699128f` and place this repository in `OpenLogic/locale/ar`. "
    "Use TeX Live with LuaLaTeX, BibTeX and latexmk, and Python 3.11 or later for the coverage check. Keep the supplied fonts in `fonts/`. "
    "Run the first three commands in `locale/ar` for the two readers and the diagnostic PDF. The remaining commands illustrate separate chapter and section builds."
)
def sha(b):
    return hashlib.sha256(b).hexdigest()

def table(p, header, rows):
    with p.open("w",encoding="utf-8",newline="") as f:
        w=csv.writer(f,delimiter="\t",lineterminator="\n")
        w.writerow(header.split())
        w.writerows(rows)

def guide(name):
    text=(BASE/name).read_text(encoding="utf8").replace(SOURCE_TAG,TAG)
    intro_ar=name!="README.en.md"
    result=[]
    if name=="CONTRIBUTING.md":
        result.append("# المساهمة في الطبعة العربية / Contributing to Modern Standard Arabic\n")
    for s in text.splitlines():
        if s=="# Open Logic — العربية":
            s="# Open Logic — العربية الفصحى المعاصرة"
        elif s=="## البناء والتصحيح":
            s=AR_FIRST+"\n\n"+AR+"\n\n"+s
        elif s.startswith("هذه الطبعة العربية المعيارية مترجمة"):
            assert "955" in s
            continue
        elif s.startswith("استنسخ هذا المستودع"):
            s=BUILD_AR
        elif s=="# Open Logic — Modern Standard Arabic":
            if intro_ar:
                s="## Modern Standard Arabic"
            s+="\n\n"+EN_FIRST
        elif s.startswith("Clone upstream OpenLogic,"):
            s=BUILD_EN
        elif s=="latexmk open-logic-complete":
            s+="\nlatexmk open-logic-complete-machrek"
        elif s.startswith("Send a pull request changing"):
            assert "955" in s
            s=s.split(" This release is synchronized")[0]
        elif s.startswith("The original credits and licenses remain"):
            s=AI
        elif s.startswith("The supplied release instructions and credits"):
            s="The earlier release instructions and credits are preserved in the [Arabic release record](edition/README.original.md)."
        elif s=="- [README.md](edition/README.original.md)":
            continue
        elif s.startswith("The commands above use the current common layout."):
            s="The commands above use the current layout. The saved READMEs describe earlier builds."
        elif "[Exact migration record]" in s:
            s=s.replace("[Exact migration record]","[Historical migration record]")
        elif s=="[Published editions](EDITIONS.tsv)":
            s="[Arabic editions and release files](EDITIONS.tsv)"
        elif s.startswith("[Earlier migrated README,"):
            s="[Earlier Arabic instructions](edition/README.before-instruction-migration.md) · [Earlier English instructions](edition/README.en.before-instruction-migration.md)"
        elif s=="New documentation: CC BY 4.0.":
            s="New documentation is licensed under CC BY 4.0."
        elif s.startswith("The source filenames stay unchanged."):
            s="The root `latexmkrc` adds `-ar` to the output filenames shown above. The diagnostic PDF is for local checks."
        elif s.startswith("## ") and "Current release:" in s:
            assert TAG in s
            s=("## ملفات الإصدار / Release files" if intro_ar else "## Release files")+"\n\n`"+TAG+"`"
        result.append(s)
    out=re.sub(r"\n{3,}","\n\n","\n".join(result)).rstrip()+"\n"
    assert out.count(AR)==int(intro_ar) and out.count(AI)==1
    assert out.count(EN_FIRST)==1 and out.count(AR_FIRST)==int(intro_ar)
    assert out.count("\nlatexmk open-logic-complete-machrek\n")==1+int(intro_ar)
    assert "955" not in out and "BUILD.md" not in out
    return out.encode()

def current():
    edits={f:guide(f) for f in REASONS if f.endswith(".md")}
    rows=(BASE/"EDITIONS.tsv").read_text().replace(SOURCE_TAG,TAG).splitlines()
    assert len(rows)==7
    rows[0]=rows[0].replace("newest_release","release_tag").replace("\turl","\tasset_link")
    descriptions=[
        "الفصحى المعاصرة بالأرقام الدولية","الفصحى المعاصرة بأرقام المشرق","مصادر الفصحى المعاصرة بالترميزين",
        "الفصحى المعاصرة بالأرقام الدولية","الفصحى المعاصرة بأرقام المشرق","العربية التراثية"
    ]
    for i, desc in enumerate(descriptions,1):
        v=rows[i].split("\t")
        assert v[0]=="ar" and v[3]==REPO and v[4]==TAG
        v[1]=desc
        if v[5]=="EPUB":
            v[4]=EPUB_TAG
        assert v[7]==REPO+"/releases/download/"+v[4]+"/"+v[6]
        rows[i]="\t".join(v)
    edits["EDITIONS.tsv"]=("\n".join(rows)+"\n").encode()
    lines=(BASE/"CITATION.cff").read_text().splitlines()
    fields={
        "title":"نص المنطق المفتوح بالعربية الفصحى المعاصرة بالترميزين الدولي والمشرقي / Open Logic Text in Modern Standard Arabic with international and Machrek notation",
        "version":TAG,
        "abstract":"يضمّ كلّ من القارئين الوحدات الـ722 كاملة بالعربية الفصحى المعاصرة وفق المراجعة الإنجليزية a699128f. ويختلف القارئان في رسم الأرقام داخل الصيغ الرياضية. / Each reader contains all 722 Modern Standard Arabic units aligned with the English revision a699128f. The two readers use different digit shapes in mathematical formulas."
    }
    output=[]
    for s in lines:
        key=s.split(":",1)[0]
        if key=="url":
            assert s.startswith('url: "'+REPO)
            continue
        if key=="date-released":
            assert s.endswith("2026-09-03")
            continue
        if key in fields:
            s=key+": "+json.dumps(fields.pop(key),ensure_ascii=False)
        output.append(s)
    assert not fields and '  - name: "Open Logic Project"' in output
    edits["CITATION.cff"]=("\n".join(output)+"\n").encode()
    assert set(edits)==set(REASONS)
    return edits

def preserved():
    """Keep incoming snapshots. Test transformations using only in-memory bytes and hashes."""
    import ast
    m=json.loads((BASE/"README_MIGRATION.json").read_text())
    assert (BASE/"README_MIGRATION.json").read_bytes()==(WORK/"README_MIGRATION.json").read_bytes()
    with (D/"MIGRATION.tsv").open(newline="") as f:
        positions={r["destination"]:r for r in csv.DictReader(f,delimiter="\t")}
    oldscript=Path("inputs/ar/clean_ar_zenodo_and_docs.py")
    source=oldscript.read_text(encoding="utf-8-sig").splitlines()
    def extracted(num):
        expr=ast.parse(source[num-1].strip()).body[0].value
        assert expr.func.attr=="replace" and len(expr.args)==2
        return tuple(ast.literal_eval(a).encode() for a in expr.args)
    rows=[]
    for meta in m["originals"]+m["prior_delivered"]:
        name=meta["path"]
        position=positions[name]
        staged=(BASE/position["staged"]).read_bytes()
        active=(WORK/name).read_bytes()
        assert staged and sha(staged)==position["input_sha256"]
        assert active==(Path("inputs/ar/layout/ar/files")/name).read_bytes()
        assert sha(active)==position["prepared_sha256"]
        if ".en." in name:
            n=258
            before,after=extracted(n)
            assert active.count(after)==1
            reconstructed=active.replace(after,before)
            detail="Invert the earlier mode spelling in the English credit line in memory."
        else:
            n=257
            before,after=extracted(n)
            assert active.count(after)==1
            prev=active.replace(after,before)
            removed,empty=extracted(255)
            assert empty==b""
            keep=prev.splitlines(keepends=True)
            assert keep[30].endswith(b".\n")
            keep[30]=keep[30][:-1]+removed+b"\n"
            reconstructed=b"".join(keep)
            detail="Reinsert the previous sentence at the end of line 31 and reverse the mode wording on line 45 in memory."
        assert len(reconstructed)==meta["bytes"] and sha(reconstructed)==meta["sha256"]
        assert reconstructed.replace(before,after).replace(extracted(255)[0],b"")==active
        if name=="edition/README.original.md":
            assert staged==prev
            detail+=" The temporary slot carries the earlier line 45 wording."
        else:
            assert staged==active
            detail+=" The temporary slot and prepared snapshot coincide."
        rows.append([name,len(active),sha(staged),sha(active),sha((WORK/name).read_bytes()),meta["sha256"],sha(reconstructed),
                     str(n) if n==258 else "255, 257",detail])
    assert len(rows)==3
    table(OUT/"PRESERVED.tsv","file bytes temporary_sha256 prepared_sha256 final_sha256 migration_sha256 reconstructed_sha256 prior_script_lines check",rows)
    return len(rows)

def provenance():
    """Only Arabic witnesses. Save references and digests rather than copying historical prose."""
    sources=[]
    old="edition/previous-drivers/"
    nov="evidence/sync-20261130/README.md"
    src=[
        ("evidence/provenance/openlogic-control/SOURCE_RELEASE.json",7,"9620cc73","The initial English revision is pinned in the source release."),
        ("edition/README.original.md",45,"الترجمة والصياغة الموروثتان","The saved Arabic release identifies the original translation, subsequent explanations and later targeted review as distinct tasks."),
        ("edition/README.before-instruction-migration.md",45,"التعليلات والفهرسة اللاحقة","The second Arabic snapshot separates indexing and EPUB work from translation and the two reader rebuilds."),
        ("expert-review/2026-09-26-final-page-review/INDEX_AR.md",31,"التعليلات العربية اللاحقة","The September index explicitly distinguishes the original translator from the writer of the later Arabic rationales."),
        (old+"open-logic-complete-ar.tex",144,"Ultra effort","The complete reader credits the inherited translation and typesetting to the first Codex run."),
        (old+"open-logic-complete-ar.tex",146,"قواعد المكممات","The correction on the prior title page concerns two specific quantifier-rule passages."),
        (old+"open-logic-closure-supplement-ar.tex",212,"لم يعِد ترجمة متنه","The supplement credits rebuilding and checking while explicitly distinguishing that work from translating its body."),
        (nov,4,"9620cc73","The update identifies the same English revision as the original source manifest."),
        (nov,14,"ChatGPT Pro","The November account names the mode for transferring the English changes into Arabic."),
        (nov,24,"effort max","The November integration, builds and verification have their own author and setting."),
        ("README_MIGRATION.json",4,"ChatGPT Pro mode","The instruction migration has a separate mode record."),
        ("README.en.md",17,"extra high effort","The incoming English guide identifies the preparation of the a699128f update, typesetting and packaging."),
        ("CONTRIBUTING.md",31,"effort max","The supplied guide distinguishes earlier coordination and review from initial preparation of the new update.")
    ]
    for name,n,anchor,reason in src:
        b=((BASE if name in REASONS else WORK)/name).read_bytes()
        s=b.decode("utf-8-sig").splitlines()[n-1]
        assert anchor in s,(name,n)
        sources.append([name,n,sha(b),sha(s.encode()),reason])
    assert (WORK/src[1][0]).read_text().splitlines()[44]==(WORK/src[2][0]).read_text().splitlines()[44]
    for name in [src[1][0],src[2][0]]:
        s=(WORK/name).read_text().splitlines()[44]
        for kind,model in zip(["الترجمة والصياغة الموروثتان","وإكمال EPUB السابق","إلى EPUB والتحقق منهما"],[ONE,TWO,THREE]):
            assert kind+": OpenAI Codex — "+model.split(" in OpenAI")[0]+"، جهد Ultra" in s
    table(OUT/"SOURCES.tsv","input_file line sha256 line_sha256 evidence",sources)
    rows=[]
    for stamp in ("20260930","20261130"):
        p="evidence/msa-source-successor-"+stamp+"/EFFECTIVE_BUILD_MANIFEST.json"
        b=(WORK/p).read_bytes()
        doc=json.loads(b)
        assert "Ultra effort" in doc["msa_source_successor"]["ai_work"]
        assert THREE.split(" in OpenAI")[0] in doc["msa_source_successor"]["ai_work"]
        rows.append([p,sha(b),"msa_source_successor",THREE])
        if stamp=="20261130":
            sync=doc["english_sync_successor"]["ai_work"]
            assert "ChatGPT Pro mode" in sync and "effort max" in sync
            rows.extend([[p,sha(b),"english_sync_successor",name] for name in (PRO_RECORD,OP)])
    table(OUT/"RUNTIME_RECORDS.tsv","file sha256 section recorded_setting",rows)
    roles=[
        (ONE,"Original translation and wording","edition/README.original.md 45 and edition/previous-drivers/open-logic-complete-ar.tex 143–144"),
        (TWO,"Later rationales, indexing and the earlier EPUB","expert-review/2026-09-26-final-page-review/INDEX_AR.md 31 and edition/README.original.md 45"),
        (THREE,"Targeted corrections and renewed comparison, rebuilds and EPUB checks","edition/previous-drivers/open-logic-complete-ar.tex 145–147 and edition/README.original.md 45"),
        (PRO_RECORD,"November English transfer, then layout migration and documentation","evidence/sync-20261130/README.md 14 and README_MIGRATION.json 4"),
        (OP,"Integration, build and verification of the November changes","evidence/sync-20261130/README.md 24"),
        (GEM,"Preparation of the new update, LuaLaTeX adjustments and packaging tools","Incoming README.en.md 17 and inputs/ar/package_ar_release.py 68–75"),
        (PRO_RECORD,"Accepted-source review and current release preparation","ENGLISH_HUNKS_ar.tsv and CREDIT_EDITS.tsv")
    ]
    table(OUT/"ROLES.tsv","setting work evidence",roles)
    return len({r[0] for r in rows})

PRO_RECORD="GPT-6 Astra (OpenAI), ChatGPT Pro mode"
OLD=re.compile(
    r"\beffort\s+(?:setting\s+|level\s+|label\s+)?(?:was\s+|is\s+)?(?:not\s+(?:exposed|shown|recorded|disclosed|available)|unavailable|undisclosed)"
    r"|Astra Pro in ChatGPT"
    r"|(?:does not|did not) expose (?:an? |the )?effort (?:label|setting|level)"
    r"|(?:لم|لا)\s+(?:ي|ت)(?:كشف|عرض|ظهر|فصح|ذكر|بين|سجل|تح|تاح|حدد|وفر|تضح)[^\.،؟!\n]{0,32}الجهد"
    r"|(?:مستوى|اعداد|إعداد|درجة|مقدار)\s+(?:جهد|الجهد)[^\.،؟!\n]{0,25}(?:غير (?:معروف|ظاهر|متاح|مبين|معلن|محدد|مذكور|مكشوف)|لم )",
    re.I
)
DIACS=str.maketrans("", "", "\u0640"+"".join(chr(i) for i in range(0x064b,0x0660)))
def badlines(content):
    out=[]
    for n,line in enumerate(content.splitlines(),1):
        if OLD.search(line.translate(DIACS)):
            out.append((n,sha(line.encode())))
    return out

def sweep(edits):
    active=[];archived=[];mentions=[]
    archived_hashes=[]
    for p in sorted(WORK.rglob("*")):
        rel=p.relative_to(WORK)
        name=rel.as_posix()
        if any(s in rel.parts for s in (".git","__pycache__")):
            continue
        historical=rel.parts[0] in {"edition","output","expert-review","epub","evidence","tmp"} or name=="RELEASE_NOTES_COMPLETE_DUAL_NOTATION.md"
        if name.startswith("source/locale/") or any("classical" in s.lower() for s in rel.parts):
            continue
        if historical and not (name.startswith("edition/README.") or name.startswith("evidence/sync-20261130/")):
            continue
        if not p.is_file() or p.suffix.lower() in {".zip",".pdf",".epub",".gz",".tar",".png",".jpg",".ttf",".otf"}:
            continue
        b=p.read_bytes()
        if b"\x00" in b:
            continue
        s=b.decode("utf-8-sig","replace")
        hits=badlines(s)
        if historical:
            archived.extend([[name,i,h] for i,h in hits])
            archived_hashes.append([name,sha(b),len(hits)])
            continue
        before=(BASE/rel).read_bytes() if (BASE/rel).is_file() else (Path("baseline/ar")/rel).read_bytes() if (Path("baseline/ar")/rel).is_file() else b""
        prior=hits if b==before else badlines(before.decode("utf-8-sig","replace"))
        active.append([name,sha(b),len(prior),len(hits)])
        if name in edits:
            assert b==edits[name]
            for i,line in enumerate(s.splitlines(),1):
                leftover=line
                for item in [ONE,TWO,THREE,PRO,OP,GEM]:
                    for _ in range(line.count(item)):
                        mentions.append([name,i,PRO_RECORD if item==PRO else item])
                    leftover=leftover.replace(item,"")
                assert not re.search(r"GPT-|Claude Opus|Gemini [0-9]",leftover),(name,i)
    assert {r[0] for r in active}>=edits.keys()
    assert len(mentions)==35 and len(set(r[0] for r in mentions))==3
    assert not sum(r[-1] for r in active),[r for r in active if r[-1]]
    table(OUT/"CURRENT_SWEEP.tsv","file scanned_sha256 prior_in041_hits final_in041_hits",active)
    table(OUT/"EARLIER_HITS.tsv","archival_record line final_line_sha256",archived)
    table(OUT/"ARCHIVAL_SWEEP.tsv","archival_record scanned_sha256 historical_lines",archived_hashes)
    table(OUT/"SETTINGS.tsv","file line normalized_setting",mentions)
    return {
        "current_text_files":len(active),
        "current_files_with_stale_mode_before":sum(r[-2]>0 for r in active),
        "current_files_changed_for_in041_section_2":sum(r[-2]>0 and r[-1]==0 for r in active),
        "residual_hits":sum(r[-1] for r in active),
        "archival_lines_in_separate_records":len(archived),
        "archival_files_with_hits":len({r[0] for r in archived}),
        "checked_current_document_occurrences":len(mentions),
        "current_credit_documents_reconciled":len({r[0] for r in mentions}),
        "prior_wording_check":"The use of effort at content/first-order-logic/beyond/other-logics.tex line 17 concerns persuading people that a logic is worthwhile. It describes no computing setting."
    }

def check_inputs(edits,preliminary=False):
    for target in ("complete","complete_machrek","debug"):
        p=D/"toolchain"/("INPUT_BINDING_"+target+".tsv")
        if preliminary:
            launched=Path('arproofs')/target/'build-input.tsv'
            bound=launched.read_text().splitlines()
            assert any('open-logic-config.sty' in x for x in bound)
            assert not any(x.split('  ',1)[-1].removeprefix('./') in edits for x in bound)
            continue
        with p.open(newline="") as f:
            seen={r["project_path_or_font"] for r in csv.DictReader(f,delimiter="\t") if r["scope"]=="locale"}
        assert "open-logic-config.sty" in seen and not seen.intersection(edits),(target,seen.intersection(edits))
    with (WORK/"STATUS.tsv").open(newline="") as f:
        units=list(csv.DictReader(f,delimiter="\t"))
    assert len(units)==722 and {r["english_commit"] for r in units}=={"a699128f"}
    with (WORK/"PROPOSED_CORRECTIONS_CARRIED.tsv").open(newline="") as f:
        carried=list(csv.DictReader(f,delimiter="\t"))
    assert len(carried)==13 and all(all(r.values()) for r in carried)

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--verify",action="store_true",help="Require the edition edits already to be present.")
    parser.add_argument("--preliminary",action="store_true")
    args=parser.parse_args()
    edits=current()
    check_inputs(edits,args.preliminary)
    changes=[]
    for name,data in edits.items():
        before=(BASE/name).read_bytes()
        present=(WORK/name).read_bytes()
        assert before!=data and (present==data or (not args.verify and present==before)),name
        changes.append([name,sha(before),sha(data),REASONS[name]])
    OUT.mkdir(parents=True,exist_ok=True)
    originals=preserved()
    count=provenance()
    for name,data in edits.items():
        p=WORK/name
        if p.read_bytes()!=data:
            assert not args.verify and p.read_bytes()==(BASE/name).read_bytes()
            p.write_bytes(data)
        assert p.read_bytes()==data
    result=sweep(edits)
    table(D/"CREDIT_EDITS.tsv","path sha256_before sha256_after reason",changes)
    table(OUT/"DOCUMENTS.tsv","file input_sha256 final_sha256",[r[:3] for r in changes])
    result.update({
        "preliminary":args.preliminary,
        "current_documents_updated":len(edits),
        "earlier_READMEs_identical":originals,
        "earlier_READMEs_identity_basis":"The prepared Arabic layout snapshots are unchanged. The three older migration hashes were separately matched by undoing documented preparation changes in memory.",
        "provenance_records_checked":count,
        "unresolved_credit_settings":0,
        "reader_inputs_edited":0,
        "scope":"Current Modern Standard Arabic text and tools. The three saved READMEs and dated November logs are counted separately. Dated releases, legacy snapshots, compressed files and other edition trees remain outside the current sweep.",
        "translation_decision":"The archived Arabic credit and the previous complete and supplemental title pages assign the inherited translation to the first Codex run. Later explanation, indexing, EPUB work, targeted corrections and verification receive their own credits in ROLES.tsv."
    })
    (OUT/"SUMMARY.json").write_text(json.dumps(result,indent=2,ensure_ascii=False)+"\n",encoding="utf8")
    print(json.dumps(result,ensure_ascii=False))

if __name__=="__main__":
    main()
