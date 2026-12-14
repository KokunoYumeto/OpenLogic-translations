# SPDX-License-Identifier: MIT
"""Offline Modern Standard Arabic Hub stage adapter. Run from the workspace root via preview(commit, pdfs, archive)."""
import ast
import hashlib
import json
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
from credits import AI, AR, TAG, THREE

HUB = Path("trees/hub2")
BASE = 'a5d320026a8513f1a4c62314ad2f07c8ec0f63d8'
GEN = 'scripts/generate-catalogue.mjs'
GENDIGEST = 'eb0ca600992c287c838b45ca8205c4b106c4c7d606c6f0da5538152c02401201'
VALIDDIGEST = '741117809b0ba8a78d0f480a9e34a47f59fa40fb96de827ba4763f4ddd5a6607'
SOURCE = Path("inputs/ar/package_ar_release.py")
OUTPUT = Path("run/releases/ar/hub")
DAY = __import__("datetime").datetime.now(__import__("datetime").timezone.utc).date().isoformat()  # stage date, never an observation of public release
RECEIPT = f"evidence/OLP_A699128F_LOCALE_AR_READBACK_{DAY.replace('-', '')}.json"
CAT, OWN, SEL, VALID = "catalogue/editions.json", "catalogue/ownership.json", "catalogue/release-selection.json", "scripts/validate-site.mjs"
RELEASES = "catalogue/releases.json"
INDEXES = ("index.html", "index.ps.html")
GENERATED = ["README.md", CAT, OWN, SEL, RELEASES, *INDEXES]
# Only read the staging constants. Never import the coordinator's publish command.
constants = {x.targets[0].id: x.value.value for x in ast.parse(SOURCE.read_text(encoding='utf-8')).body
             if isinstance(x, ast.Assign) and isinstance(x.targets[0], ast.Name) and isinstance(x.value, ast.Constant)}
PREV, ID, LAYOUT, PDF, MACH, ZIP, SUMS, HISTORY, LEGACY = (constants[x] for x in
    ("PREV_TAG","CARD_ID","LAYOUT_ID","INTL_NAME","MACH_NAME","ZIP_NAME","SUMS_NAME","PREV_READBACK","CARD_REL"))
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

def transform(root,commit,international,machrek,archive):
    cat = read(root/CAT)
    idx, = [i for i,e in enumerate(cat["editions"]) if e["id"] == ID]
    old = cat["editions"][idx]
    require(old["release_tag"]==PREV and old["repository"]==REPO and old["evidence"]["current_format_readback"]==HISTORY,
            "Arabic primary hub entry differs from the expected baseline")
    card=read(root/LEGACY)
    require(card["release_selection"]["tag"]==PREV and card["release_selection"]["readback"]==HISTORY,
            "Unexpected hub release selection")
    e=card["edition"]
    require(e["id"]==ID and e["repository"]==REPO and e["language_tag"]=="ar",
            "Unexpected Arabic legacy card")
    # The release date and published commit are unknown during local staging.
    for key in ("public_source_checkpoint","source_public_commit","publication_files"):
        if key in e:e["previous_"+key]=e.pop(key)
    for key in ("release_facts","release_date","available_release","direct_cumulative_source"):
        e.pop(key,None)
    e["name"] = NAME
    e["ai_disclosure"] = AI
    e["ai_attribution"] = AR
    e["profiles"] = [
        f"الفصحى المعاصرة على الفرع main. يضم كل قارئ النص الكامل بالترميز الدولي ({international['pages']} صفحة) أو بترميز المشرق ({machrek['pages']} صفحة).",
        "الطبعة العربية التراثية على الفرع ar-classical من المستودع نفسه. لها نص مستقل وسجل ترجمة خاص بها.",
        AR,
    ]
    e["coverage_basis"] = "تضم طبعة الفصحى المعاصرة وحدات النص الإنجليزي المعتمد في Open Logic a699128f كلها في التخطيط المشترك للإصدار 26.12."
    e["status"] = ["reader722/722","historical-epub722/722","audit-needed"]
    e["status_label"] = "كتاب كامل · ٧٢٢/٧٢٢"
    e["epub_reader_units"] = 722
    e["epub_coverage_note"] = "تستند كتب EPUB الثلاثة الصادرة في ١ ديسمبر ٢٠٢٦ إلى نص ٣٠ نوفمبر ٢٠٢٦."
    e["download_summary"] = "الفصحى المعاصرة بترميزين في ملفّي PDF وحزمة واحدة للمصادر. تضم المجموعات أدناه الطبعة التراثية والملفات السابقة."
    e["limitations"] = ["ملفّا PDF غير موسومين لأغراض الإتاحة. لا ندّعي امتثالهما لمعيار PDF/UA. يوثّق دليل المراجعة السابق اختيارات الترجمة من دون تصديق بشري شامل.",
                        e["epub_coverage_note"], AI]
    e["evidence"] = dict(old["evidence"],current_format_readback=RECEIPT,previous_format_readback=HISTORY)
    e.update(previous_public_release=old["release"],release=RELEASE,release_tag=TAG,layout=LAYOUT)
    e["source_progress"] = dict(language="الفصحى المعاصرة",url=f"{REPO}/tree/{TAG}",source_units_translated=722,
                               reader_units=722,release_tag=TAG,evidence=RECEIPT)
    e["current_local_configured_reader"] = dict(source_units_rendered=722,public_release_sync_verified=False,
        pages=international["pages"],international_pages=international["pages"],machrek_pages=machrek["pages"],release_tag=TAG,evidence=RECEIPT)
    assets = (international,machrek,archive)
    sums = "".join(f"{x['sha256']}  {x['asset']}\n" for x in assets).encode()
    files = [{"name":x["asset"],"url":DOWNLOAD+x["asset"],"bytes":x["bytes"],"sha256":x["sha256"]}
             for x in (*assets,dict(asset=SUMS,bytes=len(sums),sha256=digest(sums)))]
    current = [dict(x,scope_kind="complete",source_units=722) for x in files[:3]]
    current[0].update(format="PDF",pages=international["pages"],profile="international",
                      download_label=f"الفصحى المعاصرة بالترميز الدولي — PDF كامل، {international['pages']} صفحة")
    current[1].update(format="PDF",pages=machrek["pages"],profile="machrek",
                      download_label=f"الفصحى المعاصرة بترميز المشرق — PDF كامل، {machrek['pages']} صفحة")
    current[2].update(format="ZIP",download_label="مستودع الفصحى المعاصرة ومصادر القارئَين (ZIP)")
    e.update(ordered_downloads=current,readers=current[:2],source_archive=current[2])
    inherited = [g for g in old["supplementary_downloads"] if not g.get("arabic_branch")]
    require(len(inherited)>=3 and inherited[2]["downloads"][0]["pages"]==1162,"Legacy heritage group changed")
    # Preserve the two historical review credits, with their original platform and setting.
    guide=next(g for g in inherited if "دليل المراجعة" in g["title"])
    guide["note"]=guide["note"].replace("GPT-6.1 Sol، Ultra",THREE).replace("GPT-6 Astra، Ultra","GPT-6 Astra (OpenAI) at reasoning effort ultra")
    msa = dict(branch="main",name="الفصحى المعاصرة",release_tag=TAG,release=RELEASE,evidence=RECEIPT,
               historical=False,ai_disclosure=AI,ai_attribution=AR,profiles=e["profiles"].copy(),downloads=current)
    heritage = dict(branch="ar-classical",name="الطبعة العربية التراثية",release_tag=PREV,release=old["release"],
                    evidence=HISTORY,historical=True,downloads=inherited[2]["downloads"])
    existing=e.get("arabic_editions",old.get("arabic_editions",{}))
    slots=merge_slots(existing,msa,heritage)
    require(slots==merge_slots(existing,heritage,msa),"Arabic branch updates depend on their order")
    e["arabic_editions"]=slots
    sibling=slots["ar-classical"]
    sibling_groups=[g for g in e["supplementary_downloads"] if g.get("arabic_branch")=="ar-classical"]
    require(not sibling_groups or not sibling["historical"], "Do not overwrite a separately published heritage group")
    if not sibling["historical"]:
        require(len(sibling_groups)==1 and sibling_groups[0]["downloads"]==sibling["downloads"],
                "Missing independent Arabic heritage downloads")
        e["profiles"].extend(x for x in sibling.get("profiles",[]) if x not in e["profiles"])
    e["related_editions"]=[dict(label="الطبعة التراثية" + (" (١ ديسمبر ٢٠٢٦)" if sibling["historical"] else ""),
                                 url=sibling["release"])]
    previous=dict(title=f"الإصدار السابق ({PREV}) — الفصحى المعاصرة بالترميز الدولي",
                  note="ملفات ١ ديسمبر ٢٠٢٦ مع مصادرها. وتليها كتب EPUB الثلاثة وملفات المشرق والطبعة التراثية في ذلك الإصدار.",
                  downloads=old["ordered_downloads"])
    e["supplementary_downloads"] = [*sibling_groups,previous,*inherited]
    selection = dict(tag=TAG,assets=[{k:v for k,v in x.items() if k!="url"} for x in current],
        readback=RECEIPT,epub_coverage_note=e["epub_coverage_note"],profiles=e["profiles"],coverage_basis=e["coverage_basis"],
        layout=LAYOUT,arabic_editions=slots,evidence=dict(previous_catalogue_snapshot=e["evidence"]["previous_catalogue_snapshot"],
                                                        previous_format_readback=HISTORY))
    evidence = dict(schema="openlogic.locale-release-readback.v1",mode="local-stage",preview_not_a_readback=True,
        edition=ID,language_tag=e["language_tag"],branch="main",repository=REPO,tag=TAG,tag_commit=commit,layout=LAYOUT,
        upstream_english_commit="a699128f",book=dict(units_included=722,international_pages=international["pages"],
                                                    machrek_pages=machrek["pages"],engine="LuaLaTeX"),
        files=[files[0],files[1],dict(files[2],zip_crc_ok=True),files[3]])
    card.update(edition=e,release_selection=selection,release_discovery="accepted-only")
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
if(idx<0||one.catalogue.editions.length!==1)throw Error("Missing Arabic record");
catalogue.editions[idx]=one.catalogue.editions[0];
policy.promotions[focus]=one.policy.promotions[focus];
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

def check_slots(e):
    msa,heritage=(e['arabic_editions'][x]for x in ('main','ar-classical'))
    require(msa['branch']=='main' and msa['release_tag']==TAG and msa['evidence']==RECEIPT and
            msa['downloads']==e['ordered_downloads'] and msa["ai_disclosure"]==AI and msa['ai_attribution']==AR,
            'Missing main slot')
    require(heritage['branch']=='ar-classical' and heritage['release_tag']!=TAG and
            heritage['release']==REPO+'/releases/tag/'+heritage['release_tag'] and heritage['evidence']!=RECEIPT and
            heritage['release']==e['related_editions'][0]['url'],'Missing independent heritage edition')
    groups=e['supplementary_downloads']
    other=[g for g in groups if g.get('arabic_branch')=='ar-classical']
    history=[g for g in groups if not g.get('arabic_branch')]
    if heritage['historical']:
        require(not other and heritage['release_tag']==PREV and heritage['evidence']==HISTORY and
                history[3]['downloads']==heritage['downloads'],'Legacy heritage group changed')
    else:
        require(len(other)==1 and other[0]['downloads']==heritage['downloads'] and
                all(p in e['profiles']for p in heritage.get('profiles',[])),'Independent heritage publication was overwritten')
    return history

def verify_arabic(root,evidence):
    e,=[r for r in read(root/CAT)['editions'] if r['id']==ID]
    legacy=read(root/LEGACY)
    promo=read(root/SEL)['promotions'][ID]
    require(e['name']==NAME and e['ai_disclosure']==AI and e['ai_attribution']==AR and AR in e['profiles']
            and e["metadata_language"]=="ar" and e["metadata_direction"]=="rtl" and e["ui_labels"]["downloads"]=="التنزيلات"
            and not e["human_review_complete"] and not e["evidence"]["full_linguistic_certification"]
            and promo==legacy['release_selection'] and e['ordered_downloads']==legacy['edition']['ordered_downloads']
            and e['arabic_editions']==promo['arabic_editions']==legacy['edition']['arabic_editions']
            and legacy['release_discovery']=='accepted-only','Profiles, credits or branch selection changed in generation')
    require(e['release_tag']==promo['tag']==TAG and e['release']==RELEASE and
            e['evidence']['current_format_readback']==promo['readback']==RECEIPT and
            e['evidence']['previous_format_readback']==HISTORY and e['source_progress']['url']==REPO+'/tree/'+TAG and
            'source_public_commit' not in e and not e['current_local_configured_reader']['public_release_sync_verified'],
            'Release scope or public status mismatch')
    old=check_slots(e)[:4]
    previous=read(root/HISTORY)['files']
    require(len(previous)==15 and [a['format']for a in old[0]['downloads']]==['PDF','TEX','ZIP']
            and sum(x['format']=='EPUB'and x['source_units']==722 for g in old for x in g['downloads'])==3
            and all(any(r['url']==a['url'] and r['bytes']==a['bytes'] and r['sha256']==a['sha256'] and
                    r['anonymous'] and r['matches'] for r in previous)for g in old for a in g['downloads']),
            'Historical publication mismatch')
    files=evidence['files']
    require(e['readers']==e['ordered_downloads'][:2] and e['source_archive']==e['ordered_downloads'][2] and
            [a['format'] for a in e['ordered_downloads']]==['PDF','PDF','ZIP'] and
            e['source_units_translated']==e['standalone_reader_units']==722 and
            all(a['profile']==pr and a['pages']==evidence['book'][pr+'_pages']==e['current_local_configured_reader'][pr+'_pages']
                 for a,pr in zip(e['readers'],['international','machrek'],strict=True)) and
            all(a['source_units']==722 and all(a[k]==b[k] for k in ('bytes','sha256','name','url'))
                for a,b in zip(e['ordered_downloads'],files[:3],strict=True)),'Wrong staged download metadata')
    facts,=[r for r in read(root/RELEASES)['editions'] if r['id']==ID]
    require(facts['listed']==facts['available']==e['release_facts']==e['available_release'] and
            facts['listed']['assets']==[{k:v for k,v in x.items() if k!='zip_crc_ok'} for x in files],
            'Projected release metadata differs from local stage')
    require(all(RELEASE in (root/name).read_text() for name in ['README.md',*INDEXES]),
            'Current release missing from generated pages')
    require(not (root/RECEIPT).exists(),"Local receipt must stay outside the hub")
    return e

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

def order_test(root,hub,e,commit,international,machrek,archive):
    # Exercise both update orders with an explicitly artificial sibling on private copies.
    primary=e['arabic_editions']['main']
    slot=dict(branch='ar-classical',historical=False,fixture=True,profiles=['fixture-profile'],
              downloads=[dict(name='fixture',format='PDF')],release_tag='fixture-branch',
              release=REPO+'/releases/tag/fixture-branch',evidence='fixture-evidence',ai_disclosure='fixture-credit')
    group=dict(arabic_branch='ar-classical',downloads=slot['downloads'],title='fixture')
    main_first=merge_classical(read(root/LEGACY),slot,group)
    with tempfile.TemporaryDirectory(dir='runtime',prefix='arabic-order-') as tmp:
        test=Path(tmp)
        (test/LEGACY).parent.mkdir(parents=True)
        write(test/LEGACY,merge_classical(read(hub/LEGACY),slot,group))
        shutil.copyfile(hub/CAT,test/CAT)
        transform(test,commit,international,machrek,archive)
        sibling_first=read(test/LEGACY)
    require(main_first==sibling_first,'Arabic card changes depend on which branch is released first')
    check_slots(sibling_first['edition'])
    require(sibling_first['edition']['arabic_editions']['ar-classical']==slot,'Sibling release metadata was lost')
    broken=dict(e,arabic_editions={'main':primary})
    try:check_slots(broken)
    except KeyError as ex:
        if ex.args!=('ar-classical',):raise
    else:raise ValueError('A missing sibling slot was accepted')

def preview(commit,pdfs,archive,*,out=None,hub=HUB):
    destination = Path(out) if out is not None else OUTPUT
    hub=Path(hub)
    require(re.fullmatch("[0-9a-f]{40}",commit),"Full local commit required")
    international=pdfs["international"] if "international" in pdfs else pdfs["complete"]
    machrek=pdfs["machrek"] if "machrek" in pdfs else pdfs["complete_machrek"]
    for pdf in (international,machrek):
        require(pdf["staged"] is True and type(pdf["pages"]) is int and pdf["pages"]>0,"Stage both final readers first")
    require(archive["crc_ok"] is True,"Archive CRC required")
    for item,name in [(international,PDF),(machrek,MACH),(archive,ZIP)]:
        require(item["asset"]==name and type(item["bytes"]) is int and item["bytes"]>0 and
                re.fullmatch("[0-9a-f]{64}",item["sha256"]),f"Invalid staged metadata for {name}")
    require(read(Path('depot/hub2/REPO.json'))['commit']==BASE and digest((hub/VALID).read_bytes())==VALIDDIGEST,
            'Unexpected hub baseline')
    with tempfile.TemporaryDirectory(prefix="ar-hub-",dir="runtime") as tmp:
        root=Path(tmp)/"hub"
        shutil.copytree(hub,root,ignore=shutil.ignore_patterns(".git"))
        baseline=validate(root)
        require(baseline["pass"],baseline["output_tail"])
        before,=[r for r in read(root/RELEASES)['editions'] if r['id']==ID]
        old_check=offline_projection(root,before['listed'],check=True)
        def git(*args,stdin=None):
            return command(root,"git","-c","core.autocrlf=false",*args,stdin=stdin)
        git("init","-q")
        git("add","--force","--",LEGACY)
        evidence=transform(root,commit,international,machrek,archive)
        card=(root/LEGACY).read_bytes()
        diff=git("diff","--no-ext-diff","--no-color","--unified=3","--",LEGACY)
        require(diff.count(b'diff --git ')==1 and git("diff","--name-only").decode().strip()==LEGACY,'Patch scope')
        git("apply","--reverse","--check","-",stdin=diff)
        git("apply","--cached","--check","-",stdin=diff)
        git("apply","--reverse","-",stdin=diff)
        require((root/LEGACY).read_bytes()==(hub/LEGACY).read_bytes(),"Inverse differs from the supplied card")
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
        order_test(root,hub,verify_arabic(root,evidence),commit,international,machrek,archive)
        simulated=validate(root)
        require(simulated["pass"],simulated["output_tail"])
        require((root/VALID).read_bytes()==(hub/VALID).read_bytes() and (root/GEN).read_bytes()==(hub/GEN).read_bytes(),
                'Hub program changed')
        generated=[]
        for name in GENERATED:
            data=(root/name).read_bytes()
            original=(hub/name).read_bytes()
            generated.append(dict(path=name,bytes=len(data),sha256=digest(data),base_sha256=digest(original),changed=original!=data))
            dst=destination/'check-only'/name
            dst.parent.mkdir(parents=True,exist_ok=True)
            dst.write_bytes(data)
        require(set(projected['changed'])=={x['path'] for x in generated if x['changed']},'Generated changes disagree')
    report={"pass":True,"local_only":True,"skipped":False,"baseline":baseline,"simulated":simulated,
            "base_commit":BASE,"card_only":direct,"branch_order":"Simulated independent branch added before and after the primary update. Same legacy record in both orders. A missing ar-classical slot was rejected.",
            "negative_control":"One-byte PDF size discrepancy rejected during release selection",
            "anonymous_public_readback":{"status":"NOT RUN","reason":"Local stage only. No public upload or retrieval."},
            "live_generation":{"status":"NOT RUN","reason":"The publisher runs the full generator and all --check after publication with GitHub data."},
            "offline_projection":{"source":"Legacy card and staged release sizes and digests. All unrelated data held at the supplied snapshot.",
                                  "original_reproduced":old_check,"projection":projected,"repeat":repeat,"stage_date":DAY,
                                  "generator_sha256":GENDIGEST,"validator_sha256":VALIDDIGEST,"generated_check_only":generated},
            "changed_paths":[LEGACY],"readback_rel":RECEIPT,"final_inputs":out is None,
            "patch":"HUB.patch","patch_sha256":digest(diff),"patch_bytes":len(diff),
            "card_before_sha256":digest((hub/LEGACY).read_bytes()),"card_after_sha256":digest(card),
            "patch_round_trip":"Restored original card bytes, then reapplied and validated",
            "staging_adapter_sha256":digest(Path(__file__).read_bytes()),"original_packager_sha256":digest(SOURCE.read_bytes()),
            "node":command(None,"node","--version").decode().strip()}
    destination.mkdir(parents=True,exist_ok=True)
    (destination/"HUB.patch").write_bytes(diff)
    write(destination/"VALIDATION.json",report)
    write(destination/"readback_preview.json",evidence)
    (destination/"README.md").write_text(f"""# Arabic catalogue card

Apply only `HUB.patch` with `git apply` against hub `{BASE}`. It changes only `{LEGACY}`. The two Modern Standard Arabic PDF readers, in international and Machrek digits, precede the editable ZIP. The earlier {PREV} formats remain together, including all three EPUBs. The release selection names the evidence path that the publisher will populate.

## Local verification

The patch was applied in reverse and then forward. The unmodified `node scripts/validate-site.mjs` passed on the supplied tree, after the card change alone and after the offline projection. See `VALIDATION.json` for all three results, file identities and the projection inputs.

The offline check assembled the shared Arabic legacy source with the hub's registry reader and exercised the generator's release selection and rendering functions against the staged filenames, sizes and digests. It held unrelated releases and textbook sections at the supplied snapshot. This reproduced the seven original files before the change and reproduced the projected files on a second run. A one-byte change in the supplied PDF size was rejected by the generator's selection rule.

## Generated comparisons only

Do not apply or commit the files under `check-only/`. They show the expected generated catalogue, using {DAY} as the local stage date. Real release time, asset metadata and intervening publications may differ. The generator also updates two HTML release lists. The validator and generator have no edits.

""" + ''.join(f"- `{x['path']}` ({'changed' if x['changed'] else 'identical'})\n" for x in generated)+f"""
## Combining the Arabic releases

The current primary selection names Modern Standard Arabic on the main branch. Keep `release_discovery` at `accepted-only`. Each edition has a separate key under `arabic_editions`, mirrored in `release_selection.arabic_editions`. A simulated independent classical slot gave identical full card data when added before and after this Modern Standard update. The check also rejected a missing classical slot.

When Modern Standard Arabic is first, update the classical slot later with its verified tag, release URL, evidence, profiles, credits and downloads. Include the classical profiles in the shared profiles, add the separately labelled download group with `arabic_branch` set to `ar-classical`, and update the related-edition link. Retain both Modern Standard readers, their primary selection and the historical groups.

When classical Arabic is first, retain the primary selection and the first three historical groups. Add the new classical group after those groups, along with its own nonhistorical slot. Before applying the Modern Standard update, regenerate its diff from that current hub with `preview(commit,pdfs,archive,hub=current_hub_path)`. The adapter preserves the independent slot and group. Do not apply the base patch over another branch’s update.

## At publication

`readback_preview.json` describes local bytes and a local commit. Keep it outside the hub. No public download, GitHub generation or deployment was performed. Use the published tag commit for source verification. A new Git archive can change the ZIP digest. Reconcile the actual four file hashes and sizes with the release selection and verify the ZIP contents against FILE_LIST.tsv. Record genuine anonymous retrieval and the actual publication data at `{RECEIPT}`. Mark public source sync verified only after that check.

Regenerate with `node scripts/generate-catalogue.mjs all`, then run `node scripts/generate-catalogue.mjs all --check` and `node scripts/validate-site.mjs` on the publication tree.

CC BY 4.0
""",encoding="utf-8")
    return report
