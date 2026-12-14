# SPDX-License-Identifier: MIT
"""Restore three supplement lookups using actual label targets. No content token changes."""
from edits import *
f='open-logic-complete.tex'
sty='open-logic-complete-references.sty'
b=r'''\input{\olpath/locale/\ollangid/open-logic-footer-word-direction.sty}

\begin{document}'''
a=b.replace('\n\n','\n'+r'\input{\olpath/locale/\ollangid/open-logic-complete-references.sty}'+'\n')
names=[('fol:'+v+':prv:prop:provability-lor-left','fol:'+v+':ppr:prop:provability-lor')for v in ('seq','ntd')]+[('pl:prp:sem:prop:semanticalfacts','pl:syn:sem:prop:semanticalfacts')]
style=r'''% SPDX-License-Identifier: MIT
% Resolve the supplement's historic reference keys using the core propositions.
% A source which supplies either old name itself retains priority.
\newcommand*\OLPBindArabicRef[2]{%
  \ifcsundef{r@#1}{%
    \ifcsdef{r@#2}{%
      \csletcs{r@#1}{r@#2}%
      \csletcs{r@#1@cref}{r@#2@cref}%
      \typeout{OLP Arabic reference #1 -> #2}%
    }{}%
  }{}}
\AddToHook{begindocument/end}[olp-ar-references]{%
'''+''.join('  '+r'\OLPBindArabicRef{'+n+'}{'+target+'}%\n'for n,target in names)+'}\n'
def install():
 for t in ('complete','complete_machrek'):
  base=Path('ar_temp/pass2')/t;src=next(base.glob('*.aux')).read_text()
  for n,target in names:
   assert r'\newlabel{'+n+'}' not in src
   assert src.count(r'\newlabel{'+target+'}{{')==1 and src.count(r'\newlabel{'+target+'@cref}{{')==1
 p=root/f;t=p.read_text()
 assert t.count(b)+t.count(a)==1
 if b in t:
  val=t.replace(b,a)
  if b'\r\n' in p.read_bytes():val=val.replace('\n','\r\n')
  p.write_bytes(val.encode())
 (root/sty).write_text(style)
 dump(D/'ALIAS.tsv','file before after reason'.split(),[
 [f,b,a,'Load the supplement lookup definitions only for the two complete readers. The incomplete historical citations occur in their additional units.'],
 [sty,'',style,'Resolve both calculus-specific left-disjunction citations and the short semantic-facts key with the three labelled core propositions. Keep all source references.']])
if __name__=='__main__':install()
