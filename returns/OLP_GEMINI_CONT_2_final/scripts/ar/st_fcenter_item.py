# SPDX-License-Identifier: MIT
"""Reproduce the one-unit Arabic list trial. Run with a fresh --scratch tree and
'build', then use the same --scratch and 'report'. The evolving adapter is
documented in the prior 26-page trial and the final three-profile trial.
"""
from pathlib import Path
import argparse,concurrent.futures,shutil,json,fitz
import st_fcenter_probe as fc
from st_fcenter import analyze,table,sha
def report(root):
 out=fc.OUT/'items'
 out.mkdir(exist_ok=True,parents=True)
 rows=[];summary={}
 for target in fc.TARGETS:
  d=root/target/'fixed'
  src=d/'locale/ar'
  assert (src/fc.STYLE).read_bytes()==fc.babel_style() and (src/fc.LUA).read_bytes()==(fc.LOCALE/fc.LUA).read_bytes()
  base=out/target
  pdf=base.with_suffix('.pdf')
  shutil.copyfile(src/'fcenter.pdf',pdf)
  shutil.copyfile(src/'fcenter.coverage.csv',base.with_suffix('.coverage.csv'))
  with fitz.open(pdf)as doc:doc[0].get_pixmap().save(base.with_suffix('.png'))
  for index in [1,2]:
   f=d/f'fcenter-{index}.log'
   log=f.read_text()
   assert 'Output written on fcenter.pdf' in log and 'Missing character:' not in log and 'Overfull ' not in log
   rows.append([target,index,sha(src/fc.STYLE),sha(src/fc.LUA),sha(src/'fcenter.tex'),sha(f),sha(pdf),sha(base.with_suffix('.png')),0,0])
  stats,data=analyze(pdf,base)
  assert not stats['flagged_pages'] and stats['numbered_rules']==2
  summary[target]=stats
  print(target,stats,flush=True)
 table(out/'TRIALS.tsv','target pass style_sha256 lua_sha256 driver_sha256 log_sha256 pdf_sha256 image_sha256 missing_characters overfull_boxes',rows)
 (out/'RESULTS.json').write_text(json.dumps(dict(reports=summary,units=[698],note='The two numbered proofs are rendered inline. Their numerals stay clear of the bars after the Arabic list starts in its own direction.'),indent=2)+'\n')
if __name__=='__main__':
 p=argparse.ArgumentParser(description=__doc__)
 p.add_argument('--scratch',required=True,type=Path)
 p.add_argument('action',choices=('build','report'))
 a=p.parse_args()
 root=a.scratch.resolve()
 assert root.is_relative_to(fc.BASE/'ar_temp')
 fc.FINAL=True
 if a.action=='build':
  fc.PROFILES=(698,)
  with concurrent.futures.ThreadPoolExecutor(3)as pool:
   list(pool.map(fc.build,[(root,t,'fixed',False)for t in fc.TARGETS]))
 else:report(root)
