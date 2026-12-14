# SPDX-License-Identifier: MIT
"""Adjudications of ambiguous source fragments. Numbers address logical records, not physical TSV lines."""
cases="""5 65-68 The chapter import is present exactly once between set theory and methods. Matching the old methods line alone misses this insertion.
12 153-158 The conjunction case identifies the expanded conclusion with the two named sequent contexts. The older shorter line survives inside the expanded wording.
18 299-305 The prose occurrence in the right-conjunction argument uses the ordinary sequent macro. Proof-tree centering has a different purpose.
40 31-37 The composition components run from zero to one below the arity. The left-to-right wrapper preserves that order and the result still concerns the composite function.
67 251-281 The implication-elimination permutation appears once before the disjunctive case. Individual lines from the deleted duplicate recur in the surviving derivation.
78 50-54 The tableau begins with the accepted nested environments. An English-direction wrapper inside the width control changes the literal opening, without a second tree.
79 107-111 The end of the same tree closes both wrappers before the explanation. A short closing token alone cannot identify this instance.
109 161-165 The theorem names the equivalence classes and displays the equivalence relation. The translated noun phrase survives the insertion of the symbol.
110 169-173 The following exercise repeats the relation in the ordered-field claim. Its similar wording belongs to a distinct exercise.
115 68-72 The inverse construction names an injective function and an explicitly nonempty domain. Repeated prose about nonemptiness does not replace that formula.
131 93-103 The relation comparison follows the restriction definition. The local expansion distinguishing two restricted coordinates has no separate counterpart in the printed gloss.
140 139-147 The displayed diagonal starts with the bold zero and puts the bold three on the fourth row. The array takes precedence over the proposed prose description.
144 105-110 The exercise asks whether the inverse enumerates the product. There is no additional nonempty-pairs proviso or second domain task.
153 23-34 Keep the two quantifier rules in the numbered definition. The occurrence restrictions remain the ones in the English items, including the surrounding context.
187 67-73 The closed-branch contradiction names a structure beside the opposed signed formulas. A new branch switching to a valuation is absent.
230 164-171 The sequence concatenation test has separate bounded clauses with the original limits. It is unnecessary to nest one component under a new guard.
238 105-115 The configuration transition description preserves the term used in the English setup even where the displayed conjunction has free arguments.
303 202-206 The no-largest-block proposition is a direct assertion. It contains no added hypothesis naming a nonstandard model.
334 37-42 The limit line is the union of earlier powers. No zero-base exception splits the displayed clause.
375 173-178 In the reflexive row the initial box precedes the conditional T rules. It is not itself made conditional on primitive box.
376 196-203 The reflexive and transitive row keeps the initial box and the original order of the T and four entries.
377 205-213 The equivalence-frame row begins with the printed base rule and uses the original feature tags for the five rules.
390 25-33 Preservation of function values uses the stated domain test on arguments. No further premise tests membership of the value in that domain.
415 36-40 The image sequence is directly called an enumeration. Deletion of repetitions is absent between the image list and its target.
418 11-16 The overview ends with bijections with the natural numbers. It does not separately add finite initial segments.
427 84-88 The commented distributivity computation keeps the redundant summand occurring in the English comment. The active equality is a different line.
450 15-19 Both branches of the nested truth selection give the joining word. Pashto او is visible in each, including when falsity is disabled.
488 16-23 The inductive description moves from assumptions to construction from earlier derivations. There is no separate premise-free inference clause.
490 62-70 The backward development starts with the displayed tree. The three auxiliary names do not receive an additional pairwise freshness requirement.
509 104-115 The closed tableau with finite support is followed by the second set of assumptions. The proposed uniform renaming instruction is absent at that transition.
527 22-34 The accepted rules refer to the displayed context. Preserve the numbered list while excluding the extra choice of a finite witness set.
533 56-63 The monotonicity proof reuses a derivation from the smaller context directly. It does not split into two different support arguments.
541 136-145 The third line uses the smaller context. The following conclusion has only the transfer stated in the source.
544 13-21 The quantifier exercise gives the two schematic arguments directly, without a separate mutual free-variable condition.
576 141-160 The implication-elimination step and the two directions of introduction use the feature-dependent references printed in the proof.
591 101-107 The defined-truth selection has an empty alternative and the surrounding conditional closes before the tag block.
603 78-87 The semantic exercise begins at the question list. No new convention for defined falsity precedes that list.
616 56-61 The order relation is described as defined by the last axiom. The source does not reposition it by mentioning the induction schema.
617 79-87 The displayed comprehension family follows the words about sentences of that form. Neither a universal-closure instruction nor a freshness clause is added.
619 139-147 The translation array runs from the atomic clause through conjunction, disjunction, implication and the quantifiers. No separate negation line intervenes.
620 205-213 The forcing relation extends to arbitrary formulas as printed, without an appendix defining three further connectives by abbreviation.
622 55-63 The explanation proceeds from sort predicates and the stated conventions to the conclusion. It gives no additional nonemptiness or signature axioms here.
630 103-117 The indexed occurrence argument follows the named branch and stage. The longer selection proof based on a fresh least eligible index is absent.
633 12-20 The introduction begins from the definition of correct proof trees. It has no preliminary truth or biconditional expansion algorithm.
702 218-231 The quantified reduction uses the names in the two displayed end sequents. A new global renaming and rank argument is absent.
708 66-71 The positive cut-height cases are identified by the printed range C through D. The explanatory split involving a further case has been excluded.
710 157-169 After the cut the repeated right formula is still present, as is the printed left punctuation before the turnstile.
715 479-489 The second premise of the lower cut starts with the consequent and original context. It does not gain a copy of the antecedent.
727 1-19 The implication case opens directly with the final inference. Weakening to produce a retained-principal derived rule is not added.
735 145-157 In the transformed midsequent diagram the second proof is primed and the next label is the original third proof.
736 159-166 The prose names the weakening producing the second primed proof. It does not give a further construction of a third primed proof.
758 40-46 The list of potentially absent context formulas ends with the instance using the constant. The extra negated assumption is not listed.
762 11-20 Translation from the intuitionistic sequent system begins with the printed introduction. No independent definition of a shared-succedent variant precedes it.
771 197-205 The remaining rules close the analysis briefly. Additional worked introduction and elimination cases would extend the proof beyond the accepted ending.
791 108-119 The reference to the conversions table is followed by the remaining exercises. No added internal eigenvariable-renaming convention intervenes.
797 99-105 Cut length is the sum over maximal cuts. The definition ends there, without a zero-rank convention for cut-free proofs.
828 12-18 The editorial still says that product examples are absent and permutation and simplification conversions are uncovered.
859 147-154 The induction clause mentions the list of variables before the satisfaction equivalence. The proposed alternative on free-variable containment has not replaced that clause.
871 133-140 The sequence of assigned operations starts as printed, with the successor and addition assignments. There is no inserted assignment for zero at this point.
881 174-183 The construction ends with the brief treatment of constants. There is no supplementary instruction fixing interpretations of newly shared names.
882 12-18 The interpolation introduction starts from validity of the implication. An extra sentencehood premise is absent from that opening.
887 57-65 The satisfaction equivalence is followed by the isomorphism clause. A separate vocabulary-expansion axiom is not inserted between them.
895 78-89 The second sequence and its associated structures are introduced by analogy. Additional tagged sorts and a paired-subsequence construction would change the setup.
915 113-121 The list of sequence entries is followed directly by the next coding step. A new predicate testing valid sequence codes is absent.
931 188-197 The certificate is the code of a derivation of the nested conditional. The deduction-theorem equivalence has not been added as a separate proof.
937 161-174 The conjunction-right test begins with the printed bounded witnesses. No new parent or child node test precedes them.
943 97-108 The coding explanation passes to the primitive recursive relations. It does not introduce a separate exact tuple-shape predicate.
946 182-189 The equality introduction test begins with arity and discharge data. There is no leading test for the fifteenth rule.
948 208-215 The existential introduction test retains its premise count, discharge data and bounded witnesses without an extra test for the thirteenth rule.
949 218-227 The sentence condition and the first numbered rule are conjoined in the displayed disjunction. The proposal's different bracketing is absent.
966 185-190 The quine has two physical program lines and the quoted program contains the internal space. Literal line endings matter inside verbatim.
1004 84-92 The blank encoding is described by the single stroke and tape-end symbol. The additional allocation and extension algorithm is absent.
1044 53-63 The congruence definition introduces the modulus directly. Its statement has no new positivity premise.
1048 45-55 The characterization of computable functions names Peano arithmetic. The broader consistency and distinguishability conditions do not form a new hypothesis.
1079 15-24 The opening argument moves from the unprovability statement to the numbered derivability condition. A separate consistency qualification is absent in that sentence.
1086 53-62 After suppressing the theory subscripts the text proceeds to the displayed derivation without an additional equivalence of consistency formulations.
1112 14-24 The composition proof begins with the component functions. No separate restriction to total components is added at the opening.
1123 17-27 The fixed-point strategy is given for the displayed test. No added requirement of totality or separate closed representative qualifies this proof.
1127 38-46 The discussion absorbs the extra vector of parameters in the lambda notation. The application to that vector follows the printed example.
1188 57-66 The discussion speaks of terms computing fixed points. An additional distinction about numerical agreement on Church inputs is absent.
1194 11-18 The list is introduced by the fold display itself. No supplementary freshness condition is imposed on the two binder names.
1204 34-39 The defined-truth tag has the empty inner alternative and ends before the paragraph on common connectives.
1214 16-24 The numerator uses the printed weak bound and the finite denominator is one below the subscript. The proposed stricter range is absent.
1270 63-68 Necessitation starts with a single premise and ends with the boxed formula. The following definition boundary remains in place.
1286 64-74 The single-model explanation proceeds from the existence of a world without inserting an extra consistency hypothesis.
1318 208-218 The finite satisfiability proof ends at the containment argument. There is no supplementary conversion for arbitrary premise sets after it.
1326 38-43 The nested diamond selection closes before the explanation of prefixes. The fallback diamond remains available.
1343 11-21 The editorial ends before the tableau discussion. It does not contain a newly imposed connective fragment or preprocessing step.
1346 321-330 The cut example keeps the two formulas on the right in their original order before negation moves across.
1460 7-17 The nonaxiomatizability theorem starts with the printed ZF assertion. The proposed extra restriction on the reflection stage is absent.
1461 69-73 The commented Separation calculation preserves the ending delimiters of the accepted source. Its status as a comment does not license a new formula.
1465 17-24 The model in the cumulative hierarchy leads straight to the printed consistency claim. No extra relative-consistency proof is inserted.
1504 7-10 The file identifier names the methods part and its proof and definition components. The Pashto optional locale argument is local metadata.
1508 87-96 The operator explanation describes joining less complicated formulas. The proposed classification by unary and binary arity is absent.
1553 108-117 The original follows-by proposition is present. The earlier line wrap belonged to a separate node predicate that is no longer in the proof."""
manual={}
for line in cases.splitlines():
 i,where,reason=line.split(' ',2)
 x,y=map(int,where.split('-'))
 manual[int(i)]=(x,y,reason)
upstream="""1 19-23 The epistemic logic introduction prints the first name Jaakko along with Hintikka.
2 14-18 Russell's contradiction has the same set on the two sides of the membership equivalence.
3 9-12 The heading uses the plural Pashto word for notations qualified by primitive recursion.
4 9-12 The functions heading uses the adjectival form for primitive recursion.
6 40-55 The quantified deduction case ends with derivability of the conditional from the original context.
7 241-250 The universal scope ends before the implication in the first-axiom instance.
8 122-130 The second representative carries the prime in the negative satisfaction assertion.
9 65-72 The grammatical qualifier of structure expresses nonenumerability directly.
10 251-265 Negation elimination gives falsity before the classical discharge, and occurs on the subsequent pair as well.
11 139-149 The last proof-theoretic exercise uses the local proposition reference.
13 177-185 The second disjunct is substituted for the first in the parallel case.
14 195-211 The right-implication discussion identifies the conclusion by the two contexts and uses it again in the validity claim.
15 221-234 The universal-left case identifies the final sequent after its two alternatives.
16 236-254 The universal-right argument separates the universal conclusion from the other antecedent and succedent cases.
17 280-292 The right premise in cut forces the sequent between the two remaining contexts.
19 167-186 Satisfaction is shared across the feature branches rather than repeated inside them.
20 208-217 The ordered pair one and three is excluded from the interpreted relation. The assignment belongs to satisfaction, not to the relation symbol.
21 276-289 The two quantified negations in the existential option close within their respective groups.
22 304-313 For values two, three and four, the negative relation test puts the variable first.
23 327-337 The nested example distinguishes both values of the first witness.
24 344-355 The final alternatives are indexed by one common domain element.
25 355-365 The counterexample uses four when the first value is one and one when the first value is two.
26 116-139 The consistency exercise describes the left-hand side once.
27 17-23 The Church biography gives the fellowship and its two-year duration.
28 31-46 The statement about validity is Church's theorem. The biographical closing date is kept distinct from the thesis discussion.
29 163-173 The zero-bound case calls the empty conjunction true.
30 28-42 The first incompleteness proof uses the terminology selected for axiomatization in this context.
31 57-68 The Presburger example locates truth in the indicated structure.
32 130-146 The first constructor pairs the first proof with tag one and the second pairs the second proof with tag two.
33 193-209 The tableau soundness ending has the accepted contrapositive and its original derivability symbol.
34 117-147 The exercise asks why the definitions work. Neither the multiplication hint nor a derivation of the zero case interrupts the example.
35 22-46 The defining equation for the fixed-point example uses the addition term on the recursive result.
36 154-166 The weaker combinator comparison names the Church combinator.
37 168-176 The summary uses the common reduct of the Church term and its application under the function.
38 15-25 The result of minimization has the same function name in the statement and display.
39 32-44 The recursive search term applies the recursive parameter at the next stage.
41 64-76 The right side of primitive recursion names the step function and the surrounding prose explains iteration.
42 15-27 The domain of the relation has the same arity as the list of numerals.
43 11-18 The introductory letters designate variables and terms in the translation.
44 34-45 The example illustrates how cumbersome the fully parenthesized term is.
45 46-52 The application exercise asks for the grouping required to form a term.
46 230-243 The existential introduction paragraph states the existence and property without an extra relative clause.
47 283-296 The conclusion is independent of the extra assumption that the chosen object belongs to the set.
48 67-84 The expanded absorption proof lists both membership obligations for the first inclusion.
49 84-102 The second conclusion in the expanded argument has the intended set membership.
50 42-61 The forth argument covers an already mapped element and choosing an image from an empty partial map.
51 110-130 The interpretation in the target structure carries the prime while the argument of the isomorphism uses the original interpretation.
52 69-85 The English selects a subsequence on the first side and treats the other family by analogy. The added common-subsequence prescription has been removed.
53 78-89 Completeness supplies the negated formula when the positive formula is absent.
54 56-91 The serial Euclidean example places its arrows inside the displayed model.
55 98-114 The first proof item treats symmetry and the corresponding diamond variant.
56 114-133 Transitivity precedes the final Euclidean case in the proof list.
57 136-148 The odd and even worlds have the contrasting truth values used in the valuation example.
58 81-123 The five propositional induction headings each enclose the exercise choice.
59 125-142 The box case places the induction heading before the exercise branch.
60 143-162 The diamond heading surrounds the proof selection independently of the preceding box case.
61 70-83 The initial partition is presented as an attempted construction, followed by the division into classes.
62 248-263 The countermodel description makes the assumptions true and the conclusion false.
63 161-178 The disjunction reduction inverts the right rule on the first proof and the left rule on the second.
64 69-79 The introduction uses semantic consequence from the given context in its soundness argument.
65 147-164 Renaming chooses a constant absent from the proof before the indicated inference.
66 166-187 The induction decreases the number of dirty inferences.
68 13-24 The terminology calls eliminable segments cuts without duplicating the naming verb.
69 145-180 Nontermination is introduced by a single conditional in the failure-branch discussion.
70 21-34 The fairness condition ends as a complete Pashto sentence.
71 55-67 The common formula required for closing the sequent is atomic.
72 74-84 The left conjunction expansion uses the two successive indices above the current maximum.
73 85-95 Each separate right conjunction premise uses the next available index.
74 97-107 The left existential instance uses the next index with the fresh constant.
75 108-123 The right existential reduction retains the term selection and the fallback in the printed rule.
76 125-136 The stopping explanation requires a shared atomic formula.
77 22-36 The initial list assigns false to the fourth letter, as in the explanation of the example.
80 119-137 The selection step calls for a non-atomic formula with the stated exclusions for repeating rules.
81 139-154 The finite open branch is considered after the repeated quantifier applications at the available terms.
82 165-176 The last proof tree opens inside the bounded-width display.
83 189-198 The last proof tree and its enclosing display close before the document ends.
84 7-17 Proof theory is included. The overview no longer instructs omission of this part.
85 35-43 The domain and range are connected once in the function explanation.
86 68-73 The table label follows the typed rules identifier of the source.
87 35-49 The case construction uses the two indexed binders consistently in the assumptions and term.
88 49-58 The claim says exactly one type when a type exists. The parenthesis سم ثبوت ترم وي explicitly equates this case with being a correct proof term, and the proof only calls for induction.
89 60-69 The reference points to the typed rules table whose identifier ends with the intuitionistic propositional suffix.
90 33-50 The exclusive-or display places the left and right rules in the source order.
91 322-352 Both universal conclusions use the right universal rule.
92 355-378 The existential contraction argument retains the term instance through the induction step.
93 108-117 The intuitionistic table uses the matching first-system identifier.
94 35-50 The two single-premise disjunction alternatives occur with the right-rule annotations.
95 83-94 The third intuitionistic calculus has its own table identifier.
96 132-142 Agreement on the variables occurring in the same formula governs local determination.
97 73-82 The scope-domain gloss closes its parentheses outside the math.
98 28-45 The implication under satisfaction is delimited before the surrounding argument continues.
99 25-45 The comparison stipulates injectivity on the indicated input set and ends after naming the relation, without an added argument about extending injections.
100 44-54 The equinumerosity criterion restricts the relevant injectivity test to the specified domain.
101 88-106 The infinite successor argument uses the printed reference on the natural-number construction.
102 43-66 The ordering relation concerns pairs of elements from the disjoint sum.
103 96-106 The tagged carrier uses ordinary union of the two products.
104 95-114 The zero summand contributes the empty set to the carrier. The successor calculation passes directly to the nonzero limit case.
105 57-64 Both requested rank equalities are explicit, including the case with ordinal addition by two.
106 143-175 Both occurrences of the replacement image close the two arguments of the defining formula.
107 128-139 Real numbers are identified with classes of equivalent sequences.
108 146-157 The definition of positivity compares the class with real zero.
111 146-155 The remaining verification is described by a complete noun phrase.
112 46-61 Nonemptiness of the collection supplies a cut before nonemptiness of an individual cut is used.
113 53-57 The juxtaposition abbreviation stands for the parenthesized product.
114 51-58 The order explanation uses the same direction of subtraction in both tests.
116 50-55 The two equivalences in the helper proposition include the blank first argument of the last expression as printed.
117 63-71 The proof gives the cardinal-equivalence readings of its two bijections.
118 88-101 Branch maximality quantifies over the difference from the given carrier set.
119 130-141 The instruction for filling the array has one membership biconditional.
120 31-45 The third occupied place of the first row is the pair zero and one.
121 36-48 The subsequent rows proceed from the pair with first coordinate two to that with first coordinate three."""
u={}
for line in upstream.splitlines():
 i,where,reason=line.split(' ',2)
 x,y=map(int,where.split('-'))
 u[int(i)]=(x,y,reason)
assert not set(u)&set(manual)
assert set(range(1,122))<=set(u)|set(manual)
