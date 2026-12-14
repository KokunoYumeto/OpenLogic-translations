# SPDX-License-Identifier: MIT
"""Isolated three-table trial with original, displaced and refitted boxes.
Run from the working directory with psreaders/complete populated.
"""
import re,tempfile,subprocess,shutil
from pathlib import Path as P
from ps_complete_modal import D,M,digest,read,write,scan,assertions
out=D/'trial'
out.mkdir(exist_ok=True)
base=P('psreaders/complete')
src=base/'locale/ps'
target=src/'content/normal-modal-logic/tableaux'
hook=P('run/scripts/ps/modal-clearance.tex').read_text()
preamble=(src/'open-logic-complete.tex').read_text().split(r'\begin{document}')[0].replace(hook,'')
assert 'olp-ps-modal' not in preamble
rows=[]
for name,k in zip(assertions,[1,0,0],strict=True):
 tex=(target/f'{name}.tex').read_text()
 field=re.search(r'\\olfileid[^\n]*',tex)[0]
 table=re.findall(r'\\begin\{table\}.*?\\end\{table\}',tex,re.S)[k]
 rows+=[field,table,r'\clearpage']
shift=hook.replace('    \\def\\extraVskip{1pt}%\n','').replace(r'\raisebox{0pt}[\dimexpr\height+1pt\relax][\dimexpr\depth+1pt\relax]',r'\raisebox{-2pt}[\height][\depth]')
assert '-2pt' in shift
observed=[]
with tempfile.TemporaryDirectory(dir='runtime')as folder:
 test=P(folder)
 d=test/'locale/ps'
 d.mkdir(parents=True)
 for x in base.iterdir():
  if x.is_symlink():(test/x.name).symlink_to(x.resolve())
 for x in src.iterdir():
  if x.name.startswith('open-logic-complete-ps.'):continue
  (d/x.name).symlink_to(x.resolve())
 for tag,edit in [('before',''),('down',shift),('after',hook)]:
  name=f'trial-{tag}'
  body='\n'.join([preamble,edit,r'\begin{document}',*rows,r'\end{document}',''])
  drv=d/f'{name}.tex'
  assert not drv.exists()
  drv.write_text(body)
  cmd='set -eu; source "$1"; xelatex -no-pdf -interaction=nonstopmode -halt-on-error "$2.tex" > "$2.console"; xdvipdfmx -q -o "$2.pdf" "$2.xdv"'
  subprocess.run(['bash','-c',cmd,'bash',P('runtime/work/tex-env.sh').resolve(),name],cwd=d,check=True)
  pdf=M/f'{name}.pdf'
  shutil.copyfile(d/pdf.name,pdf)
  scan('trial',tag,pdf,[1,2,3],out)
  path=out/f'trial-{tag}-bars.tsv'
  assert digest(path)==digest(out/'trial-before-bars.tsv')
  upper=read(out/f'trial-{tag}-signs.tsv')
  lower=read(out/f'trial-{tag}-tails.tsv')
  u=min(float(q['clearance_pt'])for q in upper)
  l=min(float(q['clearance_pt'])for q in lower)
  observed.append([tag,digest(drv),digest(d/f'{name}.xdv'),digest(pdf),digest(path),u,l,'selected'if tag=='after'else 'superseded'])
write(out/'TRIALS.tsv','test driver_sha256 xdv_sha256 pdf_sha256 same_grid_sha256 minimum_top_gap_pt minimum_bottom_gap_pt disposition',observed)
