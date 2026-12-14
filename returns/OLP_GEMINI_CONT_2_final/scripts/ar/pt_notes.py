# SPDX-License-Identifier: MIT
"""Record separately checked equivalences for the remaining proof theory spans."""
from st_inspect import file,write,D
notes={
274:'The local cutrank macro denotes the same cut rank as cutr in the induction bound. No comparison sign or operand changes.',
275:'The interpolation displays differ only by sentence punctuation. Arabic inflection carries C, A, the witness c and predicate R through repeated mentions. The rule names use explicit math delimiters.',
277:'The bound on the ensuing proof uses the working Arabic cutrank name with the identical proof argument and strict inequality.',
278:'G3c occurs directly as a system name, positivity is stated in words, and all additional inline spans enclose inference names already present in source prose.',
280:'The implication introduction name has explicit math delimiters in the introductory sentence.',
281:'The feminine suffix on the Arabic verb refers to the same a excluded from the term, conclusion and open assumptions. The remaining quantified rule names have separate math delimiters.',
282:'The names of universal introduction and existential elimination use the locale quantifier commands in rule references.',
283:'Implication introduction and elimination and existential introduction are named by math-delimited commands in the local prose.',
284:'The local named rules for conditional, negation, disjunction and quantifier steps stand in explicit math spans.',
285:'The phrase for the second case resumes delta_2. The subject of the following discharge sentence remains the same labelled assumption x:A.',
288:'The comparisons with zero and one use the corresponding Arabic comparative words before the numeric spans.',
289:'The matcher extends from the diagram spacing argument across the translated caption and exercises. The remaining changes there are prose and a quantifier command. The elimination reference near the end is in text mode.',
290:'The wording puts the substituted proof before the assumption. Both the proof and the later mention of the cuts within it are delta_3.',
294:'The t list shares delimiters and the primed subscript denotes the same context. The conditional, the quantified formula used again as subject, and the conclusion sequent have Arabic anaphora.',
295:'The two pairs of context names occur in their own joined groups. The final invalid sequent is the previously specified one.',
297:'The quantified rule has its locale name, the first term is referred to by its noun, and each starred tableau rule and sequent rule has math delimiters.',
299:'Beta is spelt بيتا. The pronoun after the input, the typed calculus and the repeated application have the same referents. In Arabic active voice the elimination follows the introduction.',
300:'Zero and ordinary beta reduction are given verbally. The projection and application cases express the two identifications with the reductum as equations.',
302:'The opening variable sequence, the three proof terms and the two bound variables share math spans within their respective lists.',
303:'The three reduction displays carry final full stops. Prose spells out beta and lambda, while the rule commands inside sentences have explicit math delimiters.',
305:'The restored context and all type judgments match. The remaining lambda and beta references are written لامبدا and بيتا.'}
notes.update({
49:'The free-variable restrictions use فيها to refer back to A and the displayed change of variable ends with a period. The restored substitution proof and the source have the same three cases.',
306:'The two starred rules used as generic examples are placed within math delimiters in Arabic.',
307:'In the interpretation paragraph and in the concluding summary, Gamma and Delta each share a single span with a comma.',
308:'The first occurrence of n is typeset as math. The multiplicity statement repeats A after the second context instead of taking it elliptically.',
309:'The rule is resumed by the possessive ending in لمقدماتها. Both comparison commands give the same relation, and أصغر من and لا يتجاوز express the strict and weak bounds on the named heights.',
311:'The substituted proof is the antecedent of the suffix in ومتتاليته. The quantified names use ordinary rule commands in text. The proof itself is explicit near the base case and the replacement of c by a is given in Arabic object order.',
312:'The G1i caption refers to the right universal and left existential rules by the quantified command names used in the table.',
313:'The G3i eigenvariable proviso names the same two quantifiers by their local operators. Delta is present again in all four disjunction lines.',
314:'The LK proviso has the same constant and two rules. Universal and existential use logical operator commands.',
315:'The multi-conclusion table names its two eigenvariable rules using local universal and existential markers.',
316:'The classical table in rules-G3c.tex line 81 already declares tab:G3c in the same import namespace. The distinct local identifier tab:mG3i avoids the duplicate without changing any visible caption.',
317:'The generic initial schema is the immediate antecedent of the substitution example. Its three later rule mentions are text-mode calls to the same conjunction macros.',
318:'The antecedent and succedent in the empty-context instruction are named separately with an Arabic conjunction.'})
if __name__=='__main__':write(D/'PT_INTERPRETATIONS.tsv','file test reason',[(file(i),'label' if i==316 else 'formula',v) for i,v in sorted(notes.items())])
