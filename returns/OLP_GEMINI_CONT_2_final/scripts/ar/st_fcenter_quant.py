# SPDX-License-Identifier: MIT
"""Check both premise order and the bracketed existential hypothesis in a short driver.
Use python -B run/scripts/ar/st_fcenter_quant.py --scratch ar_temp/fcenter/quant build
and the corresponding report action. Each source is the actual unit OLP-0087.
"""
import argparse,concurrent.futures,shutil,json,fitz
from pathlib import Path
import st_fcenter_probe as fc
from st_fcenter import analyze,table,sha
def report(root):
 out=fc.OUT/'quantifier'
 out.mkdir(exist_ok=True,parents=True)
 rows=[];summary={}
 for target in fc.TARGETS:
  for mode in ('ctrl','fixed'):
   d=root/target/mode
   src=d/'locale/ar'
   old=fc.OLD if mode=='ctrl' else fc.LOCALE
   assert (src/fc.LUA).read_bytes()==(old/fc.LUA).read_bytes()
   assert (src/fc.STYLE).read_bytes()==((old/fc.STYLE).read_bytes() if mode=='ctrl' else fc.babel_style())
   basename=out/(target+'_'+mode)
   pdf=basename.with_suffix('.pdf')
   shutil.copyfile(src/'fcenter.pdf',pdf)
   shutil.copyfile(src/'fcenter.coverage.csv',basename.with_suffix('.coverage.csv'))
   for index in [1,2]:
    f=d/f'fcenter-{index}.log'
    log=f.read_text()
    assert 'Output written on fcenter.pdf' in log and 'Missing character:' not in log and 'Overfull ' not in log
    rows.append([target,mode,index,sha(src/fc.STYLE),sha(src/fc.LUA),sha(src/'fcenter.tex'),sha(f),sha(pdf),0,0])
   stats,data=analyze(pdf,basename)
   assert stats['reversed_rules']==int(mode=='ctrl'),data['PREMISES']
   assert sum(r[1]=='existential-elimination' for r in data['PREMISES'])==1
   with fitz.open(pdf)as doc:doc[0].get_pixmap().save(basename.with_suffix('.png'))
   summary[basename.name]=stats
   print(target,mode,stats,flush=True)
 table(out/'TRIALS.tsv','target mode pass style_sha256 lua_sha256 driver_sha256 log_sha256 pdf_sha256 missing_characters overfull_boxes',rows)
 (out/'RESULTS.json').write_text(json.dumps(dict(reports=summary,units=[87],note='Short quantifier direction probe. Other sections are outside this test.'),indent=2)+'\n')
if __name__=='__main__':
 p=argparse.ArgumentParser(description=__doc__)
 p.add_argument('--scratch',required=True,type=Path)
 p.add_argument('action',choices=('build','report'))
 a=p.parse_args()
 root=a.scratch.resolve()
 assert root.is_relative_to(fc.BASE/'ar_temp')
 if a.action=='build':
  fc.PROFILES=(87,)
  with concurrent.futures.ThreadPoolExecutor(2)as pool:
   list(pool.map(fc.build,[(root,t,m,False)for t in fc.TARGETS for m in ('ctrl','fixed')]))
 else:report(root)
