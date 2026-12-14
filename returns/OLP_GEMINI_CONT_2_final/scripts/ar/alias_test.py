# SPDX-License-Identifier: MIT
"""Test production label definitions with the second-pass auxiliary records and real commands."""
import shutil,subprocess
from alias import *
from pages import redact
for target in ('complete','complete_machrek'):
 d=Path('ar_temp/ref')/target
 if not d.exists():shutil.copytree('arbuilds/'+target,d,symlinks=True,ignore=shutil.ignore_patterns('open-logic-complete*-ar.*','console','*.log'))
 p=d/'locale/ar'
 for n in (f,sty,'open-logic-notation-profile-ar.tex'):shutil.copyfile(root/n,p/n)
 t=(p/f).read_text().split(r'\begin{document}')[0]
 if target!='complete':t=(p/'open-logic-complete-machrek.tex').read_text().split(r'\input{open-logic-complete.tex}')[0]+t
 data=next((Path('ar_temp/pass2')/target).glob('*.aux')).read_text().splitlines()
 labels=[l for l in data if any(l.startswith(r'\newlabel{'+k+post+'}') for n,k in names for post in ['','@cref'])]
 assert len(labels)==6
 (p/'control.aux').write_text('\n'.join(labels)+'\n')
 sect=(root/'content/first-order-logic/completeness/maximally-consistent-sets.tex').read_text().splitlines()[130]
 assert 'provability-lor-left' in sect
 (p/'control.tex').write_text(t+r'''\begin{document}
'''+sect+r'''
\olfileid[ar]{pl}{prp}{snd}
\olref[sem]{prop:semanticalfacts}
\end{document}
''')
 with (d/'refs.log').open('w')as log:
  z=subprocess.run(['lualatex','-interaction=nonstopmode','-halt-on-error','control.tex'],cwd=p,stdout=log,stderr=log)
 r=(d/'refs.log').read_text(errors='replace')
 out=R/'records/superseded/ar-references'/target;out.mkdir(parents=True,exist_ok=True)
 (out/'console.log').write_text(redact(r))
 print(target,z.returncode,[l for l in r.splitlines()if l.startswith(('OLP Arabic reference','!','LaTeX Warning: Reference'))][:12])
 assert z.returncode==0 and 'LaTeX Warning: Reference' not in r and r.count('OLP Arabic reference')==3
 shutil.copyfile(p/'control.pdf',out/'control.pdf')
