# SPDX-License-Identifier: MIT
"""Offline Persian Hub stage adapter. Run from the workspace root via preview(commit, pdf_info, zipinfo)."""
import ast
import hashlib
import json
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
from credits import AI, FA, TAG, CARRY_EN, CARRY_FA

HUB = Path("trees/hub2")
BASE = 'a5d320026a8513f1a4c62314ad2f07c8ec0f63d8'
GEN = 'scripts/generate-catalogue.mjs'
GENDIGEST = 'eb0ca600992c287c838b45ca8205c4b106c4c7d606c6f0da5538152c02401201'
VALIDDIGEST = '741117809b0ba8a78d0f480a9e34a47f59fa40fb96de827ba4763f4ddd5a6607'
SOURCE = Path("inputs/fa/package_fa_release.py")
OUTPUT = Path("run/releases/fa/hub")
DAY = __import__("datetime").datetime.now(__import__("datetime").timezone.utc).date().isoformat()  # stage date, never an observation of public release
RECEIPT = f"evidence/OLP_A699128F_LOCALE_FA_READBACK_{DAY.replace('-', '')}.json"
CAT, OWN, SEL, VALID = "catalogue/editions.json", "catalogue/ownership.json", "catalogue/release-selection.json", "scripts/validate-site.mjs"
RELEASES = "catalogue/releases.json"
INDEXES = ("index.html", "index.ps.html")
GENERATED = ["README.md", CAT, OWN, SEL, RELEASES, *INDEXES]
# Only read the staging constants. Never import the coordinator's publish command.
constants = {x.targets[0].id: x.value.value for x in ast.parse(SOURCE.read_text(encoding='utf-8')).body
             if isinstance(x, ast.Assign) and isinstance(x.targets[0], ast.Name) and isinstance(x.value, ast.Constant)}
PREV, ID, LAYOUT, PDF, ZIP, SUMS, HISTORY, LEGACY = (constants[x] for x in
    ("PREV_TAG","CARD_ID","LAYOUT_ID","PDF_NAME","ZIP_NAME","SUMS_NAME","PREV_READBACK","CARD_REL"))
REPO = "https://github.com/" + constants["REPO"]
RELEASE = f"{REPO}/releases/tag/{TAG}"
DOWNLOAD = f"{REPO}/releases/download/{TAG}/"

def require(test, reason):
    if not test:
        raise ValueError(reason)

def digest(data):
    return hashlib.sha256(data).hexdigest()

def read(path):
    return json.loads(path.read_text(encoding="utf-8"))

def write(path, value):
    path.write_text(json.dumps(value,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")

def command(cwd,*args,stdin=None):
    p = subprocess.run(args,cwd=cwd,input=stdin,stdout=subprocess.PIPE,stderr=subprocess.PIPE,check=True)
    return p.stdout

def validate(root, *args):
    p = subprocess.run(["node",VALID,*args],cwd=root,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True)
    output = p.stdout.strip()
    try:
        doc = json.loads(output)
    except ValueError:
        raise RuntimeError(output[-1200:]) from None
    return {"command":" ".join(["node",VALID,*args]),"rc":p.returncode,
            "pass":p.returncode==0 and doc["status"]=="PASS" and doc["failures"]==[],
            "output_tail":output[-1500:],"result":doc}

def transform(root,commit,pdf,archive):
    page_count = pdf["pages"]
    pages = str(page_count).translate(str.maketrans("0123456789","۰۱۲۳۴۵۶۷۸۹"))
    card = read(root/LEGACY)
    cat = read(root/CAT)
    idx, = [i for i,e in enumerate(cat["editions"]) if e["id"] == ID]
    old = cat["editions"][idx]
    require(old["release_tag"]==PREV and old["repository"]==REPO and old["evidence"]["manager_public_readback"]==HISTORY,
            "Persian hub baseline changed")
    require(card["release_selection"] is None and card["release_discovery"]=="accepted-only",
            "Existing Persian release selection changed")
    e = card["edition"]
    require(e["id"]==ID and e["repository"]==REPO and e["language_tag"]=="fa-IR",
            "Unexpected Persian legacy card")
    # Keep R11 material accessible without treating a staged commit as a public one.
    e["historical_r11"]={k:e[k] for k in ("release","release_tag","release_commit","readers","public_assets","download_summary")}
    for key in ("release_commit","release_facts","release_date","available_release"):
        e.pop(key,None)
    e["public_assets"]={k:v for k,v in e["public_assets"].items() if not k.startswith("reader_")}
    e["ai_disclosure"] = AI
    e["ai_attribution"] = FA
    e["ui_labels"]["evidence"]="راهنما و شواهد نسخه‌ی پیشین R11"
    e["download_summary"] = f"کتاب کامل فارسی ایران، {pages} صفحه، هر ۷۲۲ واحد متن انگلیسی a699128f و پرونده‌های منبع آن. بازبینی زبانی کل کتاب ادامه دارد."
    e["profiles"] = [f"کتاب کامل فارسی ایران در ساختار OpenLogic/locale/fa، {pages} صفحه، ۷۲۲ واحد.", FA]
    e["coverage_basis"] = "All 722 units of Open Logic a699128f in the Iranian Persian PDF with editable LaTeX sources in the repository archive."
    e["status"] = ["reader722/722","historical-epub722/722","audit-needed"]
    e["status_label"] = "۷۲۲ / ۷۲۲ · کتاب کامل و منابع"
    e["epub_reader_units"] = 722
    e["epub_coverage_note"] = "نسخه‌های کامل EPUB و HTML از بازبینی‌های پیشین R11 و دو نمونه‌ی تک‌واحدی OLP-0005 را در بخش پرونده‌های پیشین ببینید. این پرونده‌ها متن a699128f را در بر ندارند."
    e["limitations"] = ["بازبینی زبانی کل کتاب ادامه دارد. ادعای تأیید انسانی یا انطباق با PDF/UA نداریم.",
        CARRY_FA.replace("`",""),CARRY_EN.replace("`",""),e["epub_coverage_note"],AI]
    e["supplementary_downloads"][0]["title"]="نسخه‌ی تاریخی R11 — بازبینی حساب رشته"
    e["supplementary_downloads"].append(dict(title=f"انتشار پیشین ({PREV})", note="نسخه‌ی R11، پرونده‌ی مستقیم لاتک، بسته‌ی منبع و دو نمونه‌ی تک‌واحدی.", downloads=old["ordered_downloads"]))
    e["related_editions"][0]["label"]="مطالعه‌ی آنلاینِ نسخه‌ی پیشین R11 به صورت HTML"
    e["evidence"] = dict(old["evidence"],current_format_readback=RECEIPT,previous_format_readback=HISTORY)
    e.update(previous_public_release=old["release"],release=RELEASE,release_tag=TAG,layout=LAYOUT)
    e["source_progress"] = dict(language="فارسی ایران",url=f"{REPO}/tree/{TAG}",source_units_translated=722,
                               reader_units=722,release_tag=TAG,evidence=RECEIPT)
    e["current_local_configured_reader"] = dict(source_units_rendered=722,public_release_sync_verified=False,
        pages=page_count,bytes=pdf["bytes"],sha256=pdf["sha256"],release_tag=TAG,evidence=RECEIPT)
    sums = "".join(f"{x['sha256']}  {x['asset']}\n" for x in (pdf,archive)).encode()
    files = [{"name":x["asset"],"url":DOWNLOAD+x["asset"],"bytes":x["bytes"],"sha256":x["sha256"]}
             for x in (pdf,archive,dict(asset=SUMS,bytes=len(sums),sha256=digest(sums)))]
    current = [dict(x,scope_kind="complete",source_units=722) for x in files[:2]]
    current[0].update(format="PDF",profile="fa-IR",pages=page_count,download_label=f"دریافت PDF کامل فارسی — ۷۲۲ واحد، {pages} صفحه")
    current[1].update(format="ZIP",download_label="مخزن و پرونده‌های منبع LaTeX این ویرایش (ZIP)")
    e.update(ordered_downloads=current,readers=[current[0]],source_archive=current[1])
    selection = dict(tag=TAG,assets=[{k:v for k,v in x.items() if k!="url"} for x in current],
        readback=RECEIPT,epub_coverage_note=e["epub_coverage_note"],profiles=e["profiles"],coverage_basis=e["coverage_basis"],layout=LAYOUT)
    evidence = dict(schema="openlogic.locale-release-readback.v1",mode="local-stage",preview_not_a_readback=True,
        edition=ID,language_tag=e["language_tag"],repository=REPO,tag=TAG,tag_commit=commit,layout=LAYOUT,
        upstream_english_commit="a699128f",book=dict(units_included=722,pdf_pages=page_count,engine="LuaLaTeX"),
        files=[files[0],dict(files[1],zip_crc_ok=True),files[2]])
    selection["evidence"]={"previous_format_readback":HISTORY}
    card.update(edition=e,release_selection=selection,release_discovery="latest")
    write(root/LEGACY,card)
    return evidence

# Isolate the upstream generator's release and rendering routines. Feed them the declared
# local asset metadata. No fetch, gh, independent modern-source lookup or publication.
def offline_projection(root, fact, *, check=False):
    source=(root/GEN).read_text()
    require(digest(source.encode())==GENDIGEST, "Unrecognised catalogue generator")
    body=source[source.index('function block('):source.index('function repositoryPath(')]
    body+=source[source.index('export function selectRelease('):source.index('async function urls(')]
    endpoint='const list=await api(`repos/${repository}/releases?per_page=100`);'
    require(body.count(endpoint)==1, "Release discovery entry point changed")
    body=body.replace(endpoint,'''if(edition.id !== focus){
      const saved=prior.editions.find(x=>x.id===edition.id);
      if(!saved)throw Error("No saved data for "+edition.id);
      facts.push(saved);continue;
    }
    const list = [local];''')
    require('await api(' not in body and 'fetch(' not in body, "No external data in projection")
    code=r"""
import {readFile,writeFile} from 'node:fs/promises';
import {resolve} from 'node:path';
import {assembleLegacyCatalogue,parseToml} from './scripts/catalogue-sources.mjs';
import {editionRouting,editionTable,fillTemplate} from './scripts/catalogue-render.mjs';
let input='';process.stdin.setEncoding('utf8');
for await (const chunk of process.stdin) input+=chunk;
const {focus,legacy,fact,check}=JSON.parse(input);
const root=process.cwd(), read=name=>readFile(resolve(root,name),'utf8');
const json=x=>JSON.stringify(x,null,2)+'\n';
""" + source[source.index("const escape = "):source.index("const requestCache")] + body + r"""
const registry=await parseToml(await read('registry.toml'));
registry.editions=registry.editions.filter(x=>x.id===focus);
const item=JSON.parse(await read(legacy));
const one=assembleLegacyCatalogue(registry,JSON.parse(await read('catalogue/catalogue-metadata.json')),new Map([[focus,item]]));
const catalogue=JSON.parse(await read('catalogue/editions.json'));
const prior=JSON.parse(await read('catalogue/releases.json'));
const policy=JSON.parse(await read('catalogue/release-selection.json'));
const idx=catalogue.editions.findIndex(e=>e.id===focus);
if(idx<0||one.catalogue.editions.length!==1)throw Error("Missing Persian record");
catalogue.editions[idx]=one.catalogue.editions[0];
if(one.policy.promotions[focus])policy.promotions[focus]=one.policy.promotions[focus];
else delete policy.promotions[focus];
policy.promotions=Object.fromEntries(catalogue.editions.filter(e=>policy.promotions[e.id]).map(e=>[e.id,policy.promotions[e.id]]));
const local={draft:false,prerelease:false,tag_name:fact.tag,html_url:fact.url,published_at:fact.date,
  assets:fact.assets.map(a=>({name:a.name,browser_download_url:a.url,size:a.bytes,digest:'sha256:'+a.sha256}))};
const sources={catalogue,policy,witnesses:one.witnesses};
const rendered=await releases(false,{sources,collect:true});
rendered['catalogue/ownership.json']=json(editionRouting(catalogue));
rendered['catalogue/release-selection.json']=json(policy);
console.log(JSON.stringify({changed:await output(rendered,check),generated:Object.keys(rendered)}));
"""
    inp=dict(focus=ID,legacy=LEGACY,fact=fact,check=check)
    p=subprocess.run(['node','--input-type=module','-e',code],cwd=root, input=json.dumps(inp).encode(),
                     stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if p.returncode:raise ValueError(p.stderr.decode(errors='replace')[-1200:])
    res=json.loads(p.stdout)
    require(set(res['generated'])==set(GENERATED),"Incomplete local catalogue projection")
    return res

def verify_persian(root,evidence):
    e,=[r for r in read(root/CAT)['editions'] if r['id']==ID]
    legacy=read(root/LEGACY)
    promo=read(root/SEL)['promotions'][ID]
    require(e['ai_disclosure']==AI and e['ai_attribution']==FA and FA in e['profiles'] and
            promo==legacy['release_selection'] and e['ordered_downloads']==legacy['edition']['ordered_downloads'],
            'Profile, credits or release selection changed in generation')
    require(e['release_tag']==promo['tag']==TAG and e['release']==RELEASE and
            e['evidence']['current_format_readback']==promo['readback']==RECEIPT and
            e['evidence']['previous_format_readback']==HISTORY and e['source_progress']['url']==REPO+'/tree/'+TAG and
            'source_public_commit' not in e and not e['current_local_configured_reader']['public_release_sync_verified'],
            'Release scope or public status mismatch')
    files=evidence['files']
    require(e['readers']==[e['ordered_downloads'][0]] and e['source_archive']==e['ordered_downloads'][1] and
            [a['format'] for a in e['ordered_downloads']]==['PDF','ZIP'] and
            e['source_units_translated']==e['standalone_reader_units']==722 and
            e['readers'][0]['pages']==evidence['book']['pdf_pages'] and
            all(a['source_units']==722 and all(a[k]==b[k] for k in ('bytes','sha256','name','url'))
                for a,b in zip(e['ordered_downloads'],files[:2],strict=True)),'Wrong staged download metadata')
    facts,=[r for r in read(root/RELEASES)['editions'] if r['id']==ID]
    require(facts['listed']==facts['available']==e['release_facts']==e['available_release'] and
            facts['listed']['assets']==[{k:v for k,v in x.items() if k!='zip_crc_ok'} for x in files],
            'Projected release metadata differs from local stage')
    old=e['supplementary_downloads'][-1]['downloads']
    previous=read(HUB/LEGACY)['edition']
    require([a['format'] for a in old]==['PDF','TEX','ZIP','EPUB','EPUB'] and old==previous['ordered_downloads']
            and [g['downloads'] for g in e['supplementary_downloads'][:-1]]==[g['downloads'] for g in previous['supplementary_downloads']]
            and all(v==previous[k] for k,v in e['historical_r11'].items()),'Historical publication mismatch')
    require(CARRY_EN.replace("`","") in e["limitations"] and CARRY_FA.replace("`","") in e["limitations"],"Missing correction notices")
    require(all(RELEASE in (root/name).read_text() for name in ['README.md',*INDEXES]),
            'Current release missing from generated pages')
    require(not (root/RECEIPT).exists(),"Local receipt must stay outside the hub")

def update_validator(root,git):
    """Separate compatibility diff. Keep every earlier test bound to the R11 inputs."""
    git("add","--force","--",VALID)
    source=(root/VALID).read_text()
    point='for (const [id, count] of [["openlogic-fa-ir", 2], ["openlogic-interfarsi", 4]]) {'
    samples='const samples = catalogue.editions.find(item => item.id === id)?.readers?.filter'
    anchor='const persian = catalogue.editions.find(item => item.id === "openlogic-fa-ir");'
    require(all(source.count(i)==1 for i in [point,samples,anchor]),"Persian validator anchors changed")
    addon=r"""// The Iranian Persian edition now has two a699128f downloads. Keep all R11 tests on the R11 files below.
const faLive = catalogue.editions.find(item => item.id === "openlogic-fa-ir");
const faOld = faLive.historical_r11;
const persian = faOld ? {...faLive, ...faOld, ordered_downloads: faLive.supplementary_downloads.at(-1).downloads} : faLive;
if (faOld) {
  const files = faLive.ordered_downloads;
  const allAssets = faLive.release_facts.assets;
  const releaseURL = faLive.repository + '/releases/tag/' + faLive.release_tag;
  const matching = (a,b) => ['name','bytes','sha256','url'].every(k => a[k] === b[k]);
  check(faOld.release_tag === 'fa-ir-olp-0722-complete-r11-20261001' && faLive.previous_public_release === faOld.release,
    'Keep the R11 reader evidence attached to the October publication');
  check(/^fa-ir-olp-0722-a699128f-[0-9]{8}$/.test(faLive.release_tag) && faLive.release === releaseURL &&
    faLive.release_facts.tag === faLive.release_tag && faLive.layout === 'openlogic-locale-26.12',
    'Persian catalogue and release selection must identify the complete locale publication');
  check(faLive.source_units_translated === 722 && faLive.standalone_reader_units === 722 &&
    files.map(f=>f.format).join(',') === 'PDF,ZIP' && files.every(f=>f.scope_kind === 'complete' && f.source_units === 722)
    && files[0].pages > 0 && faLive.readers.length === 1 && matching(files[0],faLive.readers[0])
    && matching(files[1],faLive.source_archive), 'The Persian PDF and repository must each cover 722 units');
  check(allAssets.length === 3 && allAssets.some(f=>f.name === 'SHA256SUMS.txt') &&
    allAssets.every(f=>f.bytes > 0 && /^[0-9a-f]{64}$/.test(f.sha256) && f.url === faLive.repository + '/releases/download/' + faLive.release_tag + '/' + f.name) &&
    files.every(f=>allAssets.some(a=>matching(f,a))), 'Persian downloads must match the three published asset identities');
  check(faLive.download_summary.includes('بازبینی زبانی کل کتاب ادامه دارد') && faLive.evidence.complete_linguistic_certification === false &&
    faLive.ai_disclosure && faLive.ai_attribution && faLive.limitations.some(t=>t.includes('PROPOSED_CORRECTIONS_CARRIED.tsv')),
    'Retain Persian coverage caveat, AI credits and list of proposed corrections');
  const faReceipt = faLive.evidence.current_format_readback;
  check(/^evidence\/OLP_A699128F_LOCALE_FA_READBACK_[0-9]{8}\.json$/.test(faReceipt), 'The new Persian record needs a separate readback path');
  if (process.argv.includes('--fa-local-preview')) {
    check(faLive.current_local_configured_reader.public_release_sync_verified === false,
      'A local Persian preview cannot claim public verification');
  } else {
    const receipt = await read(faReceipt).then(JSON.parse, err=>{if(err.code === 'ENOENT') return null; throw err;});
    check(receipt && receipt.mode === 'public' && !receipt.preview_not_a_readback &&
      receipt.tag === faLive.release_tag && /^[0-9a-f]{40}$/.test(receipt.tag_commit) && receipt.files.length === 3 &&
      allAssets.every(a=>receipt.files.some(f=>matching(a,f) && f.anonymous === true && f.matches === true &&
        (f.name !== files[1].name || f.zip_crc_ok === true))), 'Persian publication requires the genuine anonymous release receipt');
  }
}
"""
    updated=source.replace(anchor+'\n','').replace(point,addon+point).replace(samples,'const samples = (id === "openlogic-fa-ir" ? persian : catalogue.editions.find(item => item.id === id))?.readers?.filter')
    (root/VALID).write_text(updated)
    compat=git("diff","--no-ext-diff","--no-color","--unified=3","--",VALID)
    require(compat.count(b'diff --git ')==1 and b' b/scripts/validate-site.mjs' in compat, "Validator patch scope")
    git("apply","--reverse","--check","-",stdin=compat)
    git("apply","--cached","--check","-",stdin=compat)
    return compat

def preview(commit,pdf_info,zipinfo,*,out=None):
    destination=Path(out) if out is not None else OUTPUT
    require(re.fullmatch("[0-9a-f]{40}",commit),"Full local commit required")
    require(pdf_info["staged"] is True and type(pdf_info["pages"]) is int and pdf_info["pages"]>0,"Stage a final reader first")
    require(zipinfo["crc_ok"] is True,"Archive CRC required")
    for item,name in [(pdf_info,PDF),(zipinfo,ZIP)]:
        require(item["asset"]==name and type(item["bytes"]) is int and item["bytes"]>0 and
                re.fullmatch("[0-9a-f]{64}",item["sha256"]),f"Invalid staged metadata for {name}")
    require(read(Path('depot/hub2/REPO.json'))['commit']==BASE and digest((HUB/VALID).read_bytes())==VALIDDIGEST,
            'Unexpected hub baseline')
    with tempfile.TemporaryDirectory(prefix="fa-hub-",dir="runtime") as tmp:
        root=Path(tmp)/"hub"
        shutil.copytree(HUB,root,ignore=shutil.ignore_patterns(".git"))
        baseline=validate(root)
        require(baseline["pass"],baseline["output_tail"])
        before,=[r for r in read(root/RELEASES)['editions'] if r['id']==ID]
        old_check=offline_projection(root,before['listed'],check=True)
        def git(*args,stdin=None):
            return command(root,"git","-c","core.autocrlf=false",*args,stdin=stdin)
        git("init","-q")
        git("add","--force","--",LEGACY)
        evidence=transform(root,commit,pdf_info,zipinfo)
        card=(root/LEGACY).read_bytes()
        diff=git("diff","--no-ext-diff","--no-color","--unified=3","--",LEGACY)
        require(diff.count(b'diff --git ')==1 and git("diff","--name-only").decode().strip()==LEGACY,'Patch scope')
        git("apply","--reverse","--check","-",stdin=diff)
        git("apply","--cached","--check","-",stdin=diff)
        git("apply","--reverse","-",stdin=diff)
        require((root/LEGACY).read_bytes()==(HUB/LEGACY).read_bytes(),"Inverse differs from the supplied card")
        git("apply","-",stdin=diff)
        require((root/LEGACY).read_bytes()==card,"Forward patch differs from proposed card")
        direct=validate(root)
        require(direct['pass'],direct['output_tail'])
        fact=dict(tag=TAG,url=RELEASE,date=DAY,assets=evidence["files"])
        if out is not None:evidence['fixture']=True
        broken=json.loads(json.dumps(fact))
        broken['assets'][0]['bytes']+=1
        try:offline_projection(root,broken)
        except ValueError as ex:
            if "Accepted release asset changed: "+PDF not in str(ex):raise
        else:raise ValueError("One-byte discrepancy was accepted")
        projected=offline_projection(root,fact)
        repeat=offline_projection(root,fact,check=True)
        verify_persian(root,evidence)
        original_result=validate(root)
        require(not original_result["pass"] and any("R11" in s for s in original_result["result"]["failures"]),
                "The old Persian R11 requirement changed")
        compatibility=update_validator(root,git)
        live_missing=validate(root)
        require(not live_missing["pass"] and live_missing["result"]["failures"]==["Persian publication requires the genuine anonymous release receipt"],
                "Missing public evidence must fail when running without the local preview option")
        simulated=validate(root,"--fa-local-preview")
        require(simulated["pass"],simulated["output_tail"])
        tests=("node","--test","scripts/test-catalogue.mjs","scripts/test-catalogue-sources.mjs","scripts/test-modern-catalogue.mjs")
        output=command(root,*tests).decode()
        totals={k:int(n) for k,n in re.findall(r"(?:#|ℹ) (tests|pass|fail|cancelled|skipped|todo) (\d+)",output)}
        require(totals.get("tests") and totals["tests"]==totals["pass"] and not totals["fail"],"Hub unit tests")
        git("apply","--reverse","-",stdin=compatibility)
        require((root/VALID).read_bytes()==(HUB/VALID).read_bytes() and (root/GEN).read_bytes()==(HUB/GEN).read_bytes(),
                'Hub program changed')
        generated=[]
        for name in GENERATED:
            data=(root/name).read_bytes()
            original=(HUB/name).read_bytes()
            generated.append(dict(path=name,bytes=len(data),sha256=digest(data),base_sha256=digest(original),changed=original!=data))
            dst=destination/'check-only'/name
            dst.parent.mkdir(parents=True,exist_ok=True)
            dst.write_bytes(data)
        require(set(projected['changed'])=={x['path'] for x in generated if x['changed']},'Generated changes disagree')
    report={"pass":True,"local_only":True,"skipped":False,"baseline":baseline,"simulated":simulated,
            "offline_node_tests":dict(command=" ".join(tests),totals=totals),
            "unmodified_projection":original_result,"compatibility_patch":"VALIDATOR_COMPATIBILITY.patch",
            "compatibility_patch_sha256":digest(compatibility),"compatibility_patch_bytes":len(compatibility),
            "missing_public_receipt_control":live_missing,
            "base_commit":BASE,"card_only":direct,"negative_control":"One-byte PDF size discrepancy rejected during release selection",
            "anonymous_public_readback":{"status":"NOT RUN","reason":"Local stage only. No public upload or retrieval."},
            "live_generation":{"status":"NOT RUN","reason":"The publisher runs the full generator and all --check after publication with GitHub data."},
            "offline_projection":{"source":"Legacy card and staged release sizes and digests. All unrelated data held at the supplied snapshot.",
                                  "original_reproduced":old_check,"projection":projected,"repeat":repeat,"stage_date":DAY,
                                  "generator_sha256":GENDIGEST,"validator_sha256":VALIDDIGEST,"generated_check_only":generated},
            "changed_paths":[LEGACY],"readback_rel":RECEIPT,"final_inputs":out is None,
            "patch":"HUB.patch","patch_sha256":digest(diff),"patch_bytes":len(diff),
            "card_before_sha256":digest((HUB/LEGACY).read_bytes()),"card_after_sha256":digest(card),
            "patch_round_trip":"Restored original card bytes, then reapplied and validated",
            "staging_adapter_sha256":digest(Path(__file__).read_bytes()),"original_packager_sha256":digest(SOURCE.read_bytes()),
            "node":command(None,"node","--version").decode().strip()}
    destination.mkdir(parents=True,exist_ok=True)
    (destination/"HUB.patch").write_bytes(diff)
    (destination/"VALIDATOR_COMPATIBILITY.patch").write_bytes(compatibility)
    write(destination/"VALIDATION.json",report)
    write(destination/"readback_preview.json",evidence)
    (destination/"README.md").write_text(f"""# Persian catalogue card

Apply the card diff `HUB.patch` with `git apply` against hub `{BASE}`. It changes only `{LEGACY}`. The proposed download order is the complete PDF followed by its editable ZIP. The earlier PDF, source files and two single-unit samples remain together under {PREV}. The release selection names the evidence path that the publisher will populate.

## Local verification

The patch was applied in reverse and then forward. The supplied `node scripts/validate-site.mjs` passed on the original tree and with the card diff alone. That check reads the existing generated catalogue. With the new catalogue projected, the original validator **failed** because it requires the active Persian release to remain R11. The release, download order, sample readers, online guide and evidence in those checks all describe the October files.

The separate `VALIDATOR_COMPATIBILITY.patch` applies only to `scripts/validate-site.mjs` at this hub revision. It retains the R11 assertions on those files and adds checks of the new Persian catalogue, the two selected downloads and their tag. Its local check `node scripts/validate-site.mjs --fa-local-preview` passed. Without that flag the validator also requires a real anonymous public receipt. In this local rehearsal that check failed as expected because no release has been fetched. See `VALIDATION.json` for each run. The three offline Node test suites also passed ({totals["pass"]} tests). The publisher needs this compatibility change or equivalent current hub support before checking the regenerated catalogue.

The offline check assembled the Persian legacy source with the hub's registry reader and exercised the generator's release selection and rendering functions against the staged filenames, sizes and digests. It held unrelated releases and textbook sections at the supplied snapshot. This reproduced the seven original files before the change and reproduced the projected files on a second run. A one-byte change in the supplied PDF size was rejected by the generator's selection rule.

## Generated comparisons only

Do not apply or commit the files under `check-only/`. They show the expected generated catalogue, using {DAY} as the local stage date. Real release time, asset metadata and intervening publications may differ. The generator also updates two HTML release lists. The generator is unchanged.

""" + ''.join(f"- `{x['path']}` ({'changed' if x['changed'] else 'identical'})\n" for x in generated)+f"""
## At publication

`readback_preview.json` describes local bytes and a local commit. Keep it outside the hub. No public download, GitHub generation or deployment was performed. Use the published tag commit for source verification. A new Git archive can change the ZIP digest. Apply the validator compatibility change separately if the R11 requirement still applies. Reconcile the actual three file hashes and sizes with the release selection and verify the ZIP contents against FILE_LIST.tsv. Record genuine anonymous retrieval and the actual publication data at `{RECEIPT}`. The JSON receipt must specify mode `public`, the release tag, a 40-character `tag_commit`, and all three `files` with their names, URLs, byte sizes, SHA-256, `anonymous` and `matches` booleans set to true. Include `zip_crc_ok` for the source ZIP. Mark public source sync verified only after that check.

Regenerate with `node scripts/generate-catalogue.mjs all`, then run `node scripts/generate-catalogue.mjs all --check`, `node scripts/generate-catalogue.mjs migration --check` and `npm run check` on the publication tree. The latter includes `node scripts/validate-site.mjs` with no preview flag. The GitHub-backed checks and public receipt are pending publication. The workflow uses Node 22, Python 3.12, Poppler and a GitHub token.

CC BY 4.0
""",encoding="utf-8")
    return report
