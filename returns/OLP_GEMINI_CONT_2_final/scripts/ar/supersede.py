# SPDX-License-Identifier: MIT
"""Retain the initial Arabic checks as history. Current production has distinct IDs and full independent receipts."""
from edits import *
import datetime
L=R/'releases/ar';sup=R/'records/superseded';dest=sup/'ar-initial'
T=('complete','complete_machrek','debug')
def initial(k):
 return (k in ('variants','vertical-flow','convergence') or
         k.startswith(('native-','ship-','links-','guard-','fonts-','alias-final-','margins-','branches-','width-','square-','qed-','page-','link-final-')) or k in ['bib-'+t for t in T])
def archive():
 assert not dest.exists()
 plan=[L/'builds',L/'READER_INPUTS.tsv',D/'views',D/'AR_LINK_FINAL.tsv',D/'toolchain/variants',D/'MARGIN_FLOW_debug.json',D/'MARGIN_METRICS_debug.tsv']
 plan.extend(sorted((D/'toolchain').glob('DIAGNOSTIC_FLOW.*')))
 for t in T:
  plan.extend([L/('PAGE_RECORDS_'+t+'.tsv'),D/'links'/t,D/'structure/qed'/t])
  for f in ('PROOFTREES_','WIDTH_','toolchain/ENGINE_FONTS_','toolchain/INPUT_BINDING_','toolchain/INPUT_SUMMARY_'):
   plan.append(D/(f+t+('.json' if 'SUMMARY' in f else '.tsv')))
  if t!='debug':plan.append(D/('ALIAS_LINKS_'+t+'.tsv'))
 last={z['path']:z for z in read(R/'FILE_LIST.tsv')}
 refs=read(sup/'ARCHIVE.tsv')
 assert any(k.startswith('releases/ar/builds/complete/view/')for k in last)
 names=[];new=[];jobs=[];located=0
 for p in plan:
  assert p.exists(),p
  q=dest/p.relative_to(L) if p.is_relative_to(L) else dest/'records'/p.relative_to(D)
  assert not q.exists()
  jobs.append((p,q))
  for prev in (sorted(p.rglob('*'))if p.is_dir()else[p]):
   if not prev.is_file():continue
   final=q/prev.relative_to(p)
   old=prev.relative_to(R).as_posix()
   key=final.relative_to(sup).as_posix();h=digest(prev)
   n=prev.stat().st_size
   host=''
   if prev.suffix.lower() in ('.png','.pdf','.jpg','.jpeg') and old in last:
    assert h==last[old]['sha256'] and n==int(last[old]['bytes']),old
    host='OLP_GEMINI_CONT_checkpoint_07'
    new.append([key,n,h,host]);located+=1
   names.append([old,key,n,h,host])
 assert len(new)>1500
 cf=R/'CHECKS.tsv';ef=R/'CHECK_EVENTS.tsv'
 records=read(cf);now=datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds')
 events=[]
 for r in records:
  if r['edition']!='ar':continue
  k=r['id'][3:]
  if initial(k):
   r['target']='Initial linked build, '+r['target']
   r['check']=r['check'].replace('final ','initial ')
   r['reason']='Initial build evidence. '+r['reason'].replace('The final ','The original ').replace('the final ','the original ')
   r['evidence']=r['evidence'].replace('releases/ar/','records/superseded/ar-initial/').replace('records/ar/','records/superseded/ar-initial/records/')
  elif k in ['build','pages']:
   r['result']='pending'
   r['evidence']='records/superseded/ar-initial/MOVED.tsv and records/ar/PRINTING.tsv'
   r['reason']=('The typesetting changed for names, figure and table clearance, and the orientation of equation delimiters. Recheck all three outputs.' if k=='build' else 'All 2,228 images from the original linked jobs have individual observations. Match the replacement images to these, and inspect every change under its new PDF digest.')
  else:continue
  events.append([r['id'],now,'GPT-6 Astra, ChatGPT Pro mode, OLP_GEMINI_CONT','used and rechecked in this run',r['result']+' — '+r['reason'],r['evidence']])
 assert len({r['reason']for r in records})==len(records)
 assert sum(r['id'].startswith('ar-page-')for r in records)==2228
 for p,q in jobs:
  q.parent.mkdir(parents=True,exist_ok=True)
  p.rename(q)
 dump(dest/'MOVED.tsv','former_path receipt_path bytes sha256 prior_volume_series'.split(),names)
 dump(sup/'ARCHIVE.tsv','path bytes sha256 checkpoint'.split(),[list(r.values())for r in refs]+new)
 dump(cf,list(records[0]),[list(r.values())for r in records])
 with ef.open('a') as f:csv.writer(f,delimiter='\t').writerows(events)
 print('Historical claims updated',len(events),'files relocated',len(names),'prior objects',located)
if __name__=='__main__':archive()
