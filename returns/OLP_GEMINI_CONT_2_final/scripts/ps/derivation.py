# SPDX-License-Identifier: MIT
"""Keep the derivation table LTR. Select Pashto only for cells containing Arabic script."""
from pathlib import Path
f=Path('open-logic-config.sty')
b=(Path('trees/ps')/f).read_bytes()
a=br'% 6. RTL tabular cells'
new=br'''\RequirePackage{collcell}
\ExplSyntaxOn
\newcommand\OLPPsDerivationCell[1]{%
  \regex_match:NnTF \c_olp_ps_arabic_regex { #1 }
    {\foreignlanguage{pashto}{#1}}
    {\tl_if_in:nnTF {#1}{\olref}
      {\foreignlanguage{pashto}{#1}}
      {#1}}}
\ExplSyntaxOff

'''
s=br'\begin{tabular}[b]{@{}rll@{}}'
assert b.count(a)==b.count(s)==1
b=b.replace(a,new.replace(b'\n',b'\r\n' if b'\r\n' in b else b'\n')+a)
b=b.replace(s,br'\begin{tabular}[b]{@{}rl>{\collectcell\OLPPsDerivationCell}l<{\endcollectcell}@{}}')
start=b.index(br'\renewenvironment{derivation}')
end=b.index(br'\renewenvironment{oltableau}')
der=b[start:end]
der=der.replace(br'\renewenvironment{derivation}{%',br'\RenewDocumentEnvironment{derivation}{+b}{%')
der=der.replace(br'\endcollectcell}@{}}}',br'\endcollectcell}@{}}#1\\%').replace(br'{\end{tabular}',br'\end{tabular}').replace(br'\end{center}}%',br'\end{center}}{}%')
b=b[:start]+der+b[end:]
(Path('work/locale/ps')/f).write_bytes(b)
