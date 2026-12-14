# SPDX-License-Identifier: MIT
"""Preserve the intermediate AR files and observations separately from actual reviews."""
from trial_review import *
from alias_links import links
import fitz
def copy_trial(d,p,more=()):
 d.mkdir(exist_ok=True,parents=True)
 shutil.copyfile(p,d/p.name)
 log=p.with_suffix('.log')
 (d/log.name).write_text(redact(log.read_text(errors='replace')))
 for suffix in more:
  q=p.with_suffix(suffix);shutil.copyfile(q,d/q.name)
 with fitz.open(p)as doc:
  assert not doc.is_repaired
  m=re.search(r'Output written on .*?\((\d+) pages, (\d+) bytes',log.read_text())
  assert len(doc)==int(m[1]) and p.stat().st_size==int(m[2])
  return [p.name,digest(p),len(doc),digest(log),digest(d/log.name)]
def notes():
 d=path/'ar-pass1/debug';p=d/'open-logic-debug-ar.pdf'
 rows=[]
 for n,what in [(4,'First division, centered heading box and red sets/basics path. The section key is at right. The explanation label starts outside the sheet at x = 1086 pt.'),(5,'Two red paths and the English explanation label appear at right. The blue section and forallxina labels extend beyond the sheet.')]:
  pic=Path('ar_temp')/f'debug{n}.png'
  shutil.copyfile(pic,d/pic.name)
  rows.append(['ar',p.name,digest(p),n,pic.name,digest(pic),what,'fail'])
 dump(d/'MARGIN_VIEWS.tsv','edition pdf sha256 page image image_sha256 observations verdict'.split(),rows)
 (d/'ORIGIN.log').write_text(Path('ar_temp/health.log').read_text())
 d=path/'ar-pass2/debug';p=next(Path('ar_temp/pass2/debug').glob('*.pdf'))
 basic=copy_trial(d,p,['.aux'])
 diag=Path('ar_temp/diagnostics/pass2/debug')
 for name in ['QED.json','QED.tsv','CLEARANCE.tsv','OTHER_PAIRS.tsv']:
  shutil.copyfile(diag/name,d/name)
 assert json.loads((d/'QED.json').read_text())['pdf_sha256']==digest(p)
 dump(d/'PASS.tsv','pdf sha256 pages log_sha256 saved_log_sha256'.split(),[basic])
 trial=path/'ar-fixed1';rows=[]
 for t in ('complete','complete_machrek'):
  p=next(Path('ar_temp/fixed1',t).glob('*.pdf'))
  rows.append([t,*copy_trial(trial/t,p,['.aux'])])
  links(t,p,p.with_suffix('.aux'),p.with_suffix('.log'),trial/t/'CITATIONS.tsv')
 dump(trial/'SUMMARY.tsv','target pdf sha256 pages log_sha256 saved_log_sha256'.split(),rows)
if __name__=='__main__':notes()
