# SPDX-License-Identifier: MIT
"""Update Arabic claims while keeping all existing events and prior editions."""
from edits import *
import datetime
from ledger import merge
S=D/'structure/current';P=D/'proposals';L=R/'releases/ar'
def update():
 cf=R/'CHECKS.tsv';ef=R/'CHECK_EVENTS.tsv'
 old={r['id']:list(r.values())for r in read(cf)};rows=old.copy()
 now=datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds')
 events=[];who='GPT-6 Astra, ChatGPT Pro mode, OLP_GEMINI_CONT'
 auto='computation or formal certificate';manual='targeted proof check'
 def add(key,kind,file,result,ev,why,how=auto):
  from supersede import initial
  if (R/'records/superseded/ar-initial/MOVED.tsv').exists() and initial(key):key='print-'+key
  from tree_archive import retire
  if (R/'records/superseded/ar-tables/MOVED.tsv').exists() and retire(key):key='tree-'+key
  i='ar-'+key
  v=[i,'ar',kind,file,result,ev,why]
  rows[i]=v
  if v!=old.get(i):events.append([i,now,who,how,result+' — '+why,ev])
 for i,r in enumerate(list(csv.reader((R/'records/INPUTS.tsv').open(),delimiter='\t')),1):
  n,b,h,status=r
  if not n.startswith('OLP_GEMINI_CONT_ar_repo.zip'):continue
  assert status=='verified'
  add('verified-'+str(i),'source stream',n,'pass','records/INPUTS.tsv row '+str(i)+' SHA-256 '+h,n+' matched the supplied inventory at '+str(int(b))+ ' bytes.')
 add('base','supplied inventory','3fb1de48cf72 with local changes','pass','records/TREES.log and records/INPUTS.tsv','The Arabic source manifest verifies all 18,028 files. Commit 725be39e8edc represents this exact working snapshot locally.')
 add('migration-before','preparation interrupted','layout/ar','finding','records/ar/MIGRATION.tsv','The first 469 positions were in place. At index 469 soundness-nd.tex still had its previous digest and slots 470 to 917 still had temporary names.')
 for i,r in enumerate(read(D/'MIGRATION.tsv'),469):
  n=r['destination']
  assert digest(original/n)==r['prepared_sha256']
  add('layout-'+str(i),'inherited layout completion',n,'pass','records/ar/MIGRATION.tsv '+r['staged']+' '+r['prepared_sha256'],f"{n} matches the prepared payload at operation {i}. "+('The earlier file only needed its canonical name.' if r['recovery']=='same bytes' else 'The old digest '+r['input_sha256'][:16]+' required the prepared replacement.'))
 add('privacy-before','asset preflight','supplied Arabic tree','fail','records/ar/asset_preflight/SUMMARY.json','The input scan flagged 141 assets for review, including possible paths, contacts, retired link fields and nested source archives. The input cannot ship without remediation.')
 add('prelim','structural triage','prepared tree','finding','records/ar/structure/base/SUMMARY.json','All 722 counterparts and the 734 import edges matched. The initial comparison flagged 347 formula files, 6 label files, 41 reference files and 12 structural outliers for individual review.')
 add('first','post-reversal triage','after A','finding','records/ar/structure/afterA/SUMMARY.json','The first 628 reverse edits left 315 formula files, 6 label files, 23 reference files and 12 structural outliers to inspect. Textual equivalents still contribute to these counts.')
 add('interim05','structural comparison','after first 1,343 Arabic edits','finding','records/ar/structure/interim05/SUMMARY.json','All 734 import edges remain present. Seven structural flags, 176 formula files, 11 reference files and five label files still require reconciliation or a documented account of equivalence.')
 add('payload05','intermediate file scan','608 new or modified payloads','pass','records/ar/payload05/SUMMARY.json','A recursive scan at the checkpoint 05 revision of the Arabic delta found no blocked fields, local paths or addresses among the 608 replacement files. Unchanged historical files are outside this intermediate check.')
 add('end05','structural comparison','after 1,503 edits','finding','records/ar/structure/end05/SUMMARY.json','The lambda and modal repairs reduced the unmatched files to 145 for formulas, four for labels and four for references. Six structural outliers remain to reconcile.')
 add('end05-scan','working delta inspection','618 Arabic files','pass','records/ar/payload05b/SUMMARY.json','Every member of the payload after the 484 review passed the privacy and field scans. Remaining inherited files are checked separately.')
 for r in read(D/'hunks/ENGLISH_FINDINGS.tsv'):
  h=hashlib.sha256((r['file']+r['lines']+r['problem']).encode()).hexdigest()[:14]
  add('en-'+h,'English source issue',r['file'],'finding',f"records/ar/hunks/ENGLISH_FINDINGS.tsv lines {r['lines']} {r['pull_request']}",r['problem']+' '+r['correction'],manual)
 add('scoring','November synchronization','1,565 rows','pass','records/ar/sync/INITIAL.tsv','All rows have separate old and new scores. Of 652 applied edits, 542 scored for their newer reading, 79 were ambiguous, 5 scored for the predecessor and 26 matched comments. These are screening results only.')
 add('passages','Arabic source replay','content/','pass','records/ar/REPLAY.tsv and scripts/ar/batches.txt',(D/'REPLAY.log').read_text().strip())
 for r in read(R/'REPAIR.tsv'):
  if r['edition']!='ar':continue
  add('edit-'+r['id'][3:],'text change',r['file'],'pass',r['evidence']+' '+r['passage']+' '+r['id'],r['reason']+' Arabic line '+r['line_at_edit']+' at '+r['id']+'.',manual)
 a,b=read(L/'REPO_DELTA.tsv'),read(L/'FILE_LIST.tsv')
 add('payload','repository reconstruction','current Arabic working tree','pass','releases/ar/REPO_DELTA.tsv and releases/ar/FILE_LIST.tsv',f"Applying the {len(a)} delta entries, including {sum(r['change']=='deleted'for r in a)} removals, reproduces all {len(b)} listed SHA-256 digests from the supplied working tree.")
 for k,why in {'source':'Review the remaining divergent passages, November edits, open proposals, errata and accepted serial and cumulative changes.','build':'Source comparison and the accepted dependency refresh must precede all three Arabic readers and the standalone jobs.','pages':'The page and proof-ending checks need stable Arabic PDFs and their final logs.','credits':'The Arabic credit records and the current-file sweep follow the reader review.','assets':'Investigate the preflight flags and inspect every member of the final Arabic distribution.','hub':'The joint Arabic card needs exact release assets, byte counts and a validated local preview.','package':'No Arabic stage can be certified before its layout, reviews, checksums and rehearsal are complete.'}.items():
  if 'ar-'+k not in old:add(k,'release requirement',k,'pending','PROGRESS.md, Modern Standard Arabic',why)
 from source_checks import more
 more(add,manual)
 from trials_more import claims
 claims(add,manual)
 from wrapper_recovery import claim
 claim(add)
 from second_rebuild import claim as citecheck
 citecheck(add)
 from readerstat import audit
 audit(add,manual)
 from readerstat import bibliography
 bibliography(add)
 from late_trial import register
 register(add)
 from print_claims import claims as print_claims
 print_claims(add,manual)
 from print_claims import passes
 passes(add,manual)
 from impact_claims import impact
 impact(add,manual)
 from tree_claims import claims as paired
 paired(add,manual)
 from final_claims import claims as release_claims
 release_claims(add,manual)
 from compare_claims import verify
 verify(add,manual)
 assert len(set(v[-1] for v in rows.values()))==len(rows)
 dump(cf,'id edition check target result evidence reason'.split(),rows.values())
 with ef.open('a') as f:csv.writer(f,delimiter='\t').writerows(events)
 print('Claims',len(rows),'new events',len(events),'English findings',merge())
if __name__=='__main__':update()
