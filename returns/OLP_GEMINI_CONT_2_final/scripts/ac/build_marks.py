# SPDX-License-Identifier: MIT
"""Run paired proof-ending probes using only the units with zero deferred position."""
from order_probe import *
from reader_common import dump,read,R,sha,load
import st_qed,st_qed_aux
STYLE='open-logic-remaining-layout.sty'
UNITS=[105,107,108,118,443]
TRACE=r'''
\makeatletter
\AddToHook{env/proof/end}[olp-ac-trace]{%
  \typeout{OLP-END=\InTheoType-\arabic{curr\InTheoType ctr}-\arabic{end\InTheoType ctr}-\ifhmode H\fi\ifvmode V\fi-\ifsetendmark T\else F\fi-\the\lastskip-\theolpart-\theolchapter-\theolsection-\the\inputlineno}}
\makeatother
'''
def prepare(src,v):
 file=src/STYLE
 old=(Path('acrepair/complete/locale/ar-classical')/STYLE).read_text()
 if 'pl' in sys.argv[1]:old+=r'\AddToHook{begindocument/end}{\tagfalse{FOL}}'+'\n'
 file.write_text(old+(TEST if v=='fixed' else '')+TRACE)
TEST=r'''
\makeatletter
\AddToHook{env/proof/end}[olp-ac-end]{%
  \ifsetendmark
    \ifnum\value{endproofctr}=0
      \ifvmode
        \nobreak
        \begingroup
          \dimen@=\prevdepth
          \nointerlineskip
          \vbox to0pt{\vss\hbox to\linewidth{\hss\proofSymbol}\kern2pt}%
          \prevdepth=\dimen@
        \endgroup
        \setendmarkfalse
        \typeout{OLP-AC-PROOF-END=\arabic{currproofctr}}%
      \fi
    \fi
  \fi}
\makeatother
'''
if __name__=='__main__': build('proofmarks'+sys.argv[1],sys.argv[2],prepare,[105,107,118,124,132]if "pl"in sys.argv[1]else UNITS)
