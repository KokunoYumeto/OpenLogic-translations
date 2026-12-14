# SPDX-License-Identifier: MIT
"""Amend the table-arrow verdicts and preserve both previous observations and events."""
from edits import *
import datetime,shutil
sup=R/'records/superseded'
old=sup/'ar-tables';checks=read(R/'CHECKS.tsv');events=[]
now=datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds')
for t in ('complete','complete_machrek','debug'):
 path=old/f'PAGE_RECORDS_{t}.tsv'
 original=old/('before-conversions-'+t+'.tsv')
 assert not original.exists()
 shutil.copyfile(path,original)
 rows=read(path)
 for i in ([639,640] if t=='debug' else [672]):
  r=rows[i-1];assert int(r['page'])==i and r['verdict']=='pass'
  r['verdict']='fail'
  r['observations']+=' Reopened the one-column permutation table. '+{639:'The two continuing arrows at the left of their rows both point into the initial proofs.',640:'The final conversion arrow precedes the quantified proof on the continuation page.',672:'The three continuation arrows appear to the left of the starting proofs, directed into them.'}[i]
  q=next(x for x in checks if x['id']==f'ar-print-page-{t}-{i}')
  q['result']='fail';q['reason']=r['observations']+f' Second printing, {t} physical page {i}.'
  events.append([q['id'],now,'GPT-6 Astra, ChatGPT Pro mode, OLP_GEMINI_CONT','targeted proof check','fail — '+q['reason'],q['evidence']])
 dump(path,list(rows[0]),[list(r.values())for r in rows])
dump(R/'CHECKS.tsv',list(checks[0]),[list(r.values())for r in checks])
with (R/'CHECK_EVENTS.tsv').open('a') as f:csv.writer(f,delimiter='\t').writerows(events)
