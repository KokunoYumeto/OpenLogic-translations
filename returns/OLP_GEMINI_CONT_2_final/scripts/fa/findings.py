# SPDX-License-Identifier: MIT
import sys
sys.path.insert(0,'run/scripts')
from events import *
f=R/'ENGLISH_FINDINGS.tsv'
def finding(path,a,b,why,correct,pr):
 n='content/'+path+'.tex'
 en='\n'.join((Path('trees/en')/n).read_text().splitlines()[a-1:b])
 item=[n,f'{a}-{b}',en,why,correct,pr]
 key=(n,f'{a}-{b}',why)
 if key in prior:assert prior[key]==item
 else:
  with f.open('a',newline='')as u:csv.writer(u,delimiter='\t').writerow(item)
 add('en-'+Path(n).stem+'-'+str(a),'fa','accepted English',n+' '+item[1],'ENGLISH_FINDINGS.tsv, '+n+' '+item[1]+', '+pr,why+' '+correct,'finding',review)
prior={(r['file'],r['lines'],r['problem']):list(r.values()) for r in read(f)}
finding('incompleteness/arithmetization-syntax/coding-terms',76,78,'The individual bounds on the entries do not by themselves prove the asserted bound on the code of their tuple. An argument for the tighter bound is missing.',r'Use \(\fn{sequenceBound}(y,y)=p_{y-1}^{y(y+1)}\) as an inclusive bound for the witness since the arity and the individual entries are below \(y\). This suffices for bounded search.','No. #476 addresses the symbol index and the subsequent formation length argument.')
finding('methods/induction/strong-induction',16,20,'Zero has no predecessor among the natural numbers in this indexing.','State the predecessor version of the induction step for positive k and keep P(0) as its separate basis.','No. #471 changes the strong induction hypothesis later on.')
finding('computability/recursive-functions/partial-functions',19,22,'An explicit definition of a class need not give a total computable evaluation procedure for an enumeration of that class.','Restrict the claim to uniformly effective enumeration of total computable functions with a total evaluator.','No open request changes the scope of the diagonal claim.')
finding('lambda-calculus/syntax/unique-readability',76,81,'The inference to a proper prefix assumes distinct left substrings. A second construction can split the expression at the same place.',r"First suppose \(P\ne P'\) and rule it out by the prefix lemma. For equal components use the induction hypothesis to identify the constructions.",'No open request handles the equal left substrings here.')
t='proof-theory/propositions-as-types/types'
finding(t,14,17,'Specifying types of free variables alone does not establish the existence of a proof for a raw expression.','State uniqueness conditional on admitting a typing, reconstructing the proof with the assumptions actually used.','No. The neighbouring type chapters in #483 do not add this hypothesis.')
finding(t,20,21,'The constraint applies to free variables alone. Other entries can assign two types to the same name, which is problematic under extension.','Require a partial map from variables to types covering the free variables and use fresh binder names on extension.','No. The context definition has no matching open hunk.')
finding(t,61,64,'The abstraction and case premises extend the ambient context with local assignments.','Specify the common ambient context and its local extensions under binders.','No. No open request changes this account of the binder premises.')
finding(t,98,101,'A nonempty typing context may contain unused variables even if the term is closed. The inference lacks a strengthening argument.','Remove unused declarations by induction on the typing derivation, then invoke consistency for the empty context.','No. The closed-term conclusion here is separate from normalization in #483.')
finding('set-theory/ordinals/replacement',63,67,'Evaluation at arbitrary elements of A is undefined when the domain of the set function does not contain A.',r'Assume \(A\subseteq\operatorname{dom}(f)\), or range over the intersection with the domain in the displayed image.','No open request changes the domain of evaluation here.')
finding('proof-theory/sequent-calculus/quantifiers',35,37,'Set comprehension suppresses repeated members of a sequent multiset. Two copies of the same formula must still have two images.','Apply the substitution once per occurrence and preserve multiplicity, including when different formulas acquire the same image.','No. #482 makes the term closed in the preceding condition.')
finding('proof-theory/sequent-calculus/invertibility',192,195,'Freshness for the succedent alone does not meet the induction hypothesis for the quantified formula and the rest of the antecedent.','Choose c absent from the entire conclusion, including the antecedent and the quantified formula.','No. #482 treats a different substitution in the preceding case.')
finding('first-order-logic/syntax-and-semantics/formation-sequences',186,188,'The quantified clauses that follow use a variable x which the list of witnesses omits.','Include a variable x alongside the earlier indices in the description of the quantified alternatives.','No. #473 changes the bound on the sequence length immediately above.')
