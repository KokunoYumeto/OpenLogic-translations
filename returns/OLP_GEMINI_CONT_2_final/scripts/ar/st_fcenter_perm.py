# SPDX-License-Identifier: MIT
"""Validate the three right arrows in the Arabic table of permutation conversions.

Use --scratch ar_temp/fcenter/permfinal build followed by the corresponding
report action. Add --pilot to each command for the trial without a blank line
between hooks. For whole-reader validation run 'check' after all three PDFs
are finalized, or supply one profile using --target.
"""
from pathlib import Path
import argparse,concurrent.futures,csv,fitz,json,re,shutil
import st_fcenter_probe as fc
from st_fcenter import getpdf,CURRENT,trace,sha,table,OUT,TARGETS
SRC=Path('run/records/superseded/ar-before-item1')
COLUMNS='page source_right_origin_pt shaft_x_pt point_x_pt baseline_pt case verdict'
def conversions(pdf,sub=False):
 rows=[]
 with fitz.open(pdf)as d:
  for p in (range(len(d)) if sub else range(636,687)):
   chars=trace(d[p])
   text=''.join(c[0]for c in chars)
   for m in re.finditer('−→',text):
    i=m.start()
    if 'Elim'not in text[i-18:i] and text[i-2:i]not in ('ψi','ψ2'):continue
    kind='permutation' if sub or text[i+2:i+5]=='θ∨α' else 'reduction'
    x=max(c[1]for c in chars[i-5:i])
    u,y=chars[i][1:3]
    v=chars[i+1][1]
    rows.append((p+1,round(x,3),round(u,3),round(v,3),round(y,3),kind,
      'pass'if u>x and v>u else 'finding'))
 assert [r[-2]for r in rows]==['permutation']*3+['reduction']*(0 if sub else 13)
 return rows
def trial(root,pilot,dst):
 dst.mkdir(parents=True,exist_ok=True)
 receipts=[];images=[];summary={}
 for t in TARGETS:
  d=root/t/'fixed';src=d/'locale/ar'
  assert (src/fc.STYLE).read_bytes()==fc.babel_style()
  assert (src/fc.LUA).read_bytes()==(fc.LOCALE/fc.LUA).read_bytes()
  for ext in ('pdf','coverage.csv'):
   shutil.copyfile(src/('fcenter.'+ext),dst/(t+'.'+ext))
  pdf=dst/(t+'.pdf')
  for n in [1,2]:
   path=d/f'fcenter-{n}.log';log=path.read_text()
   assert 'Output written on fcenter.pdf' in log and 'Missing character:' not in log and 'Overfull ' not in log
   receipts.append([t,n,sha(src/fc.STYLE),sha(src/fc.LUA),sha(src/'fcenter.tex'),sha(path),sha(pdf),0,0])
  rows=conversions(pdf,True)
  assert all(row[-1]=='pass'for row in rows)
  table(dst/(t+'.tsv'),COLUMNS,rows)
  with fitz.open(pdf)as doc:
   for page in sorted(set(r[0]for r in rows)):
    f=dst/(t+'-'+str(page)+'.png')
    doc[page-1].get_pixmap().save(f)
    images.append([t,page,f.name,sha(f)])
   summary[t]=dict(pages=len(doc),pdf_sha256=sha(pdf),arrow_count=len(rows),status='pass')
 table(dst/'TRIALS.tsv','target pass style_sha256 lua_sha256 driver_sha256 log_sha256 pdf_sha256 missing_characters overfull_boxes',receipts)
 table(dst/'RASTERS.tsv','target page image image_sha256',images)
 (dst/'RESULTS.json').write_text(json.dumps(dict(pilot=pilot,units=[675],reports=summary,
   note='The three arrows follow the initial proofs in the one-column table. References outside this trial are excluded.'),indent=2)+'\n')
 print(summary)
def archived(t):
 with (SRC/t/'PASS.tsv').open()as fp:r,=csv.DictReader(fp,delimiter='\t')
 pdf=SRC/t/r['pdf']
 assert sha(pdf)==r['sha256']
 rows=conversions(pdf)
 assert [r[-1]for r in rows]==['finding']*3+['pass']*13
 return pdf,rows
def check(t,before):
 old,rows=archived(t)
 if before:
  table(fc.OUT/'impact'/(t+'_CONVERSIONS.tsv'),COLUMNS,rows)
  return
 path=getpdf(CURRENT/t)
 after=conversions(path)
 assert [r[0]for r in rows]==[r[0]for r in after]
 assert all(r[-1]=='pass'for r in after)
 dst=OUT/'conversions'
 dst.mkdir(parents=True,exist_ok=True)
 table(dst/(t+'.tsv'),COLUMNS,after)
 (dst/(t+'.json')).write_text(json.dumps(dict(before_sha256=sha(old),pdf_sha256=sha(path),tsv_sha256=sha(dst/(t+'.tsv')),permutation=3,reduction=13,status='pass'),indent=2)+'\n')
if __name__=='__main__':
 p=argparse.ArgumentParser(description=__doc__)
 p.add_argument('--scratch',type=Path)
 p.add_argument('--pilot',action='store_true')
 p.add_argument('--target',choices=TARGETS)
 p.add_argument('action',choices=('build','report','archive','check'))
 a=p.parse_args()
 if a.action in ('check','archive'):
  for t in ([a.target] if a.target else TARGETS):check(t,a.action=='archive')
 else:
  root=a.scratch.resolve()
  assert root.is_relative_to(fc.BASE/'ar_temp')
  fc.FINAL=True;fc.PROFILES=(675,)
  style=fc.babel_style()+(b'' if a.pilot else b'\n')+Path(__file__).with_suffix('.tex').read_bytes()
  fc.babel_style=lambda:style
  if a.action=='build':
   with concurrent.futures.ThreadPoolExecutor(3)as pool:
    list(pool.map(fc.build,[(root,t,'fixed',False)for t in TARGETS]))
  else:trial(root,a.pilot,fc.OUT/('perm-pilot'if a.pilot else 'perm-final'))
