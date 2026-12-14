# SPDX-License-Identifier: MIT
"""Additional source issues from the Arabic comparisons, with the original accepted passages."""
from st_review import read,write,P
from pr_map import H
D=P('run/records/ar/structure')
orig=read(D/'REPAIR.tsv')+read(D/'REPAIR_484.tsv')
prose={int(x['span']):x['file'] for x in read(D.parent/'prose/REVIEW.tsv')}
rows=[]
def add(n,start,end,problem,correction,pr=None):
 f=orig[n-1]['file'] if isinstance(n,int) else n
 source=(P('trees/en')/f).read_text(encoding='utf-8-sig')
 text='\n'.join(source.splitlines()[start-1:end])
 assert text and text in source and all(x[:2]!=[f,str(start)+'-'+str(end)]for x in rows)
 if pr and len(pr)==6 and pr[3]=='-':
  assert H[pr]['path']==f
  pr='#'+pr[:3]+' hunk '+pr[-2:]
 if not pr:
  parts=sorted(set(k[:3]for k,x in H.items()if x['path']==f))
  pr='No matching hunk in '+', '.join('#'+v for v in parts) if parts else 'No supplied open diff touches this file.'
 rows.append([f,str(start)+'-'+str(end),text,problem,correction,pr])
add('content/sets-functions-relations/inductive-defs-proofs/introduction.tex',93,98,
 'The first placeholder is an article instruction without its required word. It consumes the next delimiter or operator when tokenized. The closure statement is also missing a preposition.',
 r'Use !A in all six positions paired with !B, and write “closed under these functions”.','472-18')
add(39,25,30,'The rules allow the parameter to occur independently inside the formula being generalized. For instance, reflexivity could then be generalized on just one side of an identity.',
 r'Require a constant absent from the premise context, the side formula and the uninstantiated matrix in each rule.','474-01')
add(46,38,45,'The two propositions allow terms outside the closed-term scope of both identity axioms at line 23.',
 'Require a closed term in reflexivity and two closed terms in the substitution proposition.','474-05')
add(48,53,60,'An added assumption can contain a parameter used by a quantifier rule. Its side condition may fail for the larger premise set.',
 'Define derivability via a finite witness and retain that witness as a subset of the enlarged premise set.','474-07')
add(50,28,31,'Reversing the deduction theorem still leaves truth as a premise. The conclusion asserted here no longer has that premise.',
 'Invoke the theorem of truth and modus ponens to conclude generalization from the original premises.','474-11')
add(50,35,39,'The two tagged instantiations omit the restriction under which the corresponding axioms have been declared.',
 'Introduce the list with the condition that the instantiating term is closed.','474-11')
add(69,92,104,'An arbitrary term may contain a free variable. Its inequality with a constant need not be a sentence and its value depends on an assignment.',
 'Use closed terms in the definition of coverage and throughout the set of inequalities.','473-10')
add(69,117,120,'The witness model uses the enlarged language. Its new constant is itself a name for the proposed unnamed object.',
 'Pass to the reduct to the original language and compare the value of the added constant in the expansion with the values of closed terms in the reduct.','473-11')
add(73,79,81,'The term-value statement gives no restriction on the term although the domain consists of closed terms and there is no variable assignment.',
 'Quantify the displayed identity over closed terms in the language of the construction.')
add(74,27,30,'The term construction uses a witness expansion. The original language may have no closed terms at all.',
 'Bound the domain by the closed terms of the countable expansion, then take the reduct to the original language.')
add(74,41,45,'The identity-free construction is said to have every term in its domain, including terms with free variables.',
 'Identify its domain with the closed terms of the witness language and use the countably many witness constants to establish infinitude.','473-18')
add(77,163,165,'The quotient valuation statement leaves its argument unrestricted although the equivalence relation is defined on closed terms.',
 'State the valuation identity for each closed term.')
add(89,58,61,'This summary excludes the eigenparameter from every premise. The universal introduction premise contains it, and existential elimination uses it in the discharged temporary assumption.',
 'Refer to the distinct freshness conditions already stated for each quantifier rule, including the temporary-assumption exception.','474-35')
add(92,211,213,'The announced list of inferences with multiple premises omits negation elimination.',
 'Add negation elimination to the list before the presentation-dependent last cases.','474-41')
add(96,51,68,'A sequent has finite contexts. The proof turns an arbitrary set of premises into the whole antecedent in each direction.',
 'Take a finite witness in each direction and use exchange and weakening as needed to display the negated premise before the cut.','474-51')
add(103,97,102,'The stated equality of antecedents holds only for left weakening. Right weakening preserves the antecedent.',
 'Give the two cases explicitly, enlarging the antecedent on the left and the succedent on the right.','474-65')
add(prose[10],124,126,'Attaching a tableau may introduce an eigenconstant already present in the other premises or above the attachment point.',
 'Freshen the eigenconstants on both sides before attaching the closed tableaux.','474-71')
add(109,39,42,'The hypotheses require agreement only on symbols in the formula. The auxiliary claim nevertheless asserts agreement on every term.',
 'Restrict the induction to terms whose constants and function symbols occur in the given formula.','473-47')
add(117,84,85,'The two exercises use a bottom symbol without specifying its reading in presentations where it is not primitive.',
 'When falsity is defined, specify an abbreviation by the negation of a universally closed tautology.','473-58')
add(134,126,129,'The sequence starts at index zero, so a sequence with last index n has length n plus one. The induction hypothesis as written can exclude the immediate predecessor.',
 'Index the induction hypothesis by the last index of the formation sequence.','473-63')
add(134,143,147,'A proper prefix ending at the preceding index can have exactly n entries. The strict length bound fails in that case.',
 'State that the final indices of both proper prefixes are strictly smaller than n.','473-64')
add(138,20,25,'The argument needs an induction measure for derivations from assumptions. The third semantic fact concerns finite subsets, while the second licenses detachment.',
 'Induct on derivation length and cite item two of the semantic facts in the propositional syntax and semantics chapter.','473-67')
add('content/second-order-logic/metatheory/compactness.tex',33,36,'The noncompactness theorem repeats the key of the undecidability theorem in undecidability-and-axiomatizability.tex line 15.',
 'Give the noncompactness theorem its own key, for example thm:sol-not-compact.')
add(prose[3],96,100,'An arbitrary model need not supply the countability asserted by the proposition. The proof subsequently establishes finite satisfiability only.',
 'Apply downward Löwenheim–Skolem in the countable expanded language before taking the reduct.','477-55')
add(192,84,90,'Requiring a successor for every configuration is incompatible with the last configuration of a halting run.',
 'Allow finite and infinite runs, impose the transition condition only where a successor exists and end a finite run at a configuration with no instruction.')
add(200,55,57,'The stroke edge declared as a loop at A names B as its destination. That disagrees with scanning the first block in the initial state.',
 'Make the stroke loop at A end at A and keep the blank transition to B.')
add(187,74,76,'The first component of the combination declares a stroke loop from A with endpoint B.',
 'Use A as the endpoint of the initial stroke scan in this component diagram.')
add(187,97,99,'The second rendering of the adder again gives the initial self-loop a different target state.',
 'Change the target of the edge on line 98 to A so that the first blank is reached before the state changes.')
add(187,127,129,'The final combined diagram repeats the contradictory endpoint for the stroke loop leaving A.',
 'Keep the machine in A while reading strokes and switch to B when it reads a blank.')
add(203,239,242,'The impossibility argument requires effective proof enumeration. Without that restriction one could declare all finitely valid sentences axioms.',
 'Restrict the corollary to effective proof systems, for example systems with decidable finite proof checking.')
add(216,236,239,'The induction conclusion again quantifies over times after the first halt, where no configuration is specified.',
 'Conclude the configuration assertion only for times no later than the first halt.','Related #475 hunk 74 restricts the lemma but does not change this closing line.')
add(225,34,36,'The proof of the fifth-rule case prints the free-variable operation as two ordinary italic letters.',
 r'Use the defined operator \FV{N} in the freshness test.')
add(234,28,29,'The last parallel rule lacks the established operator markup for its free-variable condition.',
 r'Typeset the free-variable set as \FV{N}.')
add(234,53,56,'The complete development clause repeats the freshness test using plain letters in the cases display.',
 r'Use \FV{N} for the set in this side condition.')
add(286,22,24,'The eta contraction display spells the free-variable operator as ordinary factors.',
 r'Use \FV{M} in the proviso on the abstraction.')
add(286,52,54,'The extensionality condition uses the letters FV in place of the declared operator.',
 r'Apply \FV{MN} to the full application in the side condition.')
add(286,81,84,'The last proof changes the extension label to plain text in one equality and prints an unformatted free-variable operation.',
 r'Use \equal[\ext] throughout and write the side condition with \FV{M}.')
add(302,41,46,'The definition and well-definedness argument switch the free-variable operation to adjacent ordinary letters.',
 r'Use \FV{M} and apply the same operator to each indicated representative.')
add(302,74,76,'The final condition on substitution into classes again prints the free-variable predicate as separate letters.',
 r'Use \FV{R} in the condition on the variable.')
write(D/'ENGLISH_FINDINGS.tsv','file lines english problem correction pull_request',rows)
print(len(rows),'additional source observations')
