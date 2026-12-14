# SPDX-License-Identifier: MIT
from edit_text import *
from letter_focus import flag
s=D/'ar-classical/structure'
notes=[
('halting-problem.tex','74-89','74-81','ac-halting-cases','The diagonal argument lacked its two numbered alternatives. Restored both branches and the consequence for the index.'),
('provability.tex','176-185,193-209,248-250','221-244,268-298,327','ac-axd and ac-proof repairs','The Ax2 calculation and the three weak-generalization cases are back. The two replacement derivation tables and the added equivalence argument were removed. The separate editorial under 474-12 remains.'),
('cantor-plane.tex','25-57','24-53','470-02','With canonical expansions the alternating string is attained by the endpoint pair. The new missing value forces an excluded expansion of a half. This argument replaces the second alignment.'),
('alpha.tex','235-258','212-306','E523–525','A preliminary lemma implements left preservation under renaming. The abstraction case reuses strong induction and uniqueness treats arbitrary representatives. These take the place of the nested multiline chain.'),
('propositional-rules.tex','29-75 and following rules','27-92 and following rules','gathered proof rows','All 113 active proof commands match in order, including each premise and conclusion after normalizing gathered material. The five smaller center environments have become individual displays.'),
('substitution.tex','33-69','33-105','substitution notation','The unnumbered item abbreviates the simultaneous substitution list with sigma. The q and p sub i, negation, four binary and two modal clauses use this identical list in stacked equations.'),
('permutations.tex','247-278','238-239','ac-next-permutation','The source jumps from the conjunction conversion to the universal one. Both implication proof figures and the conversion arrow are restored before the universal example.'),
('tableaux.tex','151-186','149-196','482-50','The translation proceeds upward from closed branches and combines all nodes produced by one expansion. The two signed contexts, identity, and the left falsity case are covered by the new block construction.'),
('propositions-as-types/normalization.tex','131-170,180-221','130-191','483-75, 483-76, E992 and repairs','The shorter lists implement the revised induction and joinability arguments. The projection example and the missing strong normalization explanation were restored separately.'),
('rules-mG3i.tex','84','84','482-92','The multi-succedent table uses tab:mG3i. The classical table owns tab:G3c in rules-G3c.tex.'),
('metatheory/compactness.tex','34','33','E1062','Noncompactness has the distinct thm:sol-not-compact destination. The undecidability theorem retains thm:sol-undecidable.'),
('arithmetization/cuts.tex','79-112','67-122','472-06, E1167 and E1169','Addition and negation precede the product definitions. The zero case and the subtraction and division definitions are registered. The three mixed or negative sign cases use two-line conditions instead of separate paragraphs.'),
('reduction-alt.tex','106','70','distinct exercise destination','The two natural-number exercises would both use sfr:siz:red:prob:nat-nat. The alternate version uses red-alt while reduction.tex retains red.')]
letters={int(x['index']):x for p in sorted(s.glob('LETTERS_*.tsv'))for x in read(p)}
assert set(letters)==set(flag)and len(flag)==137
results={}
for i,n in flag.items():
 x=letters[i];assert x['file']==n,(n,x)
 assert x['en_lines']and x['ar_lines']and x['reason']
 results[n]=[x['en_lines'],x['ar_lines'],'density check '+str(i),x['reason']]
a=read(s/'base/STRUCTURE.tsv')
for row,(suffix,en,ar,authority,why)in zip([x for x in a if x['flags']and x['flags']!='letters'],notes,strict=True):
 assert row['file'].endswith(suffix),row
 results[row['file']]=[en,ar,authority,why]
assert len(results)==150
results['content/lambda-calculus/syntax/unique-readability.tex']=['76-82','63-68','ac-next-initial','The new low ratio follows removal of the extra inequality and equalities. The proper prefix contradiction and both inductive uniqueness claims remain at lines 64–68.']
for name in ['base','current']:
 out=[]
 for x in read(s/name/'STRUCTURE.tsv'):
  n=x['file']
  if not x['flags'] and n!=flag[137]:continue
  y=results[n];out.append([n,x['flags']or'normalized letters',*y])
 assert len(out)==(150 if name=='base'else 147)
 write(s/name/'FLAG_REVIEW.tsv','file flags english_lines initial_ar_lines disposition reason',out)
 print(name,len(out))
