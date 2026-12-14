# SPDX-License-Identifier: MIT
"""Offline adapter for the supplied Persian package_fa_release.py stage function.
No publication path is exposed. Run with 'source', 'check' or 'stage' from the
shared parent of run, inputs, work, depot, src and trees.
"""
from pathlib import Path
import importlib.util,sys,os,subprocess,hashlib,json,csv,shutil,zipfile,datetime,types
sys.dont_write_bytecode=True
sys.path.insert(1,'run/scripts')
from restore_c2 import rows,sha
import credits
from reader_common import save,load
SCRIPTS=Path('run/scripts')
RECORD=Path('run/records/fa');ROOT=Path('work/locale/fa')
OUT=Path('run/releases/fa');ASSETS=OUT/'assets';BASE='345caf02a7da3a979298fa562dc992af15712a0d'
SOURCE=Path('src/fa/package_fa_release.py')
assert __debug__ and sha(SOURCE)=='eacc8b9020a60bd4d1b14aa332c8b52ac10fffbeb8d1c6f7fb438b7c35dc04cb'
spec=importlib.util.spec_from_file_location('package_fa_release',SOURCE)
mp=importlib.util.module_from_spec(spec);spec.loader.exec_module(mp)
mp.PUB=mp.LOC=ROOT.resolve()
mp.TOOLS=Path('src/tools').resolve()
mp.STG=OUT;mp.ASSETS=ASSETS.resolve();mp.WORK=Path('fa_temp/stage')
mp.GATE=SCRIPTS/'fa/fa_asset.py';mp.BASE_COMMIT=BASE;mp.TAG=credits.TAG
mp.DEBUG={'metrics':OUT/'builds/debug/GATES.json','records':OUT/'PAGE_RECORDS_debug.tsv'}
mp.VERIFICATION_EXTRA=RECORD/'EXTRA.json'
targets=['complete','debug','sets','basics']
def require(ok,msg):
 if not ok:raise AssertionError(msg)
def measure(t):
 subprocess.run(['bash',str(SCRIPTS/'resources.sh'),'Persian '+t],check=True)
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

def source():
 global files,blobs,history
 assert not git('remote') and git('branch','--show-current')=='main'
 history=git('rev-list','--reverse','HEAD').splitlines()
 assert len(history)in (1,2) and git('show','-s','--format=%s',history[0])=='Input tree '+BASE
 start=manifest(Path('depot/fa/FILE_LIST.tsv'),'repo/')
 tree=Path('trees/fa')
 assert len(start)==1088 and list_tree(tree)==start.keys()
 files=manifest(OUT/'FILE_LIST.tsv');blobs={};initial={}
 assert list_tree(ROOT)==files.keys()
 for p,e in start.items():
  h,b=hash_file(tree/p);assert h==e,p
  initial[p]=b
 assert tracked(history[0])==initial
 for p,e in files.items():
  h,b=hash_file(ROOT/p);assert h==e,p
  blobs[p]=b
 changed={k for k in initial.keys()|blobs.keys() if initial.get(k)!=blobs.get(k)}
 delta=rows(OUT/'REPO_DELTA.tsv')
 assert changed=={x['path'] for x in delta}and len(delta)==len(changed)
 assert list_tree(OUT/'repo')==changed&files.keys()
 for r in delta:
  n=r['path']
  assert start.get(n,(0,''))[1]==r['sha256_before'] and files.get(n,(0,''))[1]==r['sha256_after'] and r['reason'].strip()
  if n in files:assert sha(OUT/'repo'/n)==files[n][1]
 assert mp.carried_counts()==(1286,400)
 inv=rows(RECORD/'structure/current/INVENTORY.tsv')
 assert len(inv)==722 and all(x['fa_sha256']==files[x['file']][1] and sha(Path('trees/en')/x['file'])==x['en_sha256'] for x in inv)
 live=rows(ROOT/'STATUS.tsv')
 assert len(live)==722 and all(r['translation_sha256']==files[r['path']][1] for r in live)
 assert len(rows(Path('run/ENGLISH_HUNKS_fa.tsv')))==551
 assert len(rows(RECORD/'structure/current/RESULTS.tsv'))==2166
 assert all(x['unexplained']=='0'for x in rows(RECORD/'structure/current/RESULTS.tsv'))
 print('Verified baseline, Git and overlay',len(start),len(files),len(changed))
 return dict(base=BASE,input_files=len(start),files=len(files),delta=len(changed),mismatches_vs_locale=0,
             input_manifest=sha(Path('depot/fa/FILE_LIST.tsv')),release_manifest=sha(OUT/'FILE_LIST.tsv'))
def verify_inputs(t,b,g):
 tc=RECORD/'toolchain'
 f=load(tc/f'FONT_FAMILIES_{t}.json')
 assert (f['target'],f['pdf_sha256'],f['log_sha256'])==(t,g['pdf_sha256'],g['saved_log_sha256'])
 assert f['named_family_changes']==f['explicit_DejaVu_requests']==0
 assert f['configuration_sha256']==files['open-logic-config.sty'][1] and f['preamble_sha256']==files['open-logic-layout-preamble.tex'][1]
 assert f['request_sha256']==sha(tc/f'FONT_REQUESTS_{t}.tsv')and f['files_sha256']==sha(tc/f'FAMILY_FILES_{t}.tsv')
 for q in f['shape_warnings']:
  assert 'Scheherazade'in q['request'] and q['request'].rsplit('/',2)[0]==q['used'].rsplit('/',2)[0]
 a=load(b/'RECORDER.json')
 assert (a['target'],a['log_sha256'],a['fls_sha256'],a['source_pdf_sha256'])==(t,g['original_log_sha256'],g['recorder_sha256'],g['source_pdf_sha256'])
 for k in ('input_binding','reader_units','engine_font'):
  assert sha(tc/((k.upper()+('S'if k=='engine_font'else''))+'_'+t+'.tsv'))==a[k+'_sha256']
 binding=rows(tc/f'INPUT_BINDING_{t}.tsv')
 seen=set()
 for x in binding:
  n=x['project_path_or_font']
  if x['scope']=='accepted':assert sha(Path('trees/en')/n)==x['sha256'],n
  elif x['scope']=='locale':
   assert files[n][1]==x['sha256'],n
   seen.add(n)
 inv={x['file']:x for x in rows(RECORD/'structure/current/INVENTORY.tsv')}
 u=rows(tc/f'READER_UNITS_{t}.tsv')
 assert len(u)==len({x['path'] for x in u})==a['coverage_units']=={'complete':722,'debug':688,'sets':7,'basics':1}[t]
 for x in u:
  n=x['path']
  assert n in seen and int(x['recorder_reads'])>0 and x['unit']==inv[n]['unit']
  assert x['edition_sha256']==files[n][1] and x['english_sha256']==inv[n]['en_sha256']
 assert {x['path']for x in u}==set(inv)&seen
 return dict(units=len(u),font_family_changes=f['named_family_changes'],same_family_warnings=len(f['shape_warnings']),
       recorder_report=sha(b/'RECORDER.json'),family_report=sha(tc/f'FONT_FAMILIES_{t}.json'))
def reader(t):
 b=OUT/'builds'/t
 details=load(b/'READER_CHECKS.json');g=load(b/'GATES.json');n=load(b/'NATIVE.json')
 if t in ('complete','debug'):
  folder=RECORD/'table_trials/release'/t
  z=load(folder/'TEST.json')
  assert z['physical_header_matches']and z['physical_rows_match']and z['numeric_source_check']
  assert z['pdf_sha256']==g['pdf_sha256'] and z['source_sha256']==files[z['source']][1]
  assert z['values_sha256']==sha(folder/'VALUES.tsv')and z['crop_sha256']==sha(folder/'TABLE.png')
  assert (b/Path(g['pdf']).with_suffix('.log')).read_text().count('OLP-FA-TRUTH-HEADING=source-order')==1
 cert=verify_inputs(t,b,g)
 assert details['target']==t and details['status']=='pass' and g['automatic_gate'] and g['olp_links_pass']
 assert all(not g[key]for key in 'tex_errors missing_character undefined_ref undefined_citation duplicate_label need_rerun over_2pt notdef raw_markers empty_pages ascii_udf'.split())
 assert g['overfull_max_pt']<=2 and g['pages']==g['log_pages']==details['pages']==details['reviewed_pages']
 assert details['proof_starts']==details['left_endings'] and not details['right_endings'] and not details['unresolved_diagram_contacts']
 assert details['ink_geometry']['all_glyphs_covered_and_foreign_ink_disjoint']
 assert n['sha256']==g['source_pdf_sha256']==details['source_pdf_sha256']
 assert g['pdf_sha256']==details['pdf_sha256']==sha(b/g['pdf'])
 assert sha(b/'NATIVE.json')==g['native_record_sha256'] and sha(b/'build-input.tsv')==g['build_manifest_sha256']
 assert sha(b/Path(g['pdf']).with_suffix('.log'))==g['saved_log_sha256']
 for k,h in details['reports'].items():assert sha(Path('run')/k)==h,k
 for s in (b/'build-input.tsv').read_text().splitlines():
  h,p=s.split('  ',1);p=p.removeprefix('./')
  assert files[p][1]==h,(t,p)
 a=rows(OUT/f'PAGE_RECORDS_{t}.tsv');v=rows(b/'PAGE_HEALTH.tsv');z=rows(b/'IDENTITY.tsv')
 assert g['pages']==len(a)==len(z)==len(v)
 for j,(r,h,i) in enumerate(zip(a,v,z,strict=True),1):
  assert r['page']==h['page']==i['page']==str(j) and r['edition']=='fa'
  assert r['pdf_sha256']==i['pdf_sha256']==g['pdf_sha256'] and r['verdict']=='pass' and r['observations'].strip()
  assert r['image_sha256']==h['image_sha256']==i['image_sha256'] and int(h['ink_pixels'])>0
  assert sha(b/'view'/f'{j:04d}.png')==i['image_sha256'] and i['native_pdf_sha256']==g['source_pdf_sha256']
  assert h['notdef']==h['raw_markers']=='0'
 print(t,'verified',len(a),'pages and',len(details['reports']),'reports')
 return {**g,**cert,'pages_reviewed':len(a),'left_endings':details['left_endings'],'right_endings':0,'rule_groups':details['rule_groups'],
         'numbered_rule_labels':details['numbered_rule_labels'],'implication_arrows':details['implication_arrows'],
         'review_sha256':details['page_records_sha256'],'reader_checks_sha256':sha(b/'READER_CHECKS.json')}
def commit_local(msg):
 (OUT/'COMMIT_MESSAGE.txt').write_text(msg,encoding='utf8')
 if len(history)==1:
  git('add','--all','--force','--','.')
  assert tracked(git('write-tree'))==blobs
  git(*mp.IDENT,'commit','--quiet','--no-gpg-sign','--cleanup=verbatim','-F',str((OUT/'COMMIT_MESSAGE.txt').resolve()))
 commit=git('rev-parse','HEAD')
 assert git('show','-s','--format=%P',commit)==history[0] and tracked(commit)==blobs
 assert git('show','-s','--format=%B',commit)==msg.strip() and not git('status','--porcelain')
 return dict(commit=commit,reused=len(history)==2,diff_shortstat=git('diff','--shortstat',history[0],commit),
             tracked_files=len(files),removed_blocking_legacy_files=[])
def pdfs(placeholder):
 assert placeholder is False
 g=jobs['complete'];source=OUT/'builds/complete'/g['pdf'];dest=ASSETS/mp.PDF_NAME
 shutil.copyfile(source,dest)
 assert sha(dest)==g['pdf_sha256']
 return {'complete':dict(staged=True,asset=mp.PDF_NAME,bytes=dest.stat().st_size,sha256=sha(dest),pages=g['pages'],
                         visual_records_rows=g['pages_reviewed'],metrics=g,final=True)},True
def gate(paths,jsonout):
 folder=RECORD/('assets'if len(paths)>1 else 'notes')
 totals,assets=scan(paths,folder)
 assert all(x['result']=='pass' for x in assets)
 info={'pass':True,'counts':totals,'record_doi_files':[r['member']for r in rows(folder/'RECORD_DOI.tsv')]}
 save(jsonout,info)
 return info
def hub(commit,pdf,archive,num,final):
 import hub_fa as u
 assert num==1286 and final
 verify_zip(commit,files)
 measure('offline hub projection from a5d32002')
 z=u.preview(commit,pdf['complete'],archive)
 assert z['pass'] and z['card_only']['pass'] and z['simulated']['pass']
 folder=OUT/'hub'
 import tempfile
 with tempfile.TemporaryDirectory(dir='runtime')as tmp:
  path=Path(tmp)/u.LEGACY;path.parent.mkdir(parents=True)
  shutil.copyfile(u.HUB/u.LEGACY,path)
  subprocess.run(['git','apply','-'],cwd=tmp,input=(folder/'HUB.patch').read_bytes(),check=True)
  assert sha(path)==z['card_after_sha256']
  z['card_text']=path.read_text()
 z['simulated']['entry_text']=json.dumps(next(x for x in load(folder/'check-only'/u.CAT)['editions']if x['id']==u.ID),ensure_ascii=False)
 z['validate_added']='\n'.join(v[1:]for v in (folder/'VALIDATOR_COMPATIBILITY.patch').read_text().splitlines() if v.startswith('+')and not v.startswith('+++'))
 return z
def stage():
 import wording
 measure('run supplied stage with verified readers')
 assert datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%d')==mp.TAG[-8:]
 subprocess.run([sys.executable,'-B','run/scripts/fa_proposals.py','--verify'],check=True)
 subprocess.run([sys.executable,'-B','run/scripts/fa/credits.py','--verify'],check=True)
 save(mp.VERIFICATION_EXTRA,{'verified_pages':{t:v['pages_reviewed']for t,v in jobs.items()}})
 mp.ensure_base_crlf=lambda:history[0]
 mp.refresh_layout=lambda base:layout
 mp.update_docs=lambda n:[r['path']for r in rows(RECORD/'CREDIT_EDITS.tsv')]
 mp.sync_publish_repo=commit_local
 mp.in031_gate=lambda:{'pass':True,'files':722,'tests':2166,'unexplained':0,'results_sha256':sha(RECORD/'structure/current/RESULTS.tsv')}
 mp.stage_pdfs=pdfs;mp.hub_stage=hub;mp.zenodo_gate=gate
 for key in ['in031_sentences','wording_audit','commit_message','release_notes']:setattr(mp,key,getattr(wording,key))
 assert mp.stage(types.SimpleNamespace(placeholder_pdfs=False))==0
 result=load(OUT/'DRYRUN_SUMMARY.json')
 assert result['final'] and result['gates_green'] and result['pdfs_final']
 result.update(readers={t:jobs[t]for t in targets[:2]},standalone={t:jobs[t] for t in targets[2:]},
               synthetic_base_commit=history[0],input_history='Single local base made from the 1,088 verified files in the supplied archive. No remote configured.',
               stage_source_sha256=sha(SOURCE),adapter_sha256=sha(Path(__file__)),
               publication={'status':'NOT RUN','reason':'Offline stage only. Publishing, live GitHub generation and public retrieval belong to the release coordinator.'})
 save(OUT/'DRYRUN_SUMMARY.json',result)
 (OUT/'RELEASE_TAG.txt').write_text(mp.TAG+'\n')
 verify_zip(result['commit_sha'],files)
 assert set(p.name for p in ASSETS.iterdir())==set(x['name'] for x in result['assets'])
 subprocess.run(['sha256sum','--check',mp.SUMS_NAME],cwd=ASSETS,check=True)
 subprocess.run([sys.executable,'-B','run/scripts/check_distribution.py','run','fa'],check=True)
if __name__=='__main__':
 command=sys.argv[1]
 assert command in ('source','check','stage','small')
 layout=source()
 if command!='source':jobs={t:reader(t) for t in (targets[2:]if command=='small'else targets)}
 if command=='stage':stage()
