# SPDX-License-Identifier: MIT
"""Move only the complete reader's two isolated frame edges in the chapter on three-valued rules."""
from pathlib import Path
f='open-logic-complete.tex'
before=Path('trees/ps',f).read_bytes()
insert=r"""% Keep both borders with their proofs in the seven three-valued rule groups.
\newcount\OLPprlgroup
\AfterEndEnvironment{defish}{%
 \ifboolexpr{test {\ifdefstring{\theolpart}{mvl}} and
   test {\ifdefstring{\theolchapter}{seq}} and
   test {\ifdefstring{\theolsection}{prl}}}{%
    \global\advance\OLPprlgroup by 1\relax
    \ifnum\OLPprlgroup=2\relax
      \typeout{OLP conjunction frame on folio \thepage}%
      \enlargethispage{14pt}%
    \fi
    \ifnum\OLPprlgroup=6\relax
      \typeout{OLP next conditional frame after folio \thepage}%
      \newpage
    \fi
 }{}}
""".encode()
if b'\r\n' in before:insert=insert.replace(b'\n',b'\r\n')
key=br'\begin{document}'
assert before.count(key)==1
Path('work/locale/ps',f).write_bytes(before.replace(key,insert+key))
