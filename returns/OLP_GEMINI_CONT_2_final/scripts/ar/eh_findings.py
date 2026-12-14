# SPDX-License-Identifier: MIT
"""English issues identified at the Arabic comparison stage in addition to the existing proposal ledger."""
from st_inspect import *
out=D.parent/'hunks'/'ENGLISH_FINDINGS.tsv'
records=[]
def add(i,a,b,why,fix):
 path=file(i)
 lineset=src(i,E).splitlines()
 frag='\n'.join(lineset[a-1:b])
 assert frag in src(i,E)
 touched=[p.stem.removeprefix('pr_') for p in sorted(P('inputs/open_pr_diffs').glob('pr_*.diff')) if ('diff --git a/'+path+' ').encode() in p.read_bytes()]
 records.append([path,str(a)+'-'+str(b),frag,why,fix,'No change to this point in '+', '.join('#'+x for x in touched)+'.' if touched else 'No supplied open diff touches this file.'])
add(201,51,62,'Induction begins at one die, but the theorem and induction step are unrestricted. The convention elsewhere begins natural numbers at zero.','Restrict the theorem and step to positive integers or prove the empty throw case and the step from zero.')
add(201,122,127,'Three continuation lines repeat equality immediately after a trailing equality at the line break.','Drop each trailing equality and retain the aligned leading ones.')
add(203,126,133,'Each of the two evaluations of bracketed terms prints equality on both sides of the line break.','Keep a single equals sign at the start of each continuation.')
add(203,158,166,'The two readings of the unbracketed term again have doubled equals signs across rows.','Remove the trailing equals sign from each unevaluated maximum.')
add(114,81,85,'The tuple has four fields but its gloss explains only the arity, conclusion and rule number.','Identify the second entry as the code of the single immediate premise derivation.')
add(114,100,105,'The condition checks length and entries but does not ensure that the outer number and both components actually code sequences.','Require valid sequence codes for the triple of objects before using the length and concatenation operations.')
add(114,190,203,'The existential right test bounds the variable and term codes but does not give the tests that ensure they code the required syntactic objects.','Require a variable code and an admissible witness term code before evaluating substitution.')
add(114,241,247,'The displayed subtree test can be vacuous on a malformed candidate. The argument presupposes a code of a tree of sequents.','First require a well-formed derivation tree code, then test the last inference at every subtree.')
add(115,255,262,'The natural deduction test similarly ranges over a subtree sequence without an explicit check that the candidate encodes a tree.','Conjoin the test for a well-formed natural deduction tree code with the bounded universal test.')
add(115,280,285,'Zero denotes absence of a discharge. A zero code on an open assumption must not be treated as a matching discharge higher on the branch.','Treat an unlabelled assumption separately and match only positive discharge labels.')
add(208,117,122,'Ruling out equality for the successor establishes the strict inequality for that successor. The text repeats the original assumption instead.','Keep the successor mark on the left element in the conclusion immediately before the analogous argument.')
add(208,217,222,'An automorphism of the underlying set alone does not ensure preservation of the formula introduced in the order language.','Specify the automorphism of the reduct to the order language, which preserves precisely the interpretation used here.')
add(211,111,113,'Two expansions are tested in parallel, but the first test uses semantic consequence and the second uses satisfaction.','Use the satisfaction notation for the first structure as well.')
add(212,49,58,'The construction says which sentences to add if inseparability persists but never states the successor sets when separation becomes possible.','Make each step start with its preceding set and leave it unchanged in the separable case. Add a witness only when accepting an existential sentence.')
add(212,183,188,'The last paragraph places a structure on the left of the entailment sign three times. These are assertions of satisfaction.','Use satisfaction for the combined set and the two individual sentences.')
add(219,13,23,'The opening includes order among the arithmetic symbols but the subsequent interpretation table omits the order relation.','Specify the ordinary strict order on natural numbers alongside the four displayed interpretations.')
assert len({tuple(r[:2]) for r in records})==len(records)
write(out,'file lines english problem correction pull_request',records)
print(len(records),out)
