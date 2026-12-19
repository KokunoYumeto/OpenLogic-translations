# Derivation Systems

*Sets, Logic, Computation · Chapter 9 · Richard Zach · Open Logic Project*

[EPUB](https://raw.githubusercontent.com/KokunoYumeto/OpenLogic-translations/refs/heads/review/open-logic-readers/reader-library/derivation-systems/derivation-systems.epub) · [Offline HTML](https://raw.githubusercontent.com/KokunoYumeto/OpenLogic-translations/refs/heads/review/open-logic-readers/reader-library/derivation-systems/derivation-systems-html.zip) · [Editable sources](https://raw.githubusercontent.com/KokunoYumeto/OpenLogic-translations/refs/heads/review/open-logic-readers/reader-library/derivation-systems/derivation-systems-source.zip)

This reading gives the formulas in words. The [reader library](https://github.com/KokunoYumeto/OpenLogic-translations/tree/review/open-logic-readers/reader-library) offers the chapter in HTML and EPUB with mathematical notation and the complete book in both formats.

## 9.1 Introduction

Logics commonly have both a semantics and a derivation system. The semantics concerns concepts such as truth, satisfiability, validity, and entailment. The purpose of derivation systems is to provide a purely syntactic method of establishing entailment and validity. They are purely syntactic in the sense that a derivation in such a system is a finite syntactic object, usually a sequence (or other finite arrangement) of sentences or formulas. Good derivation systems have the property that any given sequence or arrangement of sentences or formulas can be verified mechanically to be “correct.”

The simplest (and historically first) derivation systems for first-order logic were *axiomatic*. A sequence of formulas counts as a derivation in such a system if each individual formula in it is either among a fixed set of “axioms” or follows from formulas coming before it in the sequence by one of a fixed number of “inference rules”—and it can be mechanically verified if a formula is an axiom and whether it follows correctly from other formulas by one of the inference rules. Axiomatic derivation systems are easy to describe—and also easy to handle meta-theoretically—but derivations in them are hard to read and understand, and are also hard to produce.

Other derivation systems have been developed with the aim of making it easier to construct derivations or easier to understand derivations once they are complete. Examples are natural deduction, truth trees, also known as tableaux proofs, and the sequent calculus. Some derivation systems are designed especially with mechanization in mind, e.g., the resolution method is easy to implement in software (but its derivations are essentially impossible to understand). Most of these other derivation systems represent derivations as trees of formulas rather than sequences. This makes it easier to see which parts of a derivation depend on which other parts.

So for a given logic, such as first-order logic, the different derivation systems will give different explications of what it is for a sentence to be a *theorem* and what it means for a sentence to be derivable from some others. However that is done (via axiomatic derivations, natural deductions, sequent derivations, truth trees, resolution refutations), we want these relations to match the semantic notions of validity and entailment. Let’s write the turnstile followed by A for “A is a theorem” and a turnstile between gamma and A for “A is derivable from gamma.” However “derivability” is defined, we want it to match up with “semantic entailment”, that is:

1. “A is a theorem” if and only if “A is valid”
2. “A is derivable from gamma” if and only if “gamma entails A”

The “only if” direction of the above is called *soundness*. A derivation system is sound if derivability guarantees entailment (or validity). Every decent derivation system has to be sound; unsound derivation systems are not useful at all. After all, the entire purpose of a derivation is to provide a syntactic guarantee of validity or entailment. We’ll prove soundness for the derivation systems we present.

The converse “if” direction is also important: it is called *completeness*. A complete derivation system is strong enough to show that A is a theorem whenever A is valid, and that “A is derivable from gamma” whenever “gamma entails A”. Completeness is harder to establish, and some logics have no complete derivation systems. First-order logic does. Kurt Gödel was the first one to prove completeness for a derivation system of first-order logic in his 1929 dissertation.

Another concept that is connected to derivation systems is that of *consistency*. A set of sentences is called inconsistent if anything whatsoever can be derived from it, and consistent otherwise. Inconsistency is the syntactic counterpart to unsatisfiability: like unsatisfiable sets, inconsistent sets of sentences do not make good theories, they are defective in a fundamental way. Consistent sets of sentences may not be true or useful, but at least they pass that minimal threshold of logical usefulness. For different derivation systems the specific definition of consistency of sets of sentences might differ, but like “derivability”, we want consistency to coincide with its semantic counterpart, satisfiability. We want it to always be the case that gamma is consistent if and only if it is satisfiable. Here, the “only if” direction amounts to completeness (consistency guarantees satisfiability), and the “if” direction amounts to soundness (satisfiability guarantees consistency). In fact, for classical first-order logic, the two versions of soundness and completeness are equivalent.

## 9.2 The Sequent Calculus

While many derivation systems operate with arrangements of sentences, the sequent calculus operates with *sequents*. A sequent is an expression of the form “A sub one through A sub m on the left, sequent arrow, B sub one through B sub n on the right,” that is a pair of sequences of sentences, separated by the sequent symbol “double right arrow”. Either sequence may be empty. A derivation in the sequent calculus is a tree of sequents, where the topmost sequents are of a special form (they are called “initial sequents” or “axioms”) and every other sequent follows from the sequents immediately above it by one of the rules of inference. The rules of inference either manipulate the sentences in the sequents (adding, removing, or rearranging them on either the left or the right), or they introduce a complex formula in the conclusion of the rule. For instance, the “conjunction on the left” rule allows the inference from “A followed by the sequence gamma on the left, delta on the right” to “the conjunction of A and B followed by gamma on the left, delta on the right”, and the “conditional on the right” allows the inference from “A followed by gamma on the left, delta followed by B on the right” to “gamma on the left, delta followed by the conditional from A to B on the right”, for any gamma, delta, A, and B. (In particular, gamma and delta may be empty.)

The “derivability” relation based on the sequent calculus is defined as follows: “A is derivable from gamma” iff there is some sequence gamma sub zero such that every A in gamma sub zero is in gamma and there is a derivation with the sequent “gamma sub zero on the left and A on the right” at its root. A is a theorem in the sequent calculus if the sequent “an empty left side with A on the right” has a derivation. For instance, here is a derivation that shows that “it is a theorem that if both A and B hold, then A holds”:

### An empty left side

*Sequent derivation of the conditional*

1. Begin with the initial sequent. A is the sole sentence on the left and on the right. This is an axiom.
2. Apply conjunction left to line 1. Replace A on the left by the conjunction of A and B. The right side still contains only A.
3. Apply conditional right to line 2. The left side becomes empty. On the right we have the single sentence “If both A and B hold, then A holds.”

A set gamma is inconsistent in the sequent calculus if there is a derivation of “gamma sub zero on the left with an empty right side” (where each sentence A in gamma sub zero is in gamma and the right side of the sequent is empty). Using the rule “weakening on the right”, any sentence can be derived from an inconsistent set.

The sequent calculus was invented in the 1930s by Gerhard Gentzen. Because of its systematic and symmetric design, it is a very useful formalism for developing a theory of derivations. It is relatively easy to find derivations in the sequent calculus, but these derivations are often hard to read and their connection to proofs is sometimes not easy to see. It has proved to be a very elegant approach to derivation systems, however, and many logics have sequent calculus systems.

## 9.3 Natural Deduction

Natural deduction is a derivation system intended to mirror actual reasoning (especially the kind of regimented reasoning employed by mathematicians). Actual reasoning proceeds by a number of “natural” patterns. For instance, proof by cases allows us to establish a conclusion on the basis of a disjunctive premise, by establishing that the conclusion follows from either of the disjuncts. Indirect proof allows us to establish a conclusion by showing that its negation leads to a contradiction. Conditional proof establishes a conditional claim “if … then …” by showing that the consequent follows from the antecedent. Natural deduction is a formalization of some of these natural inferences. Each of the logical connectives and quantifiers comes with two rules, an introduction and an elimination rule, and they each correspond to one such natural inference pattern. For instance, “conditional introduction” corresponds to conditional proof, and “disjunction elimination” to proof by cases. A particularly simple rule is “conjunction elimination” which allows the inference from “A and B” to A (or B).

One feature that distinguishes natural deduction from other derivation systems is its use of assumptions. A derivation in natural deduction is a tree of formulas. A single formula stands at the root of the tree of formulas, and the “leaves” of the tree are formulas from which the conclusion is derived. In natural deduction, some leaf formulas play a role inside the derivation but are “used up” by the time the derivation reaches the conclusion. This corresponds to the practice, in actual reasoning, of introducing hypotheses which only remain in effect for a short while. For instance, in a proof by cases, we assume the truth of each of the disjuncts; in conditional proof, we assume the truth of the antecedent; in indirect proof, we assume the truth of the negation of the conclusion. This way of introducing hypothetical assumptions and then doing away with them in the service of establishing an intermediate step is a hallmark of natural deduction. The formulas at the leaves of a natural deduction derivation are called assumptions, and some of the rules of inference may “discharge” them. For instance, if we have a derivation of B from some assumptions which include A, then the “conditional introduction” rule allows us to infer “if A then B” and discharge any assumption of the form A. (To keep track of which assumptions are discharged at which inferences, we label the inference and the assumptions it discharges with a number.) The assumptions that remain undischarged at the end of the derivation are together sufficient for the truth of the conclusion, and so a derivation establishes that its undischarged assumptions entail its conclusion.

The relation “A is derivable from gamma” based on natural deduction holds iff there is a derivation in which A is the last sentence in the tree, and every leaf which is undischarged is in gamma. A is a theorem in natural deduction iff there is a derivation in which A is the last sentence and all assumptions are discharged. For instance, here is a derivation that shows that “it is a theorem that if both A and B hold, then A holds”:

### Discharging an assumption

*Natural deduction of the same conditional*

1. Assume the conjunction of A and B. The bracketed assumption carries label 1.
2. By conjunction elimination on line 1, infer A. This step still depends on the assumption.
3. By conditional introduction using lines 1 and 2, infer “If both A and B hold, then A holds.” Discharge the assumption labelled 1. No assumptions remain open.

The label one indicates that the assumption “A and B” is discharged at the “conditional introduction” inference.

A set gamma is inconsistent iff “absurdity is derivable from gamma” in natural deduction. The rule “intuitionistic rule for absurdity” makes it so that from an inconsistent set, any sentence can be derived.

Natural deduction systems were developed by Gerhard Gentzen and Stanisław Jaśkowski in the 1930s, and later developed by Dag Prawitz and Frederic Fitch. Because its inferences mirror natural methods of proof, it is favored by philosophers. The versions developed by Fitch are often used in introductory logic textbooks. In the philosophy of logic, the rules of natural deduction have sometimes been taken to give the meanings of the logical operators (“proof-theoretic semantics”).

## 9.4 Tableaux

While many derivation systems operate with arrangements of sentences, tableaux operate with signed formulas. A signed formula is a pair consisting of a truth value sign (“true” or “false”) and a sentence “A marked true or A marked false.” A tableau consists of signed formulas arranged in a downward-branching tree. It begins with a number of *assumptions* and continues with signed formulas which result from one of the signed formulas above it by applying one of the rules of inference. Each rule allows us to add one or more signed formulas to the end of a branch, or two signed formulas side by side—in this case a branch splits into two, with the two added signed formulas forming the ends of the two branches.

A rule applied to a complex signed formula results in the addition of signed formulas which are immediate sub-formulas. They come in pairs, one rule for each of the two signs. For instance, the “true conjunction” rule applies to “the conjunction of A and B marked true”, and allows the addition of both the two signed formulas “A marked true” and “B marked true” to the end of any branch containing “the conjunction of A and B marked true”, and the rule “false conjunction” allows a branch to be split by adding “A marked false” and “B marked false” side-by-side. A tableau is closed if every one of its branches contains a matching pair of signed formulas “A marked true” and “A marked false”.

The “derivability” relation based on tableaux is defined as follows: “A is derivable from gamma” iff there is some finite set “gamma sub zero, consisting of B sub one through B sub n, contained in gamma” such that there is a closed tableau for the assumptions “A marked false, together with B sub one through B sub n each marked true.” For instance, here is a closed tableau that shows that “it is a theorem that if both A and B hold, then A holds”:

### Closing the only branch

*A tableau with one branch*

1. Assume that the whole conditional “If both A and B hold, then A holds” is false.
2. For the conditional on line 1 to be false, its antecedent must be true. Mark the conjunction of A and B true.
3. The same false conditional on line 1 requires its consequent to be false. Mark A false on the same branch.
4. Apply the true conjunction rule to line 2. Mark A true.
5. The same rule on line 2 also gives B marked true. Both conjuncts belong on this one branch.

Lines 3 and 4 give opposite signs to A. The cross below line 5 marks this branch as closed. There are no other branches, so the tableau is closed.

A set gamma is inconsistent in the tableau calculus if there is a closed tableau for assumptions “B sub one through B sub n each marked true” where each B sub i belongs to gamma.

Tableaux were invented in the 1950s independently by Evert Beth and Jaakko Hintikka, and simplified and popularized by Raymond Smullyan. They are very easy to use, since constructing a tableau is a very systematic procedure. Because of the systematic nature of tableaux, they also lend themselves to implementation by computer. However, a tableau is often hard to read and its connection to proofs is sometimes not easy to see. The approach is also quite general, and many different logics have tableau systems. Tableaux also help us to find structures that satisfy given (sets of) sentences: if the set is satisfiable, it won’t have a closed tableau, i.e., any tableau will have an open branch. The satisfying structure can be “read off” an open branch, provided every rule it is possible to apply has been applied on that branch. There is also a very close connection to the sequent calculus: essentially, a closed tableau is a condensed derivation in the sequent calculus, written upside-down.

## 9.5 Axiomatic Derivations

Axiomatic derivations are the oldest and simplest logical derivation systems. Their derivations are simply sequences of sentences. A sequence of sentences counts as a correct derivation if every sentence A in it satisfies one of the following conditions:

1. A is an axiom, or
2. A is an element of a given set gamma of sentences, or
3. A is justified by a rule of inference.

To be an axiom, A has to have the form of one of a number of fixed sentence schemas. There are many sets of axiom schemas that provide a satisfactory (sound and complete) derivation system for first-order logic. Some are organized according to the connectives they govern, e.g., the schemas “if A, then the conditional from B to A” · “if B, then B or C” · “if both B and C, then B” are common axioms that govern “the conditional”, “disjunction” and “conjunction”. Some axiom systems aim at a minimal number of axioms. Depending on the connectives that are taken as primitives, it is even possible to find axiom systems that consist of a single axiom.

A rule of inference is a conditional statement that gives a sufficient condition for a sentence in a derivation to be justified. Modus ponens is one very common such rule: it says that if A and “if A then B” are already justified, then B is justified. This means that a line in a derivation containing the sentence B is justified, provided that both A and “if A then B” (for some sentence A) appear in the derivation before B.

The “derivability” relation based on axiomatic derivations is defined as follows: “A is derivable from gamma” iff there is a derivation with the sentence A as its last formula (and gamma is taken as the set of sentences in that derivation which are justified by (2) above). A is a theorem if A has a derivation where gamma is empty, i.e., every sentence in the derivation is justified either by (1) or (3). For instance, here is a derivation that shows that “it is a theorem that if A, then the conditional from B to the disjunction of B and A holds”:

### Using two axioms

*An axiomatic derivation by modus ponens*

1. The disjunction axiom gives “If B, then B or A.” Call this whole sentence C.
2. Use the axiom “If X, then if Y, then X.” Substitute C for X and A for Y. This gives “If C, then if A, then C.”
3. Apply modus ponens to lines 1 and 2. We have C and the conditional from C to “If A, then C.” The result, with C expanded, is “If A, then if B, then B or A.”

Both starting lines are axioms, so this conclusion depends on no assumptions.

The sentence on line 1 is of the form of the axiom “if A, then A or B” (with the roles of A and B reversed). The sentence on line 2 is of the form of the axiom “if A, then the conditional from B to A”. Thus, both lines are justified. Line 3 is justified by modus ponens: if we abbreviate it as D, then line 2 has the form “if C then D”, where C is “if B, then B or A”, i.e., line 1.

A set gamma is inconsistent if “absurdity is derivable from gamma”. A complete axiom system will also prove that “if absurdity holds, then A” for any A, and so if gamma is inconsistent, then “A is derivable from gamma” for any A.

Systems of axiomatic derivations for logic were first given by Gottlob Frege in his 1879 *Begriffsschrift*, which for this reason is often considered the first work of modern logic. They were perfected in Alfred North Whitehead and Bertrand Russell’s *Principia Mathematica* and by David Hilbert and his students in the 1920s. They are thus often called “Frege systems” or “Hilbert systems.” They are very versatile in that it is often easy to find an axiomatic system for a logic. Because derivations have a very simple structure and only one or two inference rules, it is also relatively easy to prove things *about* them. However, they are very hard to use in practice, i.e., it is difficult to find and write proofs.

## A tree from section 2.6

This diagram from *Trees* shows how a tree can grow upwards, as in the derivations in sections 9.2 and 9.3. To follow the path from the leaf d to the root, go first to a, then to r.

*A rooted tree with six vertices and five edges*

The root r is at the bottom. Its children a and b are above it. Node a has three children, c, d and e. Nodes b, c, d and e are leaves. The edges connect each parent to its named children, with no additional edges.

## About this edition

Chapter 9 of [*Sets, Logic, Computation*](https://slc.openlogicproject.org/), an open introduction to metalogic by Richard Zach, University of Calgary. The Fall 2025 course text is a remix of [*The Open Logic Text*](https://openlogicproject.org/) by the [Open Logic Project](https://openlogicproject.org/people/). Both texts are licensed under [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/).

The course credits Richard Zach as project instigator. The editorial board comprises Aldo Antonelli (†), Andrew Arana, Jeremy Avigad, Tim Button, Walter Dean, Benedict Eastaugh, Gillian Russell, Nicole Wyatt and Audrey Yap. Samara Burns, Dana Hägg and Zesen Qian are listed as contributors. The project acknowledges the Taylor Institute of Teaching and Learning at the University of Calgary and the Alberta Open Educational Resources Initiative, supported by the Alberta government.

Based on [Open Logic 26.12, revision b540f031](https://github.com/OpenLogicProject/OpenLogic/tree/b540f0311043b6479df3f1ad652ace5c6001443f/content/first-order-logic/proof-systems). The additional [tree from section 2.6](https://github.com/OpenLogicProject/OpenLogic/blob/b540f0311043b6479df3f1ad652ace5c6001443f/content/sets-functions-relations/relations/trees.tex) is a separate example. The [reader library](https://github.com/KokunoYumeto/OpenLogic-translations/tree/review/open-logic-readers/reader-library) includes the full course.

Adapted for reading with and without mathematical notation. The conversion from the English course text, editorial corrections to the notation and wording, typesetting, descriptions and step-by-step readings are AI-produced. The underlying conversion uses [olp2web](https://github.com/KokunoYumeto/OpenLogic-translations/tree/5cdd41d161a5613489a2469aecbe0c05c05232ca/textbook-editions), including MathML work based on earlier Indonesian and Persian Open Logic converters. The chapter text and readings are distributed under CC BY 4.0.
