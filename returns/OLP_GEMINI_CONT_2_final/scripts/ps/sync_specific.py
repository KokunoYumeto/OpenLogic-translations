# SPDX-License-Identifier: MIT
"""Specific checks of statements with no reversible fragment or several flags in one hunk."""
checked="""128 66-71 Only the positive root is returned in the functional example.
129 64-71 The example starts from a natural number before discussing its two roots.
130 31-41 The graph relates the specified domain to the codomain.
135 69-96 The surjective version uses the enumeration letter when discussing an empty domain.
136 69-96 The alternate bijective version retains its own empty-set parenthesis.
138 61-69 The digit description gives the two indices in their printed order.
139 65-85 The diagonal construction gives both changes of binary digit.
145 48-58 The natural-number coding keeps the subscript on the string in the membership test.
147 47-57 Positive-integer coding likewise gives the indexed string in the two alternatives.
148 70-118 The infinite string example includes the tail of ones after the zeros.
149 101-116 The footnote treats the three strict-or-equal alternatives as exclusive.
150 57-76 The sum includes its stated starting term in the basis example.
151 76-88 The inductive step expands the numerator of the next sum before simplifying.
154 39-55 The nested implication closes its inner group before quantifier introduction.
155 65-114 The transitivity instance includes the grouping around the inner implication.
156 14-43 Both identity statements use closed terms.
157 62-100 The concatenation proof tracks the lines belonging to the second derivation.
160 43-81 Negation and implication to falsity occur in the original direction.
161 26-59 Modus ponens is named in conventional Pashto spelling.
163 123-162 The inconsistent-extension proof introduces its two assumptions together.
164 13-129 The conjunction-elimination example starts from the conjunction before applying its implication instance.
165 214-280 The substitution test in the contrapositive keeps the substituted formula in view.
166 83-129 The universal rule's premise and conclusion use the same matrix letter.
167 75-109 The companion interpretation is used for satisfaction after the transfer.
168 45-76 The entailment illustration has the first-order antecedent and conclusion.
169 63-79 The derivation discussion has separate universal and existential premises.
170 64-85 The metatheoretic equivalence distinguishes derivability from semantic consequence.
171 17-29 The interpretation list includes both predicate and constant tokens.
172 51-71 The assignment example lists members of the domain.
174 24-48 The symmetry instance substitutes into equality with the first term.
175 34-79 The second transitivity line supplies the equality of the first two terms.
176 94-116 The finite assumptions indexed by D end with the same bound used by the closed tableau.
177 20-40 The second finite subset is listed using the C family and its own last index.
178 57-105 The true negation expands with a false sign on the underlying formula.
179 114-151 The next construction calls for the negative negation rule on its indicated branch.
180 32-62 In the first conjunction tree the sign and first formula occupy separate macro arguments.
181 32-62 The second conjunction tree gives the sign and second formula separately.
182 35-86 The first disjunction tableau separates the false sign from the displayed disjunct.
183 35-86 The other disjunction tableau retains two arguments on the corresponding signed line.
185 11-47 The identity extension introduces a positive instance with the second term.
188 112-174 The positive universal case instantiates the matrix at the given term.
189 122-197 The negative universal case keeps the same matrix in the ensuing discussion.
193 129-149 Double negation on the atomic line opens the translation array.
194 16-35 The marriage example nests the quantifiers over the two sorts.
195 14-68 The relation-substitution discussion retains the atomic predicate occurrence.
196 135-167 The injectivity axiom compares the two successors before concluding equality.
198 72-127 The function-definition display has the original closing delimiters.
201 78-186 The transferred tuple is evaluated in the second assignment at the corresponding arguments.
203 33-52 The term construction draws its arguments from earlier entries.
204 114-209 The induction refers to the last entry of the formation sequence.
205 112-208 The conjunction case places its compound in the formula class for the same language.
206 28-58 The computability proof permits the function to be partial.
207 15-42 The argument treats an undefined value at the distinguished input separately.
212 52-92 The range argument uses the first decoded component as the search input.
216 12-99 The transition identifies the transitivity result among the following propositions.
222 30-52 The zero-bound argument observes there is no smaller natural witness.
223 10-49 The last bounded-search case returns the successor bound while retaining the parameters.
225 30-52 The projection sentence identifies the function by its selected coordinate.
228 13-76 The divisibility explanation uses the numerator and divisor in the printed order.
239 112-158 The nonzero left movement uses the changed tape position in the unchanged-square condition.
240 134-183 The preservation statement measures tape contents after the given number of steps.
241 171-192 The domain bound is the maximum of step count and input length, without incrementing either.
242 60-85 The one-state case repeats its initial state where required.
243 70-165 The nonzero left-move condition separates the boundary position from the ordinary case.
244 166-210 The model proof and exercise retain the primed theory and the displayed sentence.
245 28-120 The model assumption has the primed theory name.
246 35-95 The exercise specifies its numerical restriction before the construction.
248 64-91 The configuration lemma has the printed nonhalting hypothesis.
249 102-139 The first transition of the induction is allowed from stage zero.
250 240-303 The general left-movement clause has its original predecessor term.
251 240-309 The instantiated clause substitutes the numerals into the left-movement condition.
259 50-134 The successor and addition equality uses the indicated two arguments.
261 150-188 The converse discusses the theory needed to infer computability from representability.
268 77-118 The separation argument follows the source generalization step for the existential case.
269 83-118 The witness-substitution inference keeps the original existential grouping.
270 50-91 The quantifier property names the vocabulary with its additional symbol.
271 65-102 The relativization clause restricts the original domain by a one-place predicate.
272 24-48 The finite diagram construction uses representatives of the required classes.
273 12-54 The theorem's assumptions identify the class of abstract logics under discussion.
274 88-110 The displayed relation has its original three places in the auxiliary structure.
275 82-120 The ending specifies the family of partial isomorphisms between the two sides.
276 50-90 The model example binds the first coordinate in the indicated set of pairs.
278 87-141 The addition-axiom analysis separates its standard argument from the alternative.
279 19-40 The exponentiation proposition retains its printed restriction on the exponent.
280 37-67 The tangent formula closes its argument before the surrounding interval example ends.
281 46-78 The Hartogs argument invokes transitivity in identifying the smaller ordinals.
284 25-42 The converse excludes membership at the rank of the set itself.
285 10-47 The first cardinal condition concerns the size of the specified set.
286 35-68 Both directions of bisimulation name the agent in the indicated group.
287 18-23 Jaakko Hintikka appears in Latin script in the introductory paragraph.
291 111-125 The two restricted models are expressly called the same model in the accepted illustration.
293 11-36 The fixed-point conclusion uses the partial equality symbol.
294 79-104 The parameter identity preserves partial equality for the two computations.
295 21-44 The undecidability statement names consistent extensions of the interpreted theory.
297 14-44 The illustration supplies both powers as arguments of the operation.
299 60-72 The witness must code a proof of the named contradiction.
304 203-235 The averaging proof keeps nonstandard addition inside the displayed inequalities.
305 234-250 The block order is called denumerable without an inserted countability premise.
306 43-115 The successor calculation begins from the given order of summands.
309 31-65 Nonsurjectivity supplies an element outside the range.
311 57-76 The Beth statement is about a theory of sentences.
312 11-36 The enumeration stage uses the two enlarged vocabularies.
314 21-125 The construction specifies the first auxiliary expression as a sentence.
315 50-124 The estimate applies the printed cardinal bound in the counting argument.
317 25-51 The transported ordering binds distinct ordinals in its two places.
318 18-41 The naive equivalence class argument stops at the failure of a rank.
319 58-93 The rotation construction takes rational fractions of a turn.
322 189-216 The exceptional set of fixed points is removed from the sphere.
323 50-242 The range in the measure definition includes the possible infinite value.
324 50-242 The nonmeasurability argument quantifies over the rotations in the family.
325 37-81 The aleph enumeration uses the induction range printed in the text.
327 24-47 The bijection returns an ordered pair of restricted functions.
328 24-47 Currying starts from a function on the product.
329 55-80 The strict inequality is ascribed to Cantor's theorem.
330 33-67 The initial stage of the fixed-point construction names the cardinal associated with the set.
331 141-164 The enumeration retains the term at the source index, including its initial case.
333 10-30 The finite-support construction states the support condition before the recursion.
335 39-59 The exercise keeps the order of arguments in the finite-function notation.
339 92-119 The recursion basis includes the empty function.
342 88-151 The witness closure condition retains the list of arguments of the indexed formula.
343 32-48 The union binds the source index even where the expression inside uses a different index.
344 33-104 The surrounding paragraph introduces the weaker reflection principle.
345 7-23 Russell's class uses the negative self-membership condition.
346 24-53 The discussion introduces the predicative alternative at the source transition.
349 108-149 The pointwise limit is evaluated at the chosen input.
350 27-46 The epsilon-delta definition keeps the upper distance condition without a positive lower bound.
351 70-105 The Peano mapping is identified as continuous.
355 81-147 The singleton countermodel has the empty accessibility relation.
356 80-122 The two-world relation links the distinct worlds in both directions.
357 20-43 The primitive truth case uses the designated truth constant.
358 72-104 The first negation inference belongs to the displayed Dual derivation.
359 72-117 The subsequent negation line follows exchange in the same tree.
360 32-79 The negative induction case has the primitive-negation selector.
361 34-130 The final justification in the connective cases invokes the definition.
362 70-133 The biconditional induction branch begins with the original satisfaction test.
363 53-86 The second-order addition condition binds its auxiliary variable.
365 63-197 The assignment update evaluates the listed entries under the specified assignment.
366 104-132 The kinship reference uses a plural in Pashto.
367 49-72 The bound on the finite cardinalities is taken positive.
369 27-51 The power-set coding condition closes the nested quantified expression.
371 54-75 The finite orbit construction identifies its last element.
373 112-140 The reflexivity comparison retains the assignment argument where printed.
378 312-356 The diamond example keeps the exchange on the antecedent side.
380 81-96 The atomic case keeps equality between the two evaluations and the assignment.
381 102-121 The first conjunct is repeated in both Kleene tests before applying induction.
383 30-42 The sublogic proposition compares the two evaluations on a valuation taking classical values.
384 88-107 The contraposition argument uses the two entailment expressions with assignments.
386 102-145 The atomic cut analysis checks the falsity case separately.
394 49-76 The expansion property relates satisfaction to the selected sublanguage.
406 128-162 The integer example shows the image of the seventh input in the enumeration.
414 75-101 The exercise defines cofinite subsets relative to the naturals.
422 95-138 The Cauchy explanation introduces the illustrative sequence before the definition.
424 98-151 The arithmetic discussion considers the sum, difference and product of sequences.
425 115-202 The completeness argument treats a set of equivalence classes.
428 109-153 The ordered-field conditions distinguish zero and one.
433 58-90 The comparison with the bound applies to each element of the set.
437 23-51 The smallest successor-closed set contains the distinguished element.
438 25-63 The closure definition uses a map of the set into itself and a subset.
439 28-100 The closure lemma retains the same source and target for the function.
448 132-151 The first proper initial subsequence has length below the induction parameter.
449 132-151 The same upper bound is applied separately to the second initial subsequence.
464 12-65 The introductory sequent schema separates its two contexts.
472 43-96 The conjunction rule has two premises with their indicated contexts.
475 135-225 In the first incomplete derivation exchange follows the indicated backward step.
476 70-239 The next diagram completes the right subtree before joining the premises.
477 113-245 The subsequent diagram gives the left negation step explicitly.
478 136-294 The completed tree retains the final exchange at the indicated level.
479 65-264 The two candidate antecedents are compared in the backward conjunction example.
487 30-109 The left-implication case relates validity of the premises to the conclusion.
496 49-78 The explanation identifies the sentence at the bottom of the tree.
497 59-158 The second ordering instruction keeps the indicated side of the sequent.
506 41-111 The soundness proof distinguishes the multiple-premise inferences.
518 34-145 The explanation of closure concerns the two opposed signed occurrences.
539 17-142 The finite inconsistency argument begins from the assumed inconsistency of the relevant set.
543 188-238 The numbered derivation uses the displayed substitution instance.
547 34-95 The description of applying an inference rule preserves the named premises.
554 22-170 The compactness claim distinguishes its premise set from a formula.
558 18-196 The empty finite subset is considered explicitly.
567 63-99 The function congruence display uses the listed argument positions.
577 51-112 The construction decides membership for each sentence."""
checked+="""
581 12-100 The universal case compares the two assignments after updating the bound variable.
590 75-113 The multline calculation keeps its initial equality before the successive rewrites.
593 35-90 The padding discussion distinguishes the shorter sequence from its extension.
599 16-41 The introduction separates the two satisfaction notions being defined.
610 55-93 The arithmetic order formulas retain the printed definitions of strict order.
611 8-51 The ZFC name is in apposition to the name of the theory.
613 71-174 The ordered-pair discussion refers to both coordinates.
629 11-62 The branch argument concerns persistence of atomic formulas through the specified steps.
632 89-135 The completeness proof uses indices relative to the current maximum.
637 112-155 The repeated quantifier applications range over the terms available on the branch.
639 79-129 The contraction conclusion includes the remaining context.
640 88-131 The first biconditional exercise states the associated sequent rule.
643 178-225 The paragraph characterizes admissibility with preservation of height.
654 19-137 The base argument considers the stated side of conjunction inversion.
658 20-331 The quantifier argument follows the printed side conditions for substitution.
662 11-60 The general implication-left inference keeps the two premise positions.
664 52-112 The rightmost branch is present in the first classical proof tree.
665 116-144 The atomicity condition remains necessary in the accepted axiom account.
667 137-191 The induction considers the outer quantified form of the selected formula.
670 195-295 The eigenvariable restriction is checked at the source inference.
671 289-315 The third classical system uses the intended formula letter in its induction hypothesis.
673 10-43 The substitution lemma retains the source condition on the term.
674 38-94 The original universal-left tree uses the displayed instance in its premise.
675 40-117 The substituted tree has the corresponding changed instance at the same rule.
676 109-154 The regularity paragraph describes the resulting proof after renaming.
677 106-138 The induction in the regularity argument uses the number of dirty inferences.
678 115-155 The selected upper subproof ends at the premise of the inference being treated.
679 120-164 The next count of offending inferences is smaller.
683 52-92 The universal-left premise keeps both the instance and the retained universal.
685 30-54 Both single-premise alternatives for disjunction are printed.
686 47-78 The universal-left rule has its contextual formulas in the original order.
692 114-144 Proof height is measured by inference steps.
693 145-190 The multiset example compares the indicated contexts with their repetitions.
699 11-49 The paragraph for other cases names the inference being inverted.
701 10-58 The induction chooses the immediate subproof in the displayed configuration.
704 106-282 The reconstruction proceeds by adding the inference back to the transformed proof.
706 263-328 The exercise refers to the conjunction instance of the argument.
707 260-337 The following paragraph describes elimination after the preceding cut analysis.
709 85-122 The second identity-axiom subcase now has the printed proof index.
711 577-650 The existential-left diagram retains its source cut conclusion.
712 23-88 The second use of induction has the original height comparison.
713 264-400 Recombination of the premises uses right conjunction.
717 520-602 The ensuing exercise has the source numbering of cases.
724 349-437 The abstraction step chooses the specified object in the interpolation construction.
728 17-76 The implication introduction uses the displayed premise and its stated conclusion.
731 10-36 The prenex definition describes the position of quantifiers relative to the matrix.
734 78-139 The proof accounts for the case in which the selected inference is absent.
738 210-275 The existential-right conclusion is shown before the contraction.
739 14-55 The grafting example inserts the proof of the indicated formula into the detour.
742 99-151 The existential-elimination case retains the side condition on its parameter.
744 135-185 The renaming argument addresses the eigenvariables of the upper proof.
749 31-85 The construction clause states when the new inference is allowed.
750 112-184 The constructor diagram has the three separate premise positions.
754 25-249 The worked example projects a conjunct by elimination.
755 178-291 The height example assigns one step at the indicated proof.
756 182-273 The example distinguishes two open occurrences of the assumption.
757 9-29 The opening connects natural deduction to its sequent presentation.
759 70-120 The translated conditional introduction retains its premise context.
760 54-157 The induction names the translated proof supplied for its premise.
761 112-160 The second diagram includes the case of vacuous discharge.
763 12-32 The single conclusion is represented by the displayed singleton in the proposition.
764 25-66 The induction step specifies the final inference of the proof.
765 38-98 The weakening case is on the antecedent side.
766 51-187 The contraction case names the translated derivation.
767 91-179 The implication-introduction argument uses the translated premise proof.
768 117-198 The left-implication translation uses the two corresponding deductions.
770 82-154 The right-conjunction translation has one proof for each constituent.
773 16-108 The implication case includes the possibility of vacuous discharge.
774 20-113 The case where the second formula is falsity is separated.
775 63-122 Falsity in the first position is treated at the corresponding step.
777 8-46 The first proof supplies the antecedent of the implication.
778 7-39 The normalization introduction separates the proof from the occurrence it replaces.
782 10-60 The permutation example identifies the formula at the indicated occurrence.
794 45-95 The segment example begins at the conclusion of the named proof.
796 65-106 The length-one case has the required start and end conditions.
798 9-27 The opening connects cut-free sequent proofs to normal natural deductions.
799 20-111 The first corollary fixes its conclusion before the later case split.
805 72-129 The proof distinguishes the possible forms of the conclusion.
809 11-37 The binding convention restricts the variable to its indicated scope.
812 38-93 The explanation identifies application at the relevant term.
816 100-157 The rank argument uses the length of the formula being cut.
817 88-162 The application case includes inherited cuts of its subterms.
818 110-225 The disjunction reduction preserves the stated contributions of its subterms.
824 31-83 The term constructor pairs the conjunction proofs.
825 37-88 The typed introduction for a disjunction uses the corresponding injection.
826 91-140 The proof-term definition quantifies over the stated terms.
833 137-204 The letter in the reduction stands for the complete disjunction-introduction term.
843 67-103 The classical typed calculus is described with its original scope.
851 82-151 The block analysis restricts the chosen elements as in the statement.
852 121-176 The assertion about a least nonstandard block has the source hypothesis.
853 113-178 The halving assertion keeps the universal input before the existential witness.
858 50-112 The final union of the partial maps is the indicated isomorphism.
865 8-55 The unary-string interpretation gives the ordering on the intended domain.
869 9-30 The introduction describes the nonstandard structures collectively.
873 75-132 The compactness argument fixes a bound on the finite fragment.
874 141-174 The interpretation names agree with their grammatical antecedent.
875 56-71 The Beth statement has both directions of the equivalence.
879 111-158 Both starred contexts remain distinct in the consistency argument.
880 121-183 The combined model is described in the union vocabulary.
884 35-69 The fresh constants are introduced in the designated step of the separation proof.
888 68-118 The renaming condition names the primed structure.
896 82-123 The enlarged structure has the relation arity of the accepted argument.
901 36-118 The ambient frame has the letter used in the local figure.
905 33-66 The bounded-search proof joins the induction information with its current case.
908 43-77 The construction assigns a natural-number code to the indicated expression.
909 54-115 The prose recognizes the two forms of definition in question.
912 13-52 The prime-index notation is introduced within one parenthetical aside.
916 13-73 The coding discussion defines the sequence construct before using it.
920 10-43 The atomic coding proposition is a complete Pashto assertion.
925 66-119 The modus ponens item closes at the same rule boundary.
940 171-278 The correctness condition uses the proof variable throughout the displayed argument.
941 224-281 The proof description gives the sole formula on the right of the last sequent.
945 143-328 The correctness proposition has the proof-code argument in its specified position.
950 252-340 The final coded proof test has the two directions of the equivalence.
958 21-40 Tape content is described in the singular.
960 12-41 The computable-set question is phrased in terms of membership.
961 44-56 The conclusion refers back to the single computed function.
968 87-101 The final contradiction rules out the assumed halting test.
969 10-29 The reducibility explanation keeps the direction of relative difficulty.
971 19-45 The algorithm introduces the two inputs before describing its steps.
988 21-62 The definition retains the accepted behavior for an undefined input.
993 130-153 The last exercise asks for the machine simulation.
1002 11-77 The text considers both directions between indices and descriptions.
1003 25-114 The causal explanation belongs to the preceding claim about the coding.
1008 37-55 The machine input is the same sentence moved in the following step.
1010 89-149 The induction writes the configuration formula for the indicated stage.
1011 33-79 The semantic clause interprets the machine predicates at their arguments.
1015 65-119 The preservation requirement concerns the other tape squares.
1016 228-302 The boundary case of the left move gives an implication at the initial square.
1017 240-315 The instantiated boundary clause retains the zero numeral.
1023 224-312 The requirements paragraph distinguishes the formulas from the test for axioms.
1027 104-143 The historical account names Cantor and Dedekind among the contributors.
1028 156-203 The account of Brouwer's foundational position uses the translated name of the view.
1041 11-50 The otherwise branch in the equality characteristic function is retained.
1046 39-70 The introductory discussion states the representability convention.
1056 43-108 The proof-code argument uses the named representing formula.
1057 21-262 The bound term is read with the restriction on its quantified variable.
1058 138-235 The equality case compares the values represented by the two terms.
1059 113-210 The order case retains the successor term with its indicated index.
1077 16-42 The theory description has the grammatical agreement of its Pashto subject.
1081 54-102 The modus ponens line uses the specified proof references.
1085 78-127 The second incompleteness derivation uses the indicated consistency formula.
1091 46-82 The finite case of enumeration retains its source qualification.
1095 49-149 The assignment treatment includes the original relation-variable parameters.
1097 46-77 The finite-subset argument uses the bound actually stated in the proof.
1099 34-81 The second-order argument follows the printed definition of order.
1102 31-82 The infinitude clause retains the direction of the implication from membership.
1104 35-91 The aleph-one condition uses the displayed infinitude predicate.
1109 87-125 The coding condition has the source uniqueness requirement.
1111 9-29 The source zero term has exactly two abstractions, with the inner variable as body. No third abstraction or separate explanation of an extra input remains.
1115 10-29 The introductory problem concerns a function of several arguments.
1130 100-144 The induction substitutes the represented iteration count.
1135 14-175 The informal renaming discussion concerns a single bound-variable change.
1136 15-66 The compatibility definition introduces its conditions as a list.
1140 196-272 The displayed branch treats a variable absent from the free variables.
1141 145-232 The symmetry proof invokes the corresponding earlier renaming result.
1142 145-234 The reverse direction traverses the bound-variable changes backwards.
1143 204-253 The existence step precedes the ensuing corollary.
1144 204-262 The corollary explicitly refers to the twice-primed relation.
1149 30-75 The translation selects a name from the variables in the stated order.
1150 55-82 The reverse translation permits a variable satisfying the displayed freshness condition.
1158 29-107 The substitution proof has the case where the input variable has no free occurrence."""
checked+="""
1159 14-98 The free-variable theorem keeps its stated condition on the substituted variable.
1160 17-120 The substitution in the application reaches the specified subterm.
1164 10-55 Substitution is defined on equivalence classes of terms.
1165 32-88 The quotient example applies the operation to the indicated representatives.
1167 24-74 The application case identifies the first constituent in parsing the term.
1168 53-96 The induction establishes uniqueness for each of the two subterms.
1169 86-98 The restatement distinguishes both possible term constructors.
1173 11-65 The passage from parallel reduction to ordinary reduction gives the constituent steps.
1177 14-94 The abstraction clause retains the displayed abstraction on the resulting side.
1178 27-109 The development proof treats the general abstraction in the indicated case.
1180 13-106 The indicated reduction step is a single instance in the proof.
1185 57-81 The addition calculation uses the single-step reduction arrows.
1198 9-25 The opening comparison names partial recursive functions.
1205 18-59 The listed connectives are joined with the Pashto conjunction.
1209 31-61 The negation step identifies the immediate subformula used for induction.
1211 28-62 The Gödel matrix has the original negation entry.
1212 87-108 The Gödel converse stands without the suggested finiteness proviso.
1217 83-101 The Łukasiewicz converse follows the source without qualification.
1218 10-36 The introductory account distinguishes the additional truth value.
1219 19-47 The defining conditional uses the truth assignments under discussion.
1222 11-17 The accepted historical year is 1921, including in the edited Pashto paragraph.
1223 45-57 The conjunction equation repeats the ordering with false in first position.
1224 39-84 The discussion supplies the author's treatment of the connective in the printed account.
1226 207-242 The modal example ends in the undefined value in the stated countervaluation.
1231 14-27 The antecedent and the succedent end with the same subscript in the accepted sequent.
1232 20-41 The initial-sequent argument retains both disjuncts, including the shorter evaluation expression.
1236 32-46 The tree definition specifies inference rules for the connectives.
1237 36-64 The theorem and derivability definitions retain their separate conditions.
1241 50-93 The discussion lists the Aristotelian observations in their presented order.
1242 42-85 The paragraph identifies the observation under discussion before the next distinction.
1248 8-31 The substitution operation is distributed through the displayed compound formulas.
1249 54-100 The second duality proof retains the source satisfaction expression.
1255 19-64 The one-world counterexample lacks a reflexive edge.
1259 16-40 The standard translation closes its formula argument inside the correct scope.
1260 16-41 The transition introduces the translation before its recursive clauses.
1261 69-105 The interpretation proof uses the class of structures named in the English.
1264 9-30 The consistency discussion specifies the governing proof system.
1265 32-71 The argument obtains both sides needed for contradiction.
1266 42-101 The prose introduces the use of the derived rules.
1267 66-120 The two closing steps of the derived-rule proof retain the source annotations.
1268 64-115 The rewrite annotation identifies the replacing formula.
1269 21-95 The soundness statement keeps the original requirement on models.
1276 9-41 The theorem uses the accepted validity condition for the model.
1277 21-52 The basis invokes the axiom case of validity.
1278 26-54 The induction treats the indicated instances at the step.
1280 8-25 The formal definition of the canonical construction has the source consistency condition.
1281 117-131 The reverse biconditional argument only rules out joint membership in the indicated step.
1282 11-47 The determination claim keeps the consistency assumption at the theorem.
1283 11-30 The theorem begins with the source condition on the frame class.
1284 11-35 The following assertion retains its own frame-completeness hypothesis.
1288 12-58 The canonical valuation has its system superscript inside the formula.
1289 30-69 The primitive diamond alternative gives the accessibility condition in its own branch.
1292 41-145 The exercise condition spells out the conjunction selector.
1295 15-73 The filtration argument tests satisfaction in the indicated quotient model.
1297 9-63 The second model diagram includes its source accessibility arrows.
1298 71-110 The closure argument uses the scope of the original modal-set condition.
1299 9-40 The opening explains existence of a filtration for the stated data.
1300 76-119 The successor model's valuation refers to the designated positive integers.
1303 142-191 The binary-string example gives the corresponding worlds and relation.
1305 24-45 The relation count closes both groups in its finite estimate.
1306 40-68 The text identifies the bound as computable.
1307 66-84 The paragraph distinguishes the initial attempted construction from its subsequent repair.
1308 69-88 The equivalence condition uses the same formulas in the definition and explanation.
1312 15-59 The open branch supplies the model in the completeness discussion.
1313 21-65 The example treats the stated branch after saturation.
1315 35-101 The induction case retains the third formula letter.
1317 45-117 The false conditional uses the two signed constituents on the indicated branch.
1319 11-61 The countermodel is a countermodel to the named formula.
1322 55-103 The box example introduces the corresponding model construction.
1323 171-225 The diamond example has the false signed diamond occurrence.
1324 139-195 The positive occurrence in that example keeps its assigned prefix.
1329 12-27 The conjunction explanation uses the prefix of the original formula.
1330 73-112 The branch assumptions are stated before the rule condition.
1331 176-243 The restriction on the rule uses the indicated type of prefix.
1335 25-56 The extended satisfaction definition refers to modal formulas.
1337 104-228 The negative disjunction case stays an exercise with the printed signed formula.
1338 62-219 The negative box case chooses the witness world for the operand.
1339 62-223 The positive diamond case uses its corresponding witness.
1340 104-254 The transition still names the number of premises in the English.
1341 238-269 The concluding contradiction keeps the source proof symbol.
1348 68-105 The Dual argument has its original treatment of the biconditional.
1354 13-29 The introductory reference points back to one accessibility relation.
1358 10-37 The reminder discusses normal modal logic as stated.
1359 37-88 The properties are listed in the order used in the subsequent discussion.
1360 39-99 The examples concerning knowledge retain the source grouping of cases.
1362 66-90 The quotation closes at the end of the intended reading.
1364 45-83 The explanation of vacuous truth refers to the specified announcement.
1367 41-116 The indexed symbol in the knowledge clause denotes the operator for the named agent.
1378 18-68 The temporal formation clause preserves the displayed operator.
1382 118-154 The negation item describes what constitutes a construction.
1383 85-108 In the currying example the short subscript precedes the longer one.
1387 25-38 The paragraph calls the equipped set a topology in both places.
1388 22-31 The enumerated pairs begin with subscript one, then two.
1389 65-76 The partial-order proof invokes induction on the prefix itself.
1390 20-54 The introduction explains the choice of the prime-set method.
1391 49-58 The overview adds one formula in defining the next stage.
1392 79-90 The inductive step follows the basis which invokes the theorem.
1393 116-142 The selection argument counts at least one fewer eligible disjunction at a stage.
1395 31-42 The conjunction-introduction goal uses the first and second letters.
1396 68-98 The disjunction-elimination case retains the printed union in the second alternative.
1398 30-42 Both false-conjunction closures cite line four.
1399 15-25 The same-prefix conjunction explanation explicitly denies truth at other worlds.
1400 48-94 The assumption discussion uses the prefixes specified for the initial branch.
1402 25-35 The strategy is described as applying in the modal case.
1403 36-49 The interpretation condition relates a prefix to the adjacent extension.
1405 67-91 The falsity occurrence in the proof has no prefix argument in the accepted line.
1406 143-170 The false disjunction branch is an exercise with the unprefixed signed formula.
1407 153-185 The false conditional case has the signed implication itself under the new prefix.
1408 168-201 The extension proof proceeds directly from the interpretation claim to satisfaction.
1409 219-248 The final contradiction ends with the derivability sign.
1410 13-34 The parenthesis introduces the term for subjunctive conditionals.
1411 26-40 The Kennedy illustration treats conspiracy as necessary.
1412 40-56 The example assumes the Warren Report and absence of a conspiracy.
1416 11-32 The strict-conditional discussion introduces the case before its displayed test.
1417 27-39 The nonentailment display negates a material implication.
1418 15-24 The outer-space antecedent describes lighting the match.
1419 25-38 Both world descriptions use the verb for lighting.
1421 25-34 The spheres are assigned to the unindexed letter in the model.
1422 15-24 The opening closest-world claim has no existence qualification.
1423 59-68 The gray region is described simply as the smallest sphere.
1428 22-68 The two Hoover conclusions retain their respective conditional forms.
1429 54-78 The example retains the slash on the satisfaction symbol.
1431 10-20 The illustration begins without a smallest-sphere existence assumption.
1436 17-49 The vicious-circle principle is attributed in the passage where it is introduced.
1443 11-28 The stage argument retains the source choice of the indicated stage.
1446 14-69 The separation explanation has the original subject of the relative clause.
1447 5-16 The cited name is given in Pashto transliteration.
1448 25-33 The closing caveat explains the use of the name in context.
1450 17-77 The order-type argument follows the printed dependency order.
1454 22-118 The definition uses transfinite recursion in the indicated construction.
1457 11-57 The earlier principles follow from the named assumption in the discussion.
1462 10-52 The limitation paragraph identifies the difficulty at the specified step.
1464 4-20 The nonprovability claim preserves its printed hypothesis.
1466 27-55 The conclusion is expressed as a single grammatical claim.
1469 14-103 The continuum discussion relates the infinite cardinals under consideration.
1470 23-49 The paragraph states the range of the enumeration.
1471 99-144 The independence discussion poses the source consistency question.
1472 61-93 The Tristram account gives the count of days in the illustration.
1474 10-49 The opening assertion concerns transfinite cardinals.
1477 33-57 The choice-set paragraph gives the range without the proposed caveat about additional elements.
1478 35-65 The description quantifies over the indicated possible collections.
1482 185-236 The dimensional comparison retains the source contrast between cases.
1484 204-261 The measure discussion uses the source formulation of nonmeasurability.
1494 216-347 The concluding existential illustration gives the indicated membership conclusion.
1496 117-217 The contradiction step negates the stated inclusion in a union.
1497 114-180 The third proof begins the indirect argument by assuming the negation.
1498 51-197 The fourth proof combines the two inclusions as required.
1500 66-111 The expanded proof gives the purpose of the two membership arguments.
1505 1-10 The subfile declaration uses the relative path of the introduction.
1506 8-27 The introduction describes the use of induction before the formal rule.
1507 13-38 The finite construction condition applies to the inductively generated objects.
1509 73-128 The template distinguishes the basic atomic case from the inductive construction.
1511 30-79 The die example uses its six-sided initial case.
1515 68-155 The recursion discussion uses the specified starting string.
1520 23-43 The biography describes Tarski as the author of the stated work.
1543 12-38 The definition of a curve mentions continuity.
1545 10-49 The limit display retains the unpunctured distance bound.
1548 15-43 The opening date is given as a grammatical Pashto date expression.
1564 5-21 The passage refers to the process of forming the indicated objects.
1565 22-58 The enumeration discussion retains the printed nonempty qualification where stated."""
def specific(lines):
 out={}
 for s in checked.splitlines():
  n,where,reason=s.split(' ',2);i=int(n);a,b=map(int,where.split('-'))
  m=lines(i)
  if a>m:a=1
  out[i]=(a,min(b,m),reason)
 return out
clarified="""143 29-36 The triangular-number sum retains the strict upper bound despite the closed form and examples.
412 28-33 The next-cell observation decrements the column index without a positive-column proviso.
158 122-131 The finite-support proof names modus ponens specifically as the route from earlier lines.
536 125-132 The chosen subset collects the listed formulas that belong to the original context, without a restriction to premise steps.
235 116-128 The historical comparison credits the team named with Colossus in the text. No independent alternative programming history interrupts it.
985 116-122 The 1941 machine is placed in the parents' living room in the accepted account.
387 265-281 The contraction step follows the repeated construction without the expanded auxiliary proof.
705 277-284 The conclusion says that the earlier cuts remain present and have lower rank.
502 21-33 The equality-elimination proof introduces the displayed form directly after specifying the final inference.
503 37-47 The last satisfaction claim closes the argument. The additional paragraph interchanging the terms is absent.
661 12-40 The second focus formula is still called active in the proof-construction narrative.
729 47-56 The prose sequent for the third primed proof retains the duplicated context.
730 58-71 The final cut and the following contraction use the same contextual multiplicities as the accepted diagram.
938 177-193 The existential-right test begins with the printed bounded quantification without additional node tests.
942 16-45 The coding starts by describing labels on the inferences. No new preliminary normalization convention is imposed.
944 119-136 The assumption test bounds the index by the derivation code, not the length of the subtree sequence.
947 188-204 The implication-introduction clause begins with one premise and retains the source discharge test without an extra rule-number test.
951 249-266 The derivation predicate checks correctness throughout the subtree sequence. A label predicate has not been conjoined to it.
952 276-305 The path to an undischarged assumption is described by the original subsequence conditions.
1088 79-90 The line on consistency and unprovability cites the earlier equation in its printed form.
1258 37-56 The modal translation uses the displayed quantifier variables. No separate fresh-variable convention is added.
384 76-90 The contraposition argument uses the two entailment expressions with assignments.
1389 55-65 The partial-order proof invokes induction on the prefix itself.
1409 198-213 The final contradiction ends with the derivability sign.
1405 68-82 The falsity occurrence in the proof has no prefix argument in the accepted line.
1406 137-146 The false disjunction branch is an exercise with the unprefixed signed formula.
1407 146-158 The false conditional case has the signed implication itself under the new prefix.
1408 154-177 The extension proof proceeds directly from the interpretation claim to satisfaction.
1411 21-40 The Kennedy illustration treats conspiracy as necessary.
1412 33-54 The example assumes the Warren Report and absence of a conspiracy.
1423 55-68 The gray region is described simply as the smallest sphere.
350 27-46 The epsilon-delta definition keeps the upper distance condition without a positive lower bound."""
checked+='\n'+clarified
checked+='\n514 74-81 The positive universal formula in the second tableau closes directly at the math delimiter, without a trailing comma.'
