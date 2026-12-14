# SPDX-License-Identifier: MIT
"""Update Pashto claims while keeping all existing events and prior editions."""
from edits import *
import datetime
from ledger import merge
S=D/'structure/current';P=D/'proposals';L=R/'releases/ps'
def update():
 cf=R/'CHECKS.tsv';ef=R/'CHECK_EVENTS.tsv'
 old={r['id']:list(r.values())for r in read(cf)};rows=old.copy()
 now=datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds')
 events=[];who='GPT-6 Astra, ChatGPT Pro mode, OLP_GEMINI_CONT'
 auto='computation or formal certificate';manual='targeted proof check'
 def add(key,kind,file,result,ev,why,how=auto):
  i='ps-'+key
  if i in old and old[i][3].startswith('Before implication repair, '):i='ps-pairs-'+key
  v=[i,'ps',kind,file,result,ev,why]
  rows[i]=v
  if v!=old.get(i):events.append([i,now,who,how,result+' — '+why,ev])
 add('base','supplied inventory','3d1bd1743d77','pass','records/TREES.log row 4 and records/INPUTS.tsv','The input archive and all 4,452 path, size and digest triples match. Local commit 88b2ca4297f6 represents the submitted tree.')
 add('vendored','accepted dependencies','upstream/','pass','records/ps/ps_vendor.tsv','The supplied Pashto tree differed beyond newline encoding on 388 paths. Their replacements were read from the checked English sources.')
 add('privacy-before','asset preflight','supplied Pashto tree','fail','records/ps/asset_preflight/SUMMARY.json','There were 2,117 potential host paths and one address before classifying historical TeX annotations and repeated records.')
 add('privacy-after','asset remediation','intermediate working tree','pass','records/ps/asset_intermediate/SUMMARY.json and MATH_PATH_TEST.tsv','The new scan covered 4,452 files and 155 nested members. The seven colon-and-command matches were TeX in MathML annotations. No prohibited field, host path or address remained at this stage.')
 clean=collections.defaultdict(list)
 for r in read(D/'ASSET_REMEDIATION.tsv'):clean[r['file']].append(r)
 for f,values in clean.items():
  q=values[0]
  assert digest(root/f)==q['after_sha256']
  add('scrub-'+q['after_sha256'][:14],'historical asset cleanup',f,'pass','records/ps/ASSET_REMEDIATION.tsv '+q['after_sha256'],f+' retained its format after '+str(len(values))+' edits starting at line '+q['line']+'. '+q['reason'])
 add('credits','translator provenance','current Pashto documents','pass','records/ps/attribution/SOURCES.tsv and SUMMARY.json','The Pashto records separate units 1–311, 312–608 and the remaining translation from later synchronization and layout. Seven documents were updated. Five original README snapshots still match.',manual)
 add('in041','effort wording','Pashto current text','pass','records/ps/attribution/CURRENT_SWEEP.tsv','The active text had zero stale effort phrases on the initial pass. Four archived records are classified separately.')
 add('passages','source replay','content/','pass','records/ps/REPLAY.tsv, LABEL_ROUNDTRIP.tsv',(D/'REPLAY.log').read_text().strip())
 for r in read(R/'REPAIR.tsv'):
  if r['edition']!='ps':continue
  add('edit-'+r['id'][3:],'text change',r['file'],'pass',r['evidence']+' '+r['passage']+' '+r['id'],r['reason']+' Pashto line '+r['line_at_edit']+' at '+r['id']+'.',manual)
 for r in read(R/'ENGLISH_HUNKS_ps.tsv'):
  add('history-'+r['id'],'accepted English change',r['file'],'pass',f"ENGLISH_HUNKS_ps.tsv {r['commit']} {r['hunk']}, {r['edition_file']} lines {r['edition_lines']}",r['reason']+' Pashto history item '+r['id']+' — '+r['result']+'.',manual)
 for r in read(P/'OPEN_PR_HUNKS_ps.tsv'):
  add('pr-'+r['hunk'],'unmerged proposal',r['file'],'pass',f"records/ps/proposals/OPEN_PR_PASSAGES_ps.tsv {r['hunk']} English {r['english_lines']} Pashto {r['pashto_lines']}",r['reason']+' Pashto comparison '+r['hunk']+'.',manual)
 flags={r['file']:r['evidence'] for r in read(S/'FLAG_REVIEW.tsv')}
 refs=collections.defaultdict(list)
 for r in read(S/'REVIEWED_DIFFERENCES.tsv'):refs[r['file']].append(r['reason'])
 for a,b in zip(read(S/'INVENTORY.tsv'),read(S/'STRUCTURE.tsv'),strict=True):
  f=a['file'];u=a['unit']
  assert f==b['file'] and a['ps_sha256']==digest(root/f) and a['en_sha256']==digest(EN/f) and a['en_dependencies']==a['ps_dependencies'],f
  note=' '.join(([flags[f]] if f in flags else [])+refs[f])
  assert not b['flags'] or note
  add('pair-'+u,'structure and in_031',f,'pass','records/ps/structure/current/INVENTORY.tsv and STRUCTURE.tsv '+u+' '+a['ps_sha256'],f"{u} pairs {b['en_letters']} English letters with {b['ps_letters']} Pashto letters. {b['ps_items']} localized items, {b['ps_displays']} displays and {b['ps_footnotes']} footnotes. "+(note or 'The ordered mathematical and reference checks agree.'),manual if note else auto)
 for r in read(D/'sync/ENGLISH_FINDINGS_SYNC.tsv'):
  k=hashlib.sha256((r['file']+r['lines']+r['problem']).encode()).hexdigest()[:16]
  add('source-'+k,'English source discrepancy',r['file'],'finding','ENGLISH_FINDINGS.tsv '+r['lines']+' '+r['pull_request'],r['problem']+' '+r['correction']+' Identified in the Pashto synchronization.',manual)
 for r in read(D/'TRIALS.tsv'):
  add(r['id'],'superseded typesetting test',r['target'],r['result'],'records/ps/TRIALS.tsv '+r['id'],r['reason'])
 for t in ['basics','sets','complete','debug']:
  d=L/'builds'/t
  if not (d/'GATES.json').exists():continue
  g=json.loads((d/'GATES.json').read_text())
  assert digest(d/g['pdf'])==g['pdf_sha256'] and digest((d/g['pdf']).with_suffix('.log'))==g['saved_log_sha256']
  add(('current-build-' if t=='complete' else 'build-')+t,'PDF and log gates',g['pdf'],'pass' if g['automatic_gate'] else 'fail',str(d.relative_to(R))+'/GATES.json '+g['pdf_sha256'],f"{g['pdf']} has {g['pages']} pages and {g['rectangles']} link rectangles. Its final log records {g['missing_character']} missing characters and {g['over_2pt']} boxes over the limit. The PDF contains {g['raw_markers']} raw tokens.")
  if (L/f'PAGE_RECORDS_{t}.tsv').exists():
   for r in read(L/f'PAGE_RECORDS_{t}.tsv'):
    i=int(r['page'])
    assert digest(d/'view'/f'{i:04d}.png')==r['image_sha256'] and g['pdf_sha256']==r['pdf_sha256']
    add(('current-' if t=='complete' else '')+f'view-{t}-{i}','visual review',f'{t} p. {i}',r['verdict'],f"releases/ps/PAGE_RECORDS_{t}.tsv {r['image_sha256']}",r['observations'],manual)
  if t in ('basics','sets'):
   q=json.loads((D/'structure/qed'/t/'QED.json').read_text())
   assert q['pdf_sha256']==g['pdf_sha256']
   add('qed-'+t,'RTL proof endings',t,'pass',f'records/ps/structure/qed/{t}/QED.tsv','The standalone Basics section has no proof environment and no closing square.' if t=='basics' else 'The two closing squares on pages 7 and 8 have left edges at 72.486 points and no detected ink in the interiors or outer clear strips.',manual)
 for f in (R/'records/superseded/ps-color').glob('PAGE_RECORDS*.tsv'):
  for r in read(f):add('old-'+r['pdf']+r['page'],'superseded color review',r['pdf']+' page '+r['page'],r['verdict'],str(f.relative_to(R))+' '+r['image_sha256'],r['observations'],manual)
 from extra_checks import more
 from order_extra import additional
 additional(add,manual)
 from arrow_claims import claims as paired
 paired(add,manual)
 from output_checks import checks
 checks(add,manual)
 more(add,manual)
 assert len(set(v[-1] for v in rows.values()))==len(rows)
 dump(cf,'id edition check target result evidence reason'.split(),rows.values())
 with ef.open('a') as f:csv.writer(f,delimiter='\t').writerows(events)
 print('Claims',len(rows),'new events',len(events),'English findings',merge())
if __name__=='__main__':update()
