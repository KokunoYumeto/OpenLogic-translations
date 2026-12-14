# SPDX-License-Identifier: MIT
"""Confine the three clearance adjustments to the original figure or table."""
from order_probe import *
RIM='open-logic-remaining-layout.sty'
TEST=r'''
% Increase descent clearance at the rules of the operator and
% propositions-as-types tables only. Leave upper row clearance unchanged.
\AtBeginEnvironment{tabular}{%
 \ifboolexpr{(test {\ifdefstring{\theolpart}{fol}} and test {\ifdefstring{\theolchapter}{syn}} and test {\ifdefstring{\theolsection}{mai}}) or
 (test {\ifdefstring{\theolpart}{int}} and test {\ifdefstring{\theolchapter}{pty}} and test {\ifdefstring{\theolsection}{int}})}{%
  \dp\strutbox=\dimexpr\dp\strutbox+1pt\relax}{}}
% Keep the three state marks just below the tape-head rings.
\AtBeginEnvironment{figure}{%
 \ifboolexpr{test {\ifdefstring{\theolpart}{tur}} and test {\ifdefstring{\theolchapter}{mac}} and test {\ifdefstring{\theolsection}{int}}}{%
  \tikzset{every node/.append style={yshift=-1.1pt,scale=.84}}}{}}
'''
def prepare(src,v):
 original=Path('acfinal/complete/locale/ar-classical')
 old=(original/RIM).read_text()
 (src/RIM).write_text(old+(TEST if v=='fixed' else''))
if __name__=='__main__':build('rim'+sys.argv[1],sys.argv[2],prepare,[154,254,686])
