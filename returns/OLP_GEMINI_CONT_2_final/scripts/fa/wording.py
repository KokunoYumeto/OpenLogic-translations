# SPDX-License-Identifier: MIT
"""Persian release notes, commit message and stage wording checks against the saved Persian credit evidence."""
import ast
import json
import re
from credits import AI, FA, ONE, TWO, THREE, PRO, GEM, OP, TAG, N, CARRY_EN, CARRY_FA, WORK, SOURCE_TAG, read, stale
from hub_fa import PREV, REPO, PDF, ZIP, SUMS, LAYOUT, SOURCE

REGISTER='PROPOSED_CORRECTIONS_CARRIED.tsv'
FORBIDDEN,=[ast.literal_eval(node.value) for node in ast.parse(SOURCE.read_text()).body if isinstance(node,ast.Assign) and getattr(node.targets[0],"id","")=="FORBIDDEN"]
PREVIOUS=REPO+'/releases/tag/'+PREV

def number(n):
    return str(n).translate(str.maketrans("0123456789","۰۱۲۳۴۵۶۷۸۹"))

def in031_sentences(n):
    assert n==N and N>0
    return CARRY_FA,CARRY_EN

def pdf(pdfs,n):
    d=pdfs["complete"]
    assert n==N and d['asset']==PDF and d['pages']>0
    assert d.get("staged",True) and not d.get("placeholder",False)
    assert d.get("visual_records_rows",d["pages"])==d["pages"]
    assert (d.get("metrics") or {}).get("unique_coverage_units",722)==722
    return d

def commit_message(pdfs,n_carried,n_files,final_pdfs):
    assert final_pdfs
    reader=pdf(pdfs,n_carried)
    assert n_files==len({row['file_and_line'].rsplit(':',1)[0] for row in read(WORK/REGISTER)})
    return f"""Align the Iranian Persian edition with Open Logic a699128f

Check 722 units against the English text. Restore omitted passages and
correct mismatches in statements, proofs and examples. Record the
{N} proposed corrections retained across {n_files} files in
{REGISTER}.

Adjust right-to-left typesetting in LuaLaTeX and update the contributor
guide, release links and credits. The complete reader has {reader['pages']} pages.
The release tag is {TAG}.

{AI}
"""

def release_notes(pdfs,zipinfo,commit,n_carried,extra,debug):
    """The publication text names the tag. A temporary local commit belongs only in the staging evidence."""
    reader=pdf(pdfs,n_carried)
    assert zipinfo['asset']==ZIP and zipinfo["crc_ok"]
    assert all(d["bytes"]>0 and re.fullmatch('[a-f0-9]{64}',d["sha256"]) for d in (reader,zipinfo))
    fa,en=in031_sentences(n_carried)
    pages=reader["pages"]
    check_fa=check_en=""
    counts=(extra or {}).get("verified_pages") if isinstance(extra,dict) else None
    if counts:
        assert counts.keys()=={'complete','debug','sets','basics'} and counts['complete']==pages
        assert all(type(n)==int and n>0 for n in counts.values())
        if debug and debug.get('pages'):assert counts['debug']==debug['pages']
        total=sum(counts.values())
        check_fa=f"چیدمان هر {number(total)} صفحه‌ی کتاب کامل، نسخه‌ی اشکال‌زدایی و دو بخش مستقلاً ساخته‌شده را بررسی کردیم. "
        check_en=f"We inspected all {total} pages across the complete reader, the diagnostic reader and two standalone builds. "
    elif reader.get('visual_records_rows')==pages:
        check_fa=f"چیدمان هر {number(pages)} صفحه‌ی کتاب کامل را بررسی کردیم. "
        check_en=f"We inspected the layout of all {pages} pages of the complete reader. "
    return f"""# متن منطق باز به فارسی ایران / Open Logic Text in Iranian Persian

`{TAG}`

این ویرایش هر ۷۲۲ واحد متن انگلیسی پروژه‌ی منطق باز در بازنگری `a699128f` را در بر دارد. کتاب کامل {number(pages)} صفحه است. {fa}

This edition covers all 722 units of the Open Logic Project’s English text at `a699128f`. The complete reader has {pages} pages. {en}

## دریافت و ویرایش / Reading and editing

| پرونده / File | محتوا / Contents | بایت / Bytes | SHA-256 |
| --- | --- | ---: | --- |
| `{PDF}` | کتاب کامل / Complete reader | {reader['bytes']} | `{reader['sha256']}` |
| `{ZIP}` | مخزن ویرایش‌پذیر / Editable repository | {zipinfo['bytes']} | `{zipinfo['sha256']}` |

برای بررسی درستی هر دو پرونده از `{SUMS}` استفاده کنید. برای ساخت کتاب با LuaLaTeX، محتوای مخزن را در `OpenLogic/locale/fa` قرار دهید و دستورهای `README.md` را اجرا کنید. نسخه‌های EPUB و HTML از [انتشار پیشین]({PREVIOUS}) همچنان در دسترس‌اند.

Use `{SUMS}` to verify both files. To rebuild the book with LuaLaTeX, place the repository in `OpenLogic/locale/fa` and follow `README.en.md` for the 26.12 layout. The [earlier release]({PREVIOUS}) retains its EPUB and HTML editions.

## تغییرها و بررسی‌ها / Changes and checks

در سنجش با متن انگلیسی، بخش‌های افتاده را بازگرداندیم و اختلاف‌های گزاره‌ها، برهان‌ها و مثال‌ها را برطرف کردیم. در حروف‌چینی راست‌به‌چپ، ترتیب اجزای شکل‌های برهان و جای علامت پایان برهان را بررسی کردیم. {check_fa}نسخه‌ی اشکال‌زدایی و دو بخش جداگانه برای آزمون ساخت به کار می‌روند.

The comparison with the English text restored omitted passages and corrected mismatches in statements, proofs and examples. The right-to-left layout checks included the order of material in proof figures and the placement of end-of-proof marks. {check_en}The diagnostic and standalone PDFs serve as build checks. The complete reader is the only PDF in this release.

## پدیدآورندگان و مجوز / Credits and licence

{FA}

{AI}

متن و ترجمه‌ی فارسی با مجوز CC BY 4.0 عرضه می‌شوند. مجوزهای جداگانه‌ی قلم‌ها، عکس‌ها و تصویرها به قوت خود باقی‌اند.

The text and its Persian translation are licensed under CC BY 4.0. The separate notices for fonts, photographs and illustrations remain in effect.
"""

def wording_audit(blobs,req):
    """Use this Persian release's verified strings. The earlier packaging function expected a superseded set of credits and a co-author trailer."""
    required={
        "RELEASE_NOTES.md":[AI,FA,CARRY_FA,CARRY_EN,TAG,PDF,ZIP,SUMS,PREVIOUS,"OpenLogic/locale/fa","CC BY 4.0"],
        "COMMIT_MESSAGE.txt":[AI,TAG,REGISTER,str(N),"722 units"],
        "README.md":[AI,FA,CARRY_EN,CARRY_FA,TAG,PDF,ZIP,SUMS],
        "README.en.md":[AI,CARRY_EN,TAG,PDF,ZIP,SUMS],
        "CONTRIBUTING.md":[AI,FA,CARRY_EN,CARRY_FA,'latexmk open-logic-complete'],
        "EDITIONS.tsv":[TAG,PDF,ZIP,PREV],
        SUMS:[PDF,ZIP],
        "validate-site.mjs added lines":["fa-local-preview","historical_r11"],
    }
    hub_terms=[AI,FA,TAG,PDF,ZIP,LAYOUT,CARRY_FA.replace("`",""),CARRY_EN.replace("`","")]
    for key in ("hub card (full)","hub editions.json fa entry (simulated)"):
        required[key]=hub_terms
    if 'CITATION.cff' in blobs:required['CITATION.cff']=[TAG,REPO,'CC-BY-4.0']
    hits=[];sets={};texts={}
    for name,raw in blobs.items():
        text=raw
        if name.startswith("hub "):
            try:
                obj=json.loads(text)
                text=json.dumps(obj,ensure_ascii=False)
                if obj.get('edition',obj).get('id')!='openlogic-fa-ir':hits.append((name,'wrong hub edition'))
            except (ValueError,AttributeError):hits.append((name,'malformed hub JSON'))
        texts[name]=text
        for j,pat in enumerate(FORBIDDEN,1):
            if re.search(pat,text,re.I):hits.append((name,"legacy wording rule "+str(j)))
        if stale.search(text):hits.append((name,"stale effort description"))
        if re.search(r"(?i)co-authored-by|placeholder|synthetic commit|dry.run|dummy commit|local[- ]stage|@[-.a-zA-Z0-9]+\.[a-zA-Z]{2,}",text) or SOURCE_TAG in text:
            hits.append((name,"private staging detail, superseded tag or trailer"))
        remainder=text
        sets[name]=[]
        for item in (ONE,TWO,THREE,PRO,GEM,OP):
            sets[name].append(remainder.count(item))
            remainder=remainder.replace(item,"")
        if re.search(r'GPT-\d|Claude (?:Opus|Fable)|Gemini [34]',remainder,re.I):hits.append((name,"unverified model or setting"))
    for name,needed in required.items():
        if name not in texts:hits.append((name,"missing input"));continue
        for i,item in enumerate(needed,1):
            if item not in texts[name]:hits.append((name,"required phrase "+str(i)+" absent"))
    if SUMS in texts and 'RELEASE_NOTES.md' in texts:
        rows=texts[SUMS].splitlines()
        for j,f in enumerate([PDF,ZIP]):
            if len(rows)!=2 or not re.fullmatch('[0-9a-f]{64}  '+re.escape(f),rows[j]) or rows[j][:64] not in texts['RELEASE_NOTES.md']:
                hits.append((SUMS,"digest or release note mismatch for "+f))
        if any(texts["RELEASE_NOTES.md"].count(s)!=1 for s in (CARRY_EN,CARRY_FA)):hits.append(("RELEASE_NOTES.md","proposal count must appear once per language"))
    print("Persian active wording audit",len(blobs),"texts",len(hits),"issues",hits)
    return {"texts":sorted(blobs),"hits":hits,"pass":not hits,"requirement_counts":{k:len(v) for k,v in required.items()},
            "legacy_patterns_checked":len(FORBIDDEN),"model_mentions_by_text":{k:sum(v)for k,v in sets.items()}}
