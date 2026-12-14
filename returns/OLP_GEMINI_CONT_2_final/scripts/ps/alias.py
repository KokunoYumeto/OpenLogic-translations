# SPDX-License-Identifier: MIT
"""Bind the two historical SC and ND labels in the complete driver. No edit to the source reference list."""
from pathlib import Path
import complete_frames
p=Path('work/locale/ps/open-logic-complete.tex')
b=p.read_bytes()
key=br'\begin{document}'
s=r'''% The two historical disjunction names in the alternate completeness
% proof address propositions now in the propositional provability files.
% Bind only missing names. Preserve each original reference and its system.
\newcommand*\OLPBindOrName[1]{%
  \ifcsundef{r@fol:#1:prv:prop:provability-lor-left}{%
   \ifcsdef{r@fol:#1:ppr:prop:provability-lor}{%
    \csletcs{r@fol:#1:prv:prop:provability-lor-left}{r@fol:#1:ppr:prop:provability-lor}%
    \csletcs{r@fol:#1:prv:prop:provability-lor-left@cref}{r@fol:#1:ppr:prop:provability-lor@cref}%
    \typeout{OLP disjunction alias active for #1}%
   }{}%
  }{}}
\AddToHook{begindocument/end}{\OLPBindOrName{seq}\OLPBindOrName{ntd}}
'''.encode()
assert b.count(key)==1
p.write_bytes(b.replace(key,(s.replace(b'\n',b'\r\n') if b'\r\n' in b else s)+key))
