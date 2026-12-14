# SPDX-License-Identifier: MIT
from pt_core import *
from sync_rows import rows,split
def old(i,j=0):return split(rows[i-1]['old'])[j]
fix(77,13,17,13,16,old(500),'Start with the explanation immediately after the title. The conventions for recursively expanding two abbreviations are absent.')
sub(77,24,24,19,21,r' و\FalseCl{}','','The discharge list omits classical falsity at this point.')
fix(77,30,30,26,29,old(500,2),'The topmost-position definition includes every sentence at that position with no exemption for nullary rules.')
fix(77,34,35,31,34,old(500,3)+'\nمتتالية أو متتاليتين أو ثلاث متتاليات أخرى، وجب أن تنتج منها تطبيقًا صحيحًا لقاعدة','The rules paragraph repeats the unrestricted top assumption and explicitly refers to one, two or three sequents.')
fix(67,130,131,125,128,ar(67,130).split(' كما تعطي')[0]+' وبموجب\n'+en(67,127).rstrip(',')+'،','Restore the two references to left disjunction in the forward contrapositive. The maximal pair, transitivity and the two additional proof systems were inserted.')
fix(99,25,27,24,27,old(507),'The definition requires a finite tree of signed formulas with the listed conditions. The nonempty branch and completeness convention was additional.')
fix(99,32,34,30,32,'  '+old(507,1),'Retain the single signed formula above the result. No special proviso about cut, identity or substitution accompanies that condition.')
fix(99,37,38,34,36,old(507,2)+r' \emph{مفتوحًا} فيما','The two complementary signs are the only closure test in the definition, without special clauses for the truth constants.')
fix(99,45,47,43,46,'  '+old(507,3),'The assumptions example has no finiteness or nonemptiness qualification and names the two complementary signs in its parenthesis.')
fix(102,32,35,32,35,'  لهما !!{tableau}s مغلقة.','The cut between the finite subsets follows immediately. No preliminary instruction renames all eigenconstants.')
fix(102,122,127,118,125,'','Delete the local correction notice and the second copy of the added uniform renaming rule before the left branch.')
fix(102,134,140,128,147,'  '+old(513,1),'Restore the omitted right-hand construction, the removed true-negation inferences and both closure arguments. The second cut on negation has no accepted counterpart.')
for a,x,y,note in [(16,15,17,'initial definition'),(31,30,31,'parenthetical account of signs'),(56,55,57,'closing validity criterion')]:
 k='a' if a==16 else ''
 sub(104,a,a,x,y,r'\iftag{FOL}{!!'+k+'{structure}}{!!'+k+'{valuation}}','!!'+k+'{structure}','Use the single structure token in the '+note+'. No propositional-only valuation switch occurs in this passage.')
fix(104,34,36,33,37,old(520)+' ولكل !!{main operator} ممكن في ال!!{formula}','The description starts from one signed formula above the derived one. The extra enumeration of exceptions concerning cut and equality goes beyond that definition.')
save('FOL')
