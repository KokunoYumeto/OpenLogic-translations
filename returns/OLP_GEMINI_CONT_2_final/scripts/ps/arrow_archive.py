# SPDX-License-Identifier: MIT
"""Reopen only the two Pashto book drivers, the links and the distribution they supply."""
from edits import *
import datetime,shutil
L=R/'releases/ps';sup=R/'records/superseded';dest=sup/'ps-pairs'
T=['complete','debug']
def archive():
 assert not dest.exists()
 old={r['path']:r for r in read(R/'FILE_LIST.tsv')}
 refs=read(sup/'ARCHIVE.tsv')
 plan=[L/n for n in 'RELEASE_DOSSIER.md DRYRUN_SUMMARY.json RELEASE_NOTES.md COMMIT_MESSAGE.txt RELEASE_TAG.txt asset_gate hub READER_INPUTS.tsv ALIAS_LINKS.tsv FILE_LIST.tsv REPO_DELTA.tsv'.split()]
 plan+=[D/n for n in 'layout_ps precommit asset_candidate views observations MARGIN_METRICS_debug.tsv RESTORE_TEST.tsv BUILD_INPUTS.tsv COMPLETE_INCLUSION.json ALIAS_LINKS.tsv attribution'.split()]
 for t in T:
  plan+=[L/'builds'/t,L/f'PAGE_RECORDS_{t}.tsv',D/'structure/qed'/t,D/f'PROOFTREES_{t}.tsv',L/'repo'/f'open-logic-{t}.tex']+list((D/'toolchain').glob('*_'+t+'.tsv'))
 events=[];now=datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds')
 new=[];names=[];jobs=[]
 for p in plan:
  assert p.exists(),p
  q=dest/p.relative_to(L) if p.is_relative_to(L) else dest/'records'/p.relative_to(D)
  jobs.append((p,q))
  for f in sorted(p.rglob('*')) if p.is_dir()else [p]:
   if not f.is_file():continue
   k=str(f.relative_to(R));h=digest(f);n=f.stat().st_size;host=''
   key=str((q/f.relative_to(p)).relative_to(sup))
   if f.suffix.lower() in ('.png','.jpg','.jpeg','.pdf'):
    assert old[k]['sha256']==h
    host='OLP_GEMINI_CONT_checkpoint_08';new.append([key,n,h,host])
   names.append([k,key,n,h,host])
 assert len(new)>1800
 for p in sorted((L/'assets').glob('*')):
  k=p.relative_to(R).as_posix();h=digest(p)
  assert old[k]['sha256']==h
  names.append([k,'as published in the earlier checkpoint only',p.stat().st_size,h,'OLP_GEMINI_CONT_checkpoint_08'])
 records=read(R/'CHECKS.tsv')
 for r in records:
  if r['edition']!='ps':continue
  k=r['id'][3:]
  if k in ('package','hub','reopen-complete','reopen-debug'):
   r['result']='pending'
   r['reason']={'package':'Withdraw the first stage. The seven numbered implications require new complete and diagnostic PDFs and a newly scanned source archive.','hub':'Rebuild the local catalogue card with the corrected complete reader and source archive.','reopen-complete':'Review the corrected ordinal and Hartogs implications on complete pages 706 and 724 and every changed image.','reopen-debug':'Check both corrected proofs on diagnostic pages 678 and 694 and review any other changed images.'}[k]
   r['evidence']='records/superseded/ps-pairs/MOVED.tsv and scripts/ps/linked-ps.tex'
  elif k.startswith(('current-view-complete-','view-debug-','current-build-','build-debug','qed-complete','qed-debug','qed-detail-','guard-complete','guard-debug','frames-complete','frames-debug','asset-','alias-','measurements-debug','tables-','proof-warning-','sheets-complete','sheets-debug','margins-complete','margins-debug','font-complete','font-debug','unicode-complete','unicode-debug','recorder-complete','recorder-debug'))or k in ('layout','final-tree','clean-restore','include')or k.startswith('delta-')and r['target'] in ['open-logic-complete.tex','open-logic-debug.tex']:
   r['target']='Before implication repair, '+r['target']
   r['reason']='Before the Pashto direction correction. '+r['reason']
   if k in ('current-view-complete-706','current-view-complete-724','view-debug-678','view-debug-694'):
    r['reason']+=' The arrow between numbered steps points from the conclusion to the premise.'
    r['result']='fail'
   r['evidence']=r['evidence'].replace('releases/ps/','records/superseded/ps-pairs/').replace('records/ps/','records/superseded/ps-pairs/records/')
  else:continue
  events.append([r['id'],now,'GPT-6 Astra, ChatGPT Pro mode, OLP_GEMINI_CONT','used and rechecked in this run',r['result']+' — '+r['reason'],r['evidence']])
 assert len({r['reason']for r in records})==len(records)
 for p,q in jobs:
  q.parent.mkdir(parents=True,exist_ok=True);p.rename(q)
 (L/'assets').rename(Path('psfix/earlier-assets'))
 for t in T:
  path=dest/f'PAGE_RECORDS_{t}.tsv';a=read(path)
  for i in ([706,724] if t=='complete'else [678,694]):
   r=a[i-1];assert int(r['page'])==i
   r['verdict']='fail'
   r['observations']+=' Reopened on the printed sequence of '+('five ordinal' if i in (706,678) else 'two Hartogs')+' implications. The references address the intended items, but they exchange places around the arrow.'
  dump(path,list(a[0]),[list(q.values()) for q in a])
 dump(dest/'MOVED.tsv','former_path receipt_path bytes sha256 prior_volume_series'.split(),names)
 dump(sup/'ARCHIVE.tsv','path bytes sha256 checkpoint'.split(),[list(x.values())for x in refs]+new)
 dump(R/'CHECKS.tsv',list(records[0]),[list(r.values())for r in records])
 with (R/'CHECK_EVENTS.tsv').open('a') as f:csv.writer(f,delimiter='\t').writerows(events)
 print('Superseded',len(events),'checks. Retained',len(names),'receipts.')
if __name__=='__main__':archive()
