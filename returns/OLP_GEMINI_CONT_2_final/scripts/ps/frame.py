# SPDX-License-Identifier: MIT
from pathlib import Path
f='open-logic-debug.tex'
patch=r'''% The first three negation rules fit on one diagnostic page if its
% lower margin gives up 9pt. Allow the following rule group to flow naturally.
\newif\ifOLPfirstneg
\newif\ifOLPfinishneg
\OLPfirstnegtrue
\BeforeBeginEnvironment{defish}{%
 \ifOLPfirstneg
  \ifboolexpr{test {\ifdefstring{\theolpart}{mvl}} and
   test {\ifdefstring{\theolchapter}{seq}} and
   test {\ifdefstring{\theolsection}{prl}}}{%
    \global\OLPfirstnegfalse\global\OLPfinishnegtrue
    \typeout{OLP negation frame on folio \thepage}%
    \enlargethispage{9pt}}{}%
 \fi}
'''
before=Path('trees/ps',f).read_bytes()
assert before.count(b'\\begin{document}')==1
Path('work/locale/ps',f).write_bytes(before.replace(b'\\begin{document}',patch.encode()+b'\n\\begin{document}'))
