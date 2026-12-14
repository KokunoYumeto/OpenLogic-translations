# SPDX-License-Identifier: MIT
"""The exact display tag forms in the Persian edition that require LTR."""
from pathlib import Path
import sys
def repair(p):
 pre=p.read_text()
 if r'\OLPFaMathTagTF' in pre:return
 a=pre.index('% Observed Arabic and Persian final-align-row')
 b=pre.index(r'\makeatletter',a)
 post=pre[:a]+r'''% A final align row can reverse the parentheses surrounding LTR tags.
% Use the automatic number direction for explicit math, modal and star tags.
% Keep Persian prose and reference arguments on the original renderer.
\ExplSyntaxOn
\cs_new_protected:Npn \OLPFaMathTagTF #1
 { \regex_match:nnTF { \A ( \c{Hy@make@anchor} )? ( \x{24} | \c{Ax} | \c{Dual} | K\Z | Dual\Z | \x{2A}\Z ) } { #1 } }
\ExplSyntaxOff
'''+pre[b:]
 old=r'   \OLPOriginalTagForm{#1}%'
 new=r'''   \OLPFaMathTagTF{#1}%
     {\maketag@@@{\babelsublr{(\ignorespaces#1\unskip\@@italiccorr)}}}%
     {\OLPOriginalTagForm{#1}}%'''
 assert post.count(old)==1
 tmp=p.with_suffix(".tag-update")
 tmp.write_text(post.replace(old,new))
 tmp.replace(p)
if __name__=='__main__':repair(Path(sys.argv[1]))
