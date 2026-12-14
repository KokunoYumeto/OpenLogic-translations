# SPDX-License-Identifier: MIT
"""Isolate the Arabic proof tables and the linked implications in a short build.

Run from the workspace root, with a new temporary tree in ar_temp.
python -B run/scripts/ar/st_fcenter_probe.py --scratch ar_temp/fcenter/tests build
Use the same scratch and action 'report' to export measurements and proof PDFs.
Use --pilot on either action for the first one-pass complete-only TLT test.
The default paired trial reproduces the intermediate Babel adapter.
Use --final to include the fix for the two numbered biconditional rules.
Unrelated cross references in the short driver can be unresolved.
"""
from name_probe import BASE,LOCALE,project,sha,HOOK,table
import argparse,concurrent.futures,fitz,shutil,subprocess,sys,re,hashlib
from pathlib import Path
OLD=BASE/'run/records/ar/proof_tables'
OUT=BASE/'run/records/superseded/ar-fcenter'
STYLE='open-logic-page-layout.sty'
LUA='open-logic-latin-name-direction.lua'
TARGETS=('complete','complete_machrek','debug')
SOC=(704,705,706,707,708,709,710,666,667,692,693,71,72,82,403,652,474,698,86)
PROFILES=(*SOC,73,577,595)
PILOT=Path(__file__).with_name('st_fcenter.tex')
FINAL=False
def babel_style():
 style=(LOCALE/STYLE).read_bytes()
 style=style.removesuffix(b'\n'+PILOT.with_name('st_fcenter_perm.tex').read_bytes())
 assert hashlib.sha256(style).hexdigest()=='76f3d2e325caa708e56fa7039fb9f7e91060355453a22ff75c5f5992f0687be3'
 if not FINAL:
  style=style.replace(b'          '+br'\ifvmode\if@inlabel\leavevmode\fi\fi%'+b'\n',b'')
  assert hashlib.sha256(style).hexdigest()=='1c90fd9ef48a6dd4b56ce6459cc43fa5a3a1e954547bc3154b03c3eb5d40ddcd'
 return style

def build(case):
 root,target,mode,pilot=case
 src=project(root if pilot else root/target,mode)
 for item in (STYLE,LUA):
  shutil.copyfile((OLD if mode=='ctrl' or pilot else LOCALE)/item,src/item)
 if pilot and mode=='fixed':
  (src/STYLE).write_bytes((src/STYLE).read_bytes()+PILOT.read_bytes())
 elif mode=='fixed':
  (src/STYLE).write_bytes(babel_style())
 subprocess.run(['python','-B','run/scripts/revision.py',str(src)],check=True)
 pre=(src/('open-logic-debug.tex' if target=='debug' else 'open-logic-complete.tex')).read_text().split(r'\begin{document}')[0]
 if target=='complete_machrek':
  pre=(src/'open-logic-complete-machrek.tex').read_text().split(r'\input{open-logic-complete.tex}')[0]+pre
 if target=='debug':
  pre+=r'\input{open-logic-coverage.sty}'+'\n'
 body=r'\begin{document}'+'\n'+r'\setcounter{chapter}{73}'+'\n'
 if not pilot:
  body+=r'\olpcovinlineproblems'+'\n'
 for unit in SOC if pilot else PROFILES:
  body+=r'\olpcovload{OLP-%04d}{0}\clearpage'%unit+'\n'
 (src/'fcenter.tex').write_text(pre+body+r'\end{document}'+'\n')
 cmd=r'''set -euo pipefail
source runtime/work/tex-env.sh
cd "$1"
mkdir tex-cache
cp -a "$TEXMFCACHE/luatex-cache" tex-cache/
export PYTHON=python TEXMFCACHE=tex-cache PYTHONDONTWRITEBYTECODE=1 max_print_line=10000
for (( i=1; i <= $3; i++ )); do
 lualatex -recorder -interaction=nonstopmode -halt-on-error -jobname=fcenter "$2\input{fcenter.tex}" > "../../fcenter-$i.console" 2>&1
 cp fcenter.log "../../fcenter-$i.log"
done'''
 subprocess.run(['bash','-c',cmd,'probe',str(src),HOOK,'1' if pilot else '2'],check=True)
 print(target,mode,'complete',flush=True)
def report(root,pilot,targets):
 from st_fcenter import analyze,compare,sha
 import json,csv
 dest=OUT/('pilot' if pilot else 'final' if FINAL else 'probes')
 dest.mkdir(exist_ok=True,parents=True)
 receipts=[];views=[];records={}
 for t in targets:
  ctrl=None
  for mode in ('ctrl','fixed'):
   src=(root if pilot else root/t)/mode/'locale/ar'
   base=dest/(t+'_'+mode)
   logs=[src/'fcenter.log'] if pilot else [src.parent.parent/('fcenter-%d.log'%i)for i in (1,2)]
   for passno,file in enumerate(logs,1):
    log=file.read_text()
    missing=log.count('Missing character:')
    overflow=log.count('Overfull ')
    hits=log.count('OLP-ITEM-ARROW=')
    assert 'Output written on fcenter.pdf' in log and not missing and not overflow
    assert hits==(0 if pilot or mode=='ctrl' else 7)
    receipts.append([t,mode,passno,sha(src/STYLE),sha(src/LUA),sha(src/'fcenter.tex'),sha(file),missing,overflow,hits])
   assert (src/LUA).read_bytes()==((OLD if pilot or mode=='ctrl' else LOCALE)/LUA).read_bytes()
   assert (src/STYLE).read_bytes()==((OLD/STYLE).read_bytes()+(PILOT.read_bytes() if mode=='fixed' else b'') if pilot else ((OLD/STYLE).read_bytes() if mode=='ctrl' else babel_style()))
   for suffix in ('pdf','coverage.csv'):
    shutil.copyfile(src/('fcenter.'+suffix),base.with_suffix('.'+suffix))
   with (src/'fcenter.coverage.csv').open()as f:
    units=[int(r['unit'].split('-')[1])for r in csv.DictReader(f)if r['event']=='include']
   assert units==list(SOC if pilot else PROFILES)
   pdf=base.with_suffix('.pdf')
   stats,inventory=analyze(pdf,base)
   records[base.name]=stats
   if mode=='ctrl':
    ctrl=inventory
    driver=sha(src/'fcenter.tex')
    assert stats['sequent_reversals']==(378 if pilot else 396)
    assert stats['reversed_rules']==9
   else:
    assert sha(src/'fcenter.tex')==driver
    compare(ctrl,inventory,probe=not FINAL,pilot=pilot)
    if FINAL:assert stats['numbered_rules']==2 and not stats['misplaced_numbers']
   print(t,mode,stats,flush=True)
   with fitz.open(pdf)as doc:
    for j in ([1,8,9,10,12,18] if pilot else [1,8,10,20]+sorted(set(r[0]for r in inventory['LINKED']))):
     img=dest/(base.name+'_%02d.png'%j)
     doc[j-1].get_pixmap().save(img)
     if pilot and (root/(mode+str(j)+'.png')).is_file():assert sha(img)==sha(root/(mode+str(j)+'.png'))
     views.append([t,mode,sha(pdf),j,img.name,sha(img)])
 table(dest/'TRIALS.tsv','target mode pass style_sha256 lua_sha256 driver_sha256 log_sha256 missing_characters overfull_boxes linked_pair_rewrites',receipts)
 table(dest/'RASTERS.tsv','target mode pdf_sha256 page image image_sha256',views)
 (dest/'RESULTS.json').write_text(json.dumps(dict(reports=records,units=SOC if pilot else PROFILES,
  note='Short direction probes use the selected units only. References to omitted sections are unresolved. The complete readers have separate full reference checks.',
  variant='TLT pilot' if pilot else 'Babel with Arabic list numbers' if FINAL else 'Intermediate Babel trial. Both list numerals moved into the rule bars on page 20. See the final list trial.'),indent=2)+'\n')

if __name__=='__main__':
 ap=argparse.ArgumentParser(description=__doc__)
 ap.add_argument('--scratch',required=True,type=Path)
 ap.add_argument('--pilot',action='store_true')
 ap.add_argument('--final',action='store_true')
 ap.add_argument('--jobs',type=int,default=2)
 ap.add_argument('action',choices=('build','report'))
 a=ap.parse_args()
 FINAL=a.final
 assert not (FINAL and a.pilot)
 root=a.scratch.resolve()
 assert root.is_relative_to(BASE/'ar_temp')
 targets=TARGETS[:1] if a.pilot else TARGETS
 if a.action=='build':
  with concurrent.futures.ThreadPoolExecutor(a.jobs) as pool:
   list(pool.map(build,[(root,t,m,a.pilot) for t in targets for m in ('ctrl','fixed')]))
 else:
  report(root,a.pilot,targets)
