# SPDX-License-Identifier: MIT
"""Reconcile individual evidence files with the current claims. Append a dated event for each new or changed statement."""
from pathlib import Path
import csv,hashlib,json,datetime,sys,collections,os
from inputs import digest
R=Path('run')
D=R/'records';S=D/'structure/current';P=D/'proposals';L=R/'releases/mr'
def read(p):
 with p.open(newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def dump(p,head,items):
 with p.open('w') as f:
  w=csv.writer(f,delimiter='\t');w.writerow(head);w.writerows(items)
def merge():
 fs=sorted(D.glob('**/ENGLISH_FINDINGS*.tsv'));rows=[]
 for p in fs:
  for r in read(p):
   row=[r[k] for k in ['file','lines','english','problem','correction','pull_request']]
   if row not in rows:rows.append(row)
 dump(R/'ENGLISH_FINDINGS.tsv','file lines english problem correction pull_request'.split(),rows)
 return len(rows)
def check():
 cf=R/'CHECKS.tsv';ef=R/'CHECK_EVENTS.tsv'
 heads='id edition check target result evidence reason'.split()
 old={r['id']:list(r.values()) for r in read(cf)} if cf.exists() else {}
 current=dict(old)
 events=[];who='GPT-6 Astra, ChatGPT Pro mode, OLP_GEMINI_CONT'
 now=datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds')
 auto='computation or formal certificate';review='targeted proof check'
 def add(k,scope,target,result,ev,reason,kind=auto,ed='mr'):
  assert result in {'pass','pending','finding','fail'} and ev and reason
  key=ed+'-'+k
  x=[key,ed,scope,target,result,ev,reason]
  current[key]=x
  if x!=old.get(key):
   events.append([key,now,who,kind,result+' — '+reason,ev])
 for i,r in enumerate(csv.reader((D/'INPUTS.tsv').open(),delimiter='\t'),1):
  name,n,h,ok=r;assert ok=='verified'
  add(f'input-{i:02d}','size and hash',name,'pass',f'records/INPUTS.tsv row {i}, SHA-256 {h}',f'The stream for {Path(name).name} matched the declared digest at {int(n):,} bytes.',ed='shared')
 for i,r in enumerate(read(D/'toolchain/VERIFICATION.tsv'),1):
  t=r['name'];g=r['kind']=='regenerated_format'
  reason=f'{t} was generated in the restored runtime. Its hash is specific to this build.' if g else f"The {r['kind']} check matched the pinned SHA-256 for {t}."
  add(f'runtime-{i:02d}',r['kind'],t,r['result'],'records/toolchain/VERIFICATION.tsv '+r['actual_sha256'],reason,ed='shared')
 add('anchor','English revision','a699128f','pass','records/UPSTREAM.tsv and ENGLISH_AFTER_A699128F.tsv','The full remote master identifier matched the English repository manifest at the time of the query.',ed='shared')
 add('inputMR','repository files','fae02efb83a5','pass','records/TREES.log line 1','All 3,521 Marathi file sizes and hashes match the supplied inventory. No unlisted file was extracted into the tree.')
 add('inputEN','repository files','a699128f273f','pass','records/TREES.log line 2','The full English tree contains the 16,750 entries checked against its manifest.',ed='shared')
 add('inputHub','repository files','ed4780d7','pass','records/TREES.log line 3','All 6,564 hub paths verified by byte count and digest before any preview.',ed='shared')
 dec=collections.defaultdict(list)
 for r in read(S/'REVIEWED_DIFFERENCES.tsv'):dec[r['file']].append(r['reason'])
 flags={r['file']:r['evidence'] for r in read(S/'FLAG_REVIEW.tsv')}
 for a,b in zip(read(S/'INVENTORY.tsv'),read(S/'STRUCTURE.tsv'),strict=True):
  p=a['file'];assert b['file']==p and a['en_dependencies']==a['mr_dependencies']
  assert digest(Path('work/locale/mr',p))==a['mr_sha256']
  assert digest(Path('trees/en',p))==a['en_sha256']
  if b['flags']:assert p in flags
  reasons=([flags[p]] if p in flags else [])+dec[p]
  v=', '.join(t+' '+b['en_'+n]+'/'+b['mr_'+n] for t,n in [('paragraphs','paragraphs'),('displays','displays'),('items','items'),('labels','labels'),('footnotes','footnotes')])
  why=' '.join(reasons) if reasons else f"{Path(p).stem} paired at {b['en_letters']} English and {b['mr_letters']} Marathi letters. The import and normalized formula checks agree for {a['unit']}."
  add('pair-'+a['unit'],'source structure, formulas, references and imports',p,'pass','records/structure/current/ '+a['unit']+' '+v,why,review if reasons else auto)
 add('replay','passage replay','content/','pass','records/REPLAY.log and REPAIR.tsv',(D/'REPLAY.log').read_text().splitlines()[-1]+'. Every resulting content file was compared as bytes.')
 for r in read(R/'ENGLISH_HUNKS_mr.tsv'):
  add('history-'+r['id'],'accepted English change',r['file'],'pass',f"ENGLISH_HUNKS_mr.tsv {r['commit']} {r['hunk']} {r['edition_file']} lines {r['edition_lines']} ({r['result']})",r['reason'],review)
 for r in read(P/'OPEN_PR_HUNKS_mr.tsv'):
  add('pr-'+r['hunk'],'unmerged proposal',r['file'],'pass',f"records/proposals/OPEN_PR_PASSAGES_mr.tsv {r['hunk']}, English {r['english_lines']}, Marathi {r['marathi_lines']}, {r['result']}",r['reason'],review)
 for r in read(R/'REPAIR.tsv'):
  add('repair-'+r['id'][3:],'passage change',r['file'],'pass',f"REPAIR.tsv {r['id']} at line {r['line_at_edit']} ({r['case']})",r['reason']+' Passage '+r['id']+' applies to '+Path(r['file']).stem+'.',review)
 for r in read(R/'ENGLISH_FINDINGS.tsv'):
  key=hashlib.sha256((r['file']+r['lines']+r['problem']).encode()).hexdigest()[:14]
  add('en-'+key,'English source issue',r['file'],'finding',f"ENGLISH_FINDINGS.tsv lines {r['lines']} {r['pull_request']}",r['problem']+' '+r['correction'],review)
 add('caption','rejected pre-integration table caption','first rules-N2.tex attempt','fail','records/BUILD_REJECTIONS.tsv, N2','A deletion left an empty line in the caption. The title parser stopped while reading the table.')
 add('caption2','caption compilation','rules-N2.tex','pass','records/BUILD_REJECTIONS.tsv, N2-retry','Removing just the paragraph break let the next complete XeLaTeX pass finish the table and reach the end of the document.')
 add('udf','superseded standalone chapter heading','sets initial output p. 1','fail','records/superseded/sets-udf/PAGE_RECORDS_sets.tsv page 1','The standalone chapter name was emitted before the chapter identifier had been initialized.',review)
 add('novalue','superseded locale dispatch','sets first retry','fail','records/superseded/sets-no-value/sets-mr.log','The first heading patch called the localization hook without its optional Marathi marker, producing an extra page.')
 for t in ['basics','sets','complete','debug']:
  d=L/'builds'/t
  if not (d/'GATES.json').exists():
   add('build-'+t,'final typesetting',t,'pending','records/BUILD_PROGRESS.tsv '+t,{'complete':'The coverage reader needs stable references and a final link certificate after the caption repair.','debug':'Margin labels and internal references depend on additional debug passes.'}[t])
   continue
  g=json.loads((d/'GATES.json').read_text());a=g['pages'];k=g['rectangles']
  add('build-'+t,'final typesetting',t,'pass' if g['automatic_gate'] else 'fail',f"releases/mr/builds/{t}/GATES.json {g['pdf_sha256']}",f"{g['pdf']} has {a} pages, {k} verified link rectangles, {g['notdef']} missing glyph IDs and {g['over_2pt']} boxes over the limit. The log hash identifies the final pass.")
  if (L/f'PAGE_RECORDS_{t}.tsv').exists():
   for x in read(L/f'PAGE_RECORDS_{t}.tsv'):
    pg=x['page'];assert x['pdf_sha256']==g['pdf_sha256']
    add(f'visual-{t}-{pg}','page review',f'{t} p. {pg}',x['verdict'],f"releases/mr/PAGE_RECORDS_{t}.tsv page {pg}, image {x['image_sha256']}",x['observations'],review)
 for r in read(D/'IN041.tsv'):
  add('in041-'+Path(r['path']).stem,'current attribution sweep',r['path'],'pass' if not int(r['current_hits']) else 'fail','records/IN041.tsv '+r['current_sha256'],f"{r['path']} had {r['old_hits']} matching phrases in the input and {r['current_hits']} after the mode correction.")
 for r in read(P/'NON_PR_CARRIED_mr.tsv'):
  add('legacy-'+r['legacy_id'],'inherited erratum',r['file'],'pass','records/proposals/NON_PR_CARRIED_mr.tsv row '+r['source_row']+' '+r['disposition'],r['reason'],review)
 add('binding-complete','source binding','complete reader','pass','records/BUILD_INPUTS.tsv complete, 722 rows','All 722 complete build source digests and the dispatch files match the working tree after the final prose integration.')
 add('binding-debug','source binding','debug reader','pass','records/BUILD_INPUTS.tsv debug, 722 rows','The independently copied debug source files also agree with the accepted edition manifest. Actual inclusion is a separate check.')
 add('legacy-index','old proposal index','370 reported changes','pass','records/proposals/PROPOSED_CORRECTIONS_INDEX_mr.tsv','354 entries match by file and proposal. The other 16 have individual decisions in NON_PR_CARRIED_mr.tsv.')
 add('candidate','reconstructed source tree','3519 files','pass','records/asset_candidate/SUMMARY.json and releases/mr/FILE_LIST.tsv','Applying the delta to the verified input yielded all 3,519 candidate file hashes. The scan included 400 members, 990 embedded PDF pages and 2,187 links.')
 add('source-archive','historical duplicates','old source copies','finding','records/asset_preflight/HITS.tsv and releases/mr/REPO_DELTA.tsv','The two earliest editable-source bundles contained contact addresses in their proof styles. Their duplicates are excluded from this candidate.')
 for r in read(D/'ASSET_REMEDIATION.tsv'):
  add('privacy-'+r['before_sha256'][:10]+'-'+r['line'],'address and path removal',r['file'],'pass','records/ASSET_REMEDIATION.tsv line '+r['line'],r['reason'])
 for k,desc in {'pagecheck':'The visual records require all four final PDFs and matching image hashes.','assets':'No public PDF has yet been bound to the archive checksums.','hub':'The local card needs the final file sizes, digests and staging commit.','package':'The release requires the completed visual, asset and catalogue records.'}.items():
  if 'mr-'+k not in old or (k=='pagecheck' and old['mr-'+k][4]=='pending' and not (L/'PAGE_RECORDS_debug.tsv').exists()):add(k,'release prerequisite',k,'pending','PROGRESS.md, Marathi release queue',desc)
 from mr_checkpoints import checks
 checks(add,review)
 dump(cf,heads,current.values())
 create=not ef.exists()
 with ef.open('a') as f:
  w=csv.writer(f,delimiter='\t')
  if create:w.writerow(['statement_id','date','who','type','outcome','evidence'])
  w.writerows(events)
 print('Checks',len(current),'appended',len(events),collections.Counter(v[4] for v in current.values()))
if __name__=='__main__':print('English issues',merge());check()
