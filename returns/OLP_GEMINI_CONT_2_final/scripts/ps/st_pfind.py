# SPDX-License-Identifier: MIT
"""English issues diagnosed when checking unmatched Pashto proof explanations."""
from pathlib import Path
from st_quote import extract,write
rows=[]
def add(name,l,h,problem,fix,pr):
 f='content/'+name+'.tex'
 quote=extract(Path('trees/en',f).read_text(),l,h)
 rows.append([f,f'{l}-{h}',quote,problem,fix,pr])
add('intuitionistic-logic/soundness-completeness/lindenbaum',99,104,r'The finitely many stage indices have no maximum when the selected finite subset is empty.',r'Choose \(n=0\) in that case. Otherwise take the maximum of the selected indices.','No matching hunk in #481.')
add('proof-theory/sequent-calculus/proof-examples',270,283,r'The claimed eigenvariable violation requires \(c\) actually to occur in the left instance. The displayed matrix may ignore its argument.',r'Require a free occurrence of \(x\) in \(B(x)\), and take \(c\) fresh for the matrix, so the left instance does contain it.','The adjacent edits in #482 hunks 76 and 77 do not impose this condition.')
add('proof-theory/natural-deduction/rules-N2',102,107,r'The conclusion alone need not contain the existential major premise. An existing parameter of that premise can therefore be mistaken for the fresh witness.',r'For existential elimination, require \(a\) to be absent also from the existential major premise. Mention the full restriction once in the caption.','No supplied proposal for this file.')
add('propositional-logic/syntax-and-semantics/completeness',34,38,r'The initial membership hypothesis rules out the later neither-member case in advance. The proof of the converse requires a separate starting assumption.',r'After proving incompatibility, start the converse by assuming \(\neg A\notin\Gamma\), suppose \(A\notin\Gamma\) as well and apply maximality as indicated.','No supplied proposal for this file.')
write(Path('run/records/ps/structure/ENGLISH_FINDINGS_PROSE.tsv'),'file lines english problem correction pull_request',rows)
print(len(rows),'additional findings')
