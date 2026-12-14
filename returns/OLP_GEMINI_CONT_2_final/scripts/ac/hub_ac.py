# SPDX-License-Identifier: MIT
"""Offline Classical Arabic legacy card. Offline preview with both shared-repository update orders."""
import ast
import sys
from copy import deepcopy
import hashlib
import json
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
from credits import AI, AR, TAG

HUB = Path("trees/hub2")
BASE = 'a5d320026a8513f1a4c62314ad2f07c8ec0f63d8'
GEN = 'scripts/generate-catalogue.mjs'
GENDIGEST = 'eb0ca600992c287c838b45ca8205c4b106c4c7d606c6f0da5538152c02401201'
VALIDDIGEST = '741117809b0ba8a78d0f480a9e34a47f59fa40fb96de827ba4763f4ddd5a6607'
SOURCE = Path("inputs/ar-classical/package_ar_classical_release.py")
OUTPUT = Path("run/releases/ar-classical/hub")
DAY = __import__("datetime").datetime.now(__import__("datetime").timezone.utc).date().isoformat()  # stage date, never an observation of public release
RECEIPT = f"evidence/OLP_A699128F_LOCALE_AR_CLASSICAL_READBACK_{DAY.replace('-', '')}.json"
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

NAME = "العربية — الفصحى المعاصرة والطبعة التراثية"
def merge_slots(existing, *updates):
    """Branches are keyed independently. A historical fallback cannot replace a current entry."""
    merged = dict(existing)
    for slot in updates:
        branch = slot["branch"]
        require(branch in ("main","ar-classical"),"Unexpected branch")
        if slot.get("historical") and branch in merged and not merged[branch].get("historical"):
            continue
        merged[branch] = slot
    return {key:merged[key] for key in ("main","ar-classical") if key in merged}

def merge_classical(card,slot,group):
    """Apply one independently verified branch slot to a supplied legacy record."""
    require(slot['branch']==group['arabic_branch']=='ar-classical' and not slot['historical'] and
            slot['downloads']==group['downloads'],'Classical slot and downloads disagree')
    e,selector=card['edition'],card['release_selection']
    slots=merge_slots(e.get("arabic_editions",{}),slot)
    e["arabic_editions"]=selector["arabic_editions"]=slots
    groups=[g for g in e['supplementary_downloads'] if g.get('arabic_branch')!='ar-classical']
    groups.insert(0 if 'main' in slots and not slots["main"].get("historical") else 3,group)
    e['supplementary_downloads']=groups
    e['related_editions']=[dict(label="الطبعة التراثية",url=slot['release'])]
    profiles=list(selector.get('profiles',e['profiles']))
    profiles.extend(x for x in slot.get('profiles',[]) if x not in profiles)
    e['profiles']=selector['profiles']=profiles
    return card

MAIN = Path("run/releases/ar/hub")
BRANCH = "ar-classical"

def corrected_credit(s):
    s=s.replace("GPT-6 Astra Pro (OpenAI)، وضع ChatGPT Pro","GPT-6 Astra (ChatGPT Pro mode)")
    s=s.replace("Claude Opus 5.5 (Anthropic)، جهد max","Claude Opus 5.5 (Anthropic) at effort max")
    s=re.sub(r'OpenAI Codex — (GPT-(?:5\.6 Sol|6(?:\.1)? Sol|6 Astra))، (?:بمستوى جهد |جهد )?Ultra',r'\1 in OpenAI Codex at reasoning effort ultra',s)
    return s.replace("GPT-6.1 Sol، Ultra","GPT-6.1 Sol in OpenAI Codex at reasoning effort ultra").replace("GPT-6 Astra، Ultra","GPT-6 Astra (OpenAI) at reasoning effort ultra")

def prepare(commit,pdf,archive):
    sums="".join(f"{x['sha256']}  {x['asset']}\n" for x in (pdf,archive)).encode()
    files=[dict(name=x["asset"],url=DOWNLOAD+x["asset"],bytes=x["bytes"],sha256=x["sha256"])
           for x in (pdf,archive,dict(asset=SUMS,bytes=len(sums),sha256=digest(sums)))]
    files[1]["zip_crc_ok"]=True
    pages=pdf["pages"]
    evidence=dict(schema="openlogic.locale-release-readback.v1",mode="local-stage",preview_not_a_readback=True,
        edition=ID,sub_edition=BRANCH,language_tag="ar",branch=BRANCH,repository=REPO,tag=TAG,tag_commit=commit,layout=LAYOUT,
        upstream_english_commit="a699128f",book=dict(units_included=722,pages=pages,engine="LuaLaTeX"),files=files)
    downloads=[dict(files[0],format="PDF",source_units=722,pages=pages,profile="classical",scope_kind="complete",
                    download_label=f"الطبعة التراثية بالترميز الشرقي — PDF كامل، {pages} صفحة"),
               dict({k:v for k,v in files[1].items() if k!="zip_crc_ok"},format="ZIP",source_units=722,scope_kind="complete",
                    download_label="مصادر الطبعة العربية التراثية القابلة للتحرير (ZIP)")]
    description=(f"الطبعة العربية التراثية على الفرع ar-classical والفصحى المعاصرة على الفرع main من المستودع نفسه. "
                 f"تضم الطبعة التراثية وحدات Open Logic البالغ عددها 722 على النص الإنجليزي a699128f، في {pages} صفحة بالترميز الشرقي.")
    slot=dict(branch=BRANCH,name="الطبعة العربية التراثية",release_tag=TAG,release=RELEASE,evidence=RECEIPT,historical=False,
              ai_disclosure=AI,ai_attribution=AR,profiles=[description,AR],downloads=downloads,layout=LAYOUT)
    group=dict(arabic_branch=BRANCH,title="الطبعة العربية التراثية — النص الكامل ومصادره (a699128f)",
               note=description+" "+AR,downloads=downloads)
    return evidence,slot,group

def apply_classical(card,old,slot,group):
    """Preserve the live primary selection. Only a historical main slot is seeded from the December baseline."""
    e,sel=card["edition"],card["release_selection"]
    require(e["id"]==ID and e["repository"]==REPO and e["language_tag"]=="ar" and card["release_discovery"]=="accepted-only",
            "Expected the shared Arabic catalogue entry")
    if sel['tag']==PREV:
        require(old["release_tag"]==PREV and old["evidence"]["current_format_readback"]==sel["readback"]==HISTORY and
                old["supplementary_downloads"][2]["downloads"][0]["pages"]==1162,"Unexpected historical Arabic selection")
        previous=dict(branch="main",name="الفصحى المعاصرة",release_tag=PREV,release=old["release"],historical=True,
                      evidence=HISTORY,downloads=old["ordered_downloads"])
        e["arabic_editions"]=merge_slots(e.get("arabic_editions",{}),previous)
        e["name"]=NAME
        e["limitations"]=[corrected_credit(v) for v in e["limitations"]]
        for g in e['supplementary_downloads']:
            if 'دليل المراجعة' in g['title']:g['note']=corrected_credit(g['note'])
        e["download_summary"]="الفصحى المعاصرة بترميزين على الفرع main. وللطبعة التراثية على الفرع ar-classical قارئ PDF وحزمة مصادر مستقلة. وتبقى الطبعات السابقة وكتب EPUB ودليل المراجعة متاحة."
    else:
        require(e["arabic_editions"]["main"]["release_tag"]==sel["tag"] and e["arabic_editions"]["main"]["evidence"]==sel["readback"],
                "The current primary publication does not identify its main-branch slot")
    return merge_classical(card,slot,group)

def arabic(root,filename):
    record,=[v for v in read(root/filename)["editions"] if v["id"]==ID]
    return record

# Isolate the upstream generator's release and rendering routines. Feed them the declared
# local asset metadata. No fetch, gh, independent modern-source lookup or publication.
def offline_projection(root, fact, *, check=False, extra=None):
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
    const list = [local, ...others];''')
    require('await api(' not in body and 'fetch(' not in body, "No external data in projection")
    code=r"""
import {readFile,writeFile} from 'node:fs/promises';
import {resolve} from 'node:path';
import {assembleLegacyCatalogue,parseToml} from './scripts/catalogue-sources.mjs';
import {editionRouting,editionTable,fillTemplate} from './scripts/catalogue-render.mjs';
let input='';process.stdin.setEncoding('utf8');
for await (const chunk of process.stdin) input+=chunk;
const {focus,legacy,fact,check,extra}=JSON.parse(input);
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
if(idx<0||one.catalogue.editions.length!==1)throw Error("Missing Arabic record");
catalogue.editions[idx]=one.catalogue.editions[0];
policy.promotions[focus]=one.policy.promotions[focus];
const local={draft:false,prerelease:false,tag_name:fact.tag,html_url:fact.url,published_at:fact.date,
  assets:fact.assets.map(a=>({name:a.name,browser_download_url:a.url,size:a.bytes,digest:'sha256:'+a.sha256}))};
const others=extra?[{draft:false,prerelease:false,tag_name:extra.tag,html_url:extra.url,published_at:extra.date,
  assets:extra.assets.map(a=>({name:a.name,browser_download_url:a.url,size:a.bytes,digest:'sha256:'+a.sha256}))}]:[];
const sources={catalogue,policy,witnesses:one.witnesses};
const rendered=await releases(false,{sources,collect:true});
rendered['catalogue/ownership.json']=json(editionRouting(catalogue));
rendered['catalogue/release-selection.json']=json(policy);
console.log(JSON.stringify({changed:await output(rendered,check),generated:Object.keys(rendered)}));
"""
    inp=dict(extra=extra,focus=ID,legacy=LEGACY,fact=fact,check=check)
    p=subprocess.run(['node','--input-type=module','-e',code],cwd=root, input=json.dumps(inp).encode(),
                     stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if p.returncode:raise ValueError(p.stderr.decode(errors='replace')[-1200:])
    res=json.loads(p.stdout)
    require(set(res['generated'])==set(GENERATED),"Incomplete local catalogue projection")
    return res

def check_classical(e,slot,group,proof):
    require(e['arabic_editions'][BRANCH]==slot and slot['release_tag']==TAG and slot['release']==RELEASE and
            not slot['historical'] and slot['evidence']==RECEIPT and slot['ai_disclosure']==AI and slot['ai_attribution']==AR and
            all(x in e['profiles'] for x in slot['profiles']) and e['related_editions'][0]['url']==RELEASE,'Classical branch identity')
    primary=e['arabic_editions']['main']
    pos=3 if primary['historical'] else 0
    require(e['supplementary_downloads'][pos]==group and [g for g in e['supplementary_downloads'] if g.get("arabic_branch")==BRANCH]==[group]
            and group['downloads']==slot['downloads'], 'Clashing classical download groups')
    require(primary['release_tag']==e['release_tag'] and primary['release']==e['release'] and primary['evidence']==e['evidence']['current_format_readback']
            and primary['downloads']==e['ordered_downloads'] and primary['release_tag']!=TAG and primary['evidence']!=RECEIPT,
            'Primary Arabic selection changed')
    require([x["format"]for x in slot["downloads"]]==['PDF','ZIP'] and slot["downloads"][0]["pages"]==proof["book"]["pages"]
            and proof["book"]["units_included"]==722 and proof["files"][1]["zip_crc_ok"] and len(proof["files"])==3
            and [x["name"] for x in proof["files"]]==[PDF,ZIP,SUMS],"Classical file metadata")
    for a,b in zip(slot["downloads"],proof["files"][:2],strict=True):
        require(a["source_units"]==722 and a["url"]==DOWNLOAD+a["name"] and
                all(a[k]==b[k] for k in ('url','name','bytes','sha256')),"Classical supplementary asset changed: "+a["name"])
    require("GPT-6 Astra Pro" not in json.dumps(e,ensure_ascii=False),"Obsolete attribution")
    return primary

def verify_catalogue(root,slot,group,proof):
    e=arabic(root,CAT)
    card=read(root/LEGACY)
    sel=read(root/SEL)['promotions'][ID]
    require(card['release_selection']==sel and sel['arabic_editions']==card['edition']['arabic_editions']==e['arabic_editions']
            and e["name"]==NAME and e["profiles"]==sel['profiles']==card['edition']['profiles']
            and e["metadata_language"]=="ar" and e["metadata_direction"]=="rtl" and not e["human_review_complete"]
            and not e['evidence']['full_linguistic_certification'] and e["ui_labels"]["downloads"]=="التنزيلات",
            "Missing localized independent edition record")
    primary=check_classical(e,slot,group,proof)
    facts=arabic(root,RELEASES)
    require(facts['listed']==facts['available']==e['release_facts']==e['available_release'] and
            facts['listed']['tag']==sel['tag']==primary['release_tag'] and card["release_discovery"]=="accepted-only",
            "Publishing a newer supplementary release must not replace main")
    historical=read(root/HISTORY)['files']
    olds=[g for g in e['supplementary_downloads'] if not g.get('arabic_branch')]
    if primary['historical']:
        require(len(olds)==5 and olds[2]['downloads'][0]['pages']==1162 and primary['release_tag']==PREV
                and primary['downloads']==arabic(HUB,CAT)['ordered_downloads'],"Original readers or history shifted")
        old_files=primary['downloads']+[a for g in olds[:3]for a in g['downloads']]
    else:
        require(len(olds)==6 and [x['format']for x in primary['downloads']]==['PDF','PDF','ZIP'],"Missing modern downloads")
        old_files=[a for g in olds[:4]for a in g['downloads']]
    require(sum(a['format']=='EPUB'and a['source_units']==722 for a in old_files)==3 and
            all(any(x['url']==a['url'] and x['bytes']==a['bytes']and x['sha256']==a['sha256'] and x['matches'] and
                    x['anonymous'] for x in historical)for a in old_files),"Lost historical asset identity")
    require(not(root/RECEIPT).exists(),"Preview must stay separate from public evidence")
    return e

def canonical_hash(card):
    return digest(json.dumps(card,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())

def order_test(root,slot,group,proof,extra):
    """Use the actual staged main-branch card and adapter, isolated from the Classical credit module."""
    patch=(MAIN/"HUB.patch").read_bytes()
    main=read(MAIN/"readback_preview.json")
    receipt=read(MAIN/"VALIDATION.json")
    require(receipt['pass'] and receipt["final_inputs"] and receipt["patch_sha256"]==digest(patch)
            and main["branch"]=="main" and main['preview_not_a_readback'] and not main.get("fixture"),
            "Require the Modern Standard Arabic stage receipts")
    versions=[]
    with tempfile.TemporaryDirectory(dir="runtime",prefix="arabic-pair-") as work:
        here=Path(work)
        (here/LEGACY).parent.mkdir(parents=True)
        shutil.copyfile(HUB/LEGACY,here/LEGACY)
        command(here,'git','apply','-',stdin=patch)
        require(digest((here/LEGACY).read_bytes())==receipt['card_after_sha256'],"Wrong primary patch")
        main_raw=read(here/LEGACY)
        main_card=apply_classical(main_raw,arabic(MAIN/"check-only",CAT),slot,group)
        require(apply_classical(deepcopy(main_card),arabic(MAIN/"check-only",CAT),slot,group)==main_card,
                "Applying the classical slot twice changed the record")
        # Projected legacy input and generated catalogue, exactly as available after a Classical-first release.
        shutil.copyfile(root/LEGACY,here/LEGACY)
        shutil.copyfile(root/CAT,here/CAT)
        script=r"""
import sys,json
from pathlib import Path
sys.path.insert(0,"run/scripts/ar")
import hub_ar
info,where=json.load(sys.stdin)
assert hub_ar.TAG==info['tag']
inputs=[dict(asset=v['name'],bytes=v['bytes'],sha256=v['sha256']) for v in info['files'][:3]]
for item,key in zip(inputs[:2],['international_pages','machrek_pages']):item['pages']=info['book'][key]
out=hub_ar.transform(Path(where),info['tag_commit'],*inputs)
assert out==info
"""
        command(None,sys.executable,"-B","-c",script,stdin=json.dumps([main,str(here)]).encode())
        classical_card=read(here/LEGACY)
    require(main_card==classical_card,"The resulting Arabic record depends on the order of the releases")
    merged_fact=dict(tag=main['tag'],date=receipt["offline_projection"]["stage_date"],url=REPO+"/releases/tag/"+main['tag'],assets=main["files"])
    # Run generator and validator on the merged record in both serializations. Object key order can differ.
    for label,card in [("modern-then-classical",main_card),("classical-then-modern",classical_card)]:
        write(root/LEGACY,card)
        offline_projection(root,merged_fact,extra=extra)
        repeat=offline_projection(root,merged_fact,extra=extra,check=True)
        e=verify_catalogue(root,slot,group,proof)
        require(e["arabic_editions"]["main"]==arabic(MAIN/"check-only",CAT)["arabic_editions"]["main"],
                "Main release or its credits changed")
        report=validate(root)
        require(report['pass'],report['output_tail'])
        versions.append(dict(order=label,canonical_card_sha256=canonical_hash(card),canonical_entry_sha256=canonical_hash(e),
                             validation=report,repeat=repeat))
    require(versions[0]['canonical_entry_sha256']==versions[1]['canonical_entry_sha256'],"Generated entries differ")
    return dict(pass_both_orders=True,main_tag=main["tag"],main_patch_sha256=digest(patch),
                main_adapter_sha256=digest(Path("run/scripts/ar/hub_ar.py").read_bytes()),orders=versions)

def rebase_card(current,staged_slot,staged_group):
    """Apply the verified pair to an already updated primary card without touching the checkout."""
    card=read(Path(current)/LEGACY)
    require(card['release_selection']['tag']!=PREV,'Use the base patch on the original snapshot')
    return apply_classical(card,arabic(Path(current),CAT),staged_slot,staged_group)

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
    with tempfile.TemporaryDirectory(prefix="ar-classical-hub-",dir="runtime") as tmp:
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
        evidence,slot,group=prepare(commit,pdf_info,zipinfo)
        if out is not None:evidence['fixture']=True
        after=apply_classical(read(root/LEGACY),arabic(root,CAT),slot,group)
        require(apply_classical(deepcopy(after),arabic(root,CAT),slot,group)==after,"Non-idempotent legacy card")
        write(root/LEGACY,after)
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
        extra=dict(tag=TAG,url=RELEASE,date=DAY,assets=evidence["files"])
        projected=offline_projection(root,before['listed'],extra=extra)
        repeat=offline_projection(root,before['listed'],extra=extra,check=True)
        e=verify_catalogue(root,slot,group,evidence)
        broken=deepcopy(evidence)
        broken["files"][0]["bytes"]+=1
        try:check_classical(e,slot,group,broken)
        except ValueError as exc:
            if "Classical supplementary asset changed: "+PDF not in str(exc):raise
        else:raise ValueError("One-byte discrepancy was accepted")
        simulated=validate(root)
        require(simulated["pass"],simulated["output_tail"])
        tests=("node","--test","scripts/test-catalogue.mjs","scripts/test-catalogue-sources.mjs","scripts/test-modern-catalogue.mjs")
        tested=subprocess.run(tests,cwd=root,stdout=subprocess.PIPE,stderr=subprocess.PIPE,check=True)
        output=tested.stdout.decode()
        totals={k:int(n) for k,n in re.findall(r"(?:#|ℹ) (tests|pass|fail|cancelled|skipped|todo) (\d+)",output)}
        simulated["unit_tests_rc"]=tested.returncode
        require(totals.get("tests") and totals["tests"]==totals["pass"] and not totals["fail"],"Hub unit tests")
        generated=[]
        for name in GENERATED:
            data=(root/name).read_bytes()
            original=(HUB/name).read_bytes()
            generated.append(dict(path=name,bytes=len(data),sha256=digest(data),base_sha256=digest(original),changed=original!=data))
            dst=destination/'check-only'/name
            dst.parent.mkdir(parents=True,exist_ok=True)
            dst.write_bytes(data)
        require(set(projected['changed'])=={x['path'] for x in generated if x['changed']},'Generated changes disagree')
        orders=order_test(root,slot,group,evidence,extra)
        require((root/VALID).read_bytes()==(HUB/VALID).read_bytes() and (root/GEN).read_bytes()==(HUB/GEN).read_bytes(),
                "Hub programs changed")
    report={"pass":True,"local_only":True,"skipped":False,"baseline":baseline,"simulated":simulated,
            "offline_node_tests":dict(command=" ".join(tests),totals=totals),"branch_order":orders,
            "base_commit":BASE,"card_only":direct,"negative_control":"One-byte PDF discrepancy rejected by the branch-specific comparison",
            "anonymous_public_readback":{"status":"NOT RUN","reason":"Local stage only. No public upload or retrieval."},
            "live_generation":{"status":"NOT RUN","reason":"The publisher runs the whole generator and all --check with GitHub data."},
            "offline_projection":{"source":"Original active release and a separate local Classical release. Unrelated data retained at the supplied snapshot.",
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
    write(destination/"VALIDATION.json",report)
    write(destination/"readback_preview.json",evidence)
    (destination/"README.md").write_text(instructions(generated),encoding="utf-8")
    return report

def instructions(generated):
    return f"""# Classical Arabic on the shared Arabic card

The patch targets hub `{BASE}`. Use `git apply HUB.patch` in a checkout with the original `{LEGACY}`. This is the only file in the patch. The Classical Arabic branch `ar-classical` offers the full PDF followed by its source ZIP. Modern Standard Arabic on `main` retains the primary catalogue selection.

## Using either release order

On this baseline the selected primary tag remains `{PREV}`. The first three supplementary groups preserve the December EPUBs, Machrek files and earlier Classical material. A new fourth group identifies the Classical release `{TAG}`. This arrangement keeps the previous files verifiable and the new Classical files separately accessible. The generated release index follows the primary selection.

If Classical Arabic goes first, use this patch on the original card. When the Modern Standard edition is published, its adapter reads the new Classical slot and preserves its own group. The new Classical group moves to the front, ahead of the older files.

If Modern Standard Arabic goes first, merge the branch information into the updated card. Keep its primary tag, release, main-branch attribution, primary reader files, promotions, historical groups and other metadata. Take the `ar-classical` object and the one supplementary group marked `arabic_branch` from the card produced by applying this patch on a separate clean baseline. The function `rebase_card(current, staged_slot, staged_group)` in `hub_ac.py` returns this merged legacy record without writing to the hub. It places the new group first and mirrors the slot and profiles in the selector. Review the resulting legacy diff against the current checkout.

The two staged adapters were exercised with the actual Modern Standard stage and these Classical files in both orders. Each run produced equivalent JSON objects for the full card and generated Arabic entry. The comparison hashes sort object keys and preserve array order. The unmodified site validator passed in both orders.

## Local checks

The original card was recovered byte for byte by reversing the patch. Forward application reproduced the new card. The supplied `node scripts/validate-site.mjs` passed on the original hub, with the legacy change alone and on the projected catalogue. The unchanged generator routines used the saved release facts plus the staged Classical file information in an isolated exercise. They first reproduced the snapshot and subsequently reproduced the projection. The node test suites passed. Details and hashes are in `VALIDATION.json`.

GitHub release selection verifies the primary release. For the separate Classical group, the adapter compared filenames, sizes, digests, pages, target URLs, edition credits and source identity to the staged files. A one-byte mismatch in the Classical PDF size was rejected. Historical identities come from the earlier receipts.

## Generated files for comparison

Keep these files under `check-only/` out of the patch. They show the projected result from the supplied snapshot. Intervening catalogue changes and actual publication data can change the generated files.

""" + ''.join(f"- `{x['path']}` ({'changed' if x['changed'] else 'identical'})\n" for x in generated)+f"""
## Publisher checks

`readback_preview.json` describes the local staging commit and file metadata. Keep it outside the hub. No public release, anonymous retrieval, remote generation or deployment was run.

Verify that the public tag resolves to the intended Classical branch commit and compare the source archive contents with `FILE_LIST.tsv`. Recreating a Git archive under a different commit may change the ZIP digest. Match the PDF, ZIP and checksum file to the exact bytes offered, download all three anonymously and check the ZIP CRC. Record the public result at `{RECEIPT}`, or change both branch evidence pointers to the dated publication receipt.

Use the schema `openlogic.locale-release-readback.v1` with checked UTC time, edition `{ID}`, sub-edition and branch `{BRANCH}`, repository, language tag, full public tag commit, tag, English revision, layout, units, PDF pages, LuaLaTeX engine and the three file records. Include names, URLs, byte sizes, SHA-256 hashes, actual anonymous and match results, and the ZIP CRC result. The original release driver can construct a receipt with these fields. Its old card and validator rewrites predate the independent branch updates. Use the shared legacy card procedure above.

After publication, regenerate from the actual hub using `node scripts/generate-catalogue.mjs all`. Run `node scripts/generate-catalogue.mjs all --check`, `node scripts/generate-catalogue.mjs migration --check` and `npm run check`. Reconcile the Classical group itself with the three verified assets, since the main release remains the generator's promotion.

CC BY 4.0
"""
