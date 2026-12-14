# SPDX-License-Identifier: MIT
"""Resolve the same two destinations using original and present-day names from the long-reader auxiliary file."""
from pathlib import Path
import shutil,sys,subprocess,re
src=Path('psreaders/complete')
out=Path('psalias')
if not out.exists():
 shutil.copytree(src,out,symlinks=True,ignore=shutil.ignore_patterns('*-ps.*','console','*.log'))
p=out/'locale/ps'
f='open-logic-complete.tex'
s=Path('work/locale/ps',f).read_text().split(r'\begin{document}')[0]
a=Path(sys.argv[1]).read_text()
labels=[l for l in a.splitlines() if re.match(r'\\newlabel\{fol:(seq|ntd):ppr:prop:provability-lor(@cref)?\}',l)]
assert len(labels)==4
(p/'pscontrol.aux').write_text('\n'.join(labels)+'\n')
orig=Path('work/locale/ps/content/first-order-logic/completeness/maximally-consistent-sets.tex').read_text().splitlines()
assert 'provability-lor-left' in orig[86] and 'provability-lor}' in orig[90]
s+=r'''
\begin{document}
\pagestyle{empty}
'''+'\n\n'.join([orig[86],orig[90]])+'\n'+r'\end{document}'+ '\n'
(p/f).write_text(s)
with (out/'console').open('w') as log:
 subprocess.run(['xelatex','-no-pdf','-jobname=pscontrol','-interaction=nonstopmode','-halt-on-error',f],cwd=p,check=True,stdout=log,stderr=log)
m=(out/'console').read_text()
print([l for l in m.splitlines() if 'undefined' in l or 'disjunction alias active' in l])
assert 'undefined' not in m and m.count('disjunction alias active')==2
