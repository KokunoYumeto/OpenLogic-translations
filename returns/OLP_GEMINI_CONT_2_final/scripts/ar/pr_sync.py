# SPDX-License-Identifier: MIT
"""Rebind the remaining upstream November comparisons to the current MSA passages."""
from sync_map import *
W=Path('work/locale/ar')
todo={n for n in range(1,122)}-{int(x['row'])for x in read(OUT/'U_review.tsv')}
def sections():
 # The English pointers alone were reused. Read the November evidence and corresponding MSA passage separately.
 for r in read(OUT.parents[1]/'ps/sync/PROPAGATION.tsv'):
  i=int(r['row'])
  if i not in todo:continue
  f=tri[i]['file']
  assert f==r['file'] and rows[i-1]['change_id']==r['change_id']
  x,y=map(int,r['english_lines'].split('-')); e=readfile(EN/f).splitlines();ar=readfile(W/f).splitlines()
  x,y=override.get(i,(x,y))
  u=max(1,en2ar(f,x,W)-1);v=min(len(ar),en2ar(f,y,W)+1)
  if i==1:v=next(j for j,s in enumerate(ar,1) if '1962' in s)+1
  assert 1<=x<=y<=len(e) and 1<=u<=v<=len(ar)
  yield i,f,x,y,u,v,'\n'.join(e[x-1:y]),'\n'.join(ar[u-1:v])
def show(start,end,size=360):
 def cut(s):
  s=' '.join(s.split())
  return s if len(s)<=size else s[:size//2]+' … '+s[-size//2:]
 for i,f,x,y,u,v,e,t in sections():
  if not start<=i<=end:continue
  print(i,Path(f).stem,x,y,u,v,cut(e));print(cut(t))
override={48:(84,86),51:(88,100),54:(30,40),68:(83,89),69:(34,44),74:(97,108),78:(44,52),87:(13,46),100:(47,58),102:(47,52),103:(75,82),104:(96,102),107:(108,125),112:(63,70),115:(62,71),120:(18,27)}
notes=r'''
1 The transliteration ياكّو هنتيكا is followed by the complete Latin spelling Jaakko Hintikka and the year of publication, 1962.
2 Both sides of Russell’s biconditional use \(S\) twice. The second negates self-membership and the conclusion denies that there is such a set.
3 The heading ترميزات العودية البدائية names the notations for primitive recursion, with the qualifier on recursion.
4 In الدوال العودية البدائية the adjectives directly qualify functions, matching the title on primitive recursive functions.
6 After the expanded conditional derivation the universal case concludes \(\Gamma\vdash A\to B\). The existential case is left to the reader.
8 The alternate representative \(t'\) occurs under the slashed satisfaction sign for the unary predicate. The positive instance still uses \(t\).
9 The nonenumerable case shares the claim about inexpressibility even by an infinite set of sentences. The preceding parenthesis now denies that every infinite structure is a model.
10 In the larger tree the contradictory premises \(\neg A\) and \(A\) lead to falsity by binary negation elimination before the next discharge.
13 The second introduction on the right is obtained by substituting \(B\) for \(A\). The English spacing change leaves the direction intact.
16 The right universal proof lists truth of the universal sentence, a false antecedent and a true succedent. It excludes the last two cases before changing the assignment.
17 In the true case of cut the right premise forces \(\Pi\) followed by a sequent sign and \(\Lambda\). The two case labels delimit the argument.
20 In the failed atomic example the pair \((1,3)\) lies outside the interpretation of \(R\). The interpretation itself carries no assignment suffix.
23 The nested quantifier discussion names the interesting values as \(m=1\) and \(m=2\), explicitly repeating the variable.
24 The final split ranges over \(m\) in the domain. Values \(3,4\) falsify the antecedent and values \(1,2\) require an existential witness, distinct from the bound variable.
26 The instruction after cut uses في الجانب الأيسر once, then gives the corresponding right-hand instruction.
29 The zero bound makes the universal conjunction empty. The proof calls it الاقتران الخالي and uses the truth constant in the arithmetic theory.
30 The historical comparison uses the axiomatizable term and the singular المبرهنة in the ensuing account of incompleteness.
31 The paragraph on Presburger arithmetic locates truth في النموذج القياسي for the restricted language with zero, successor and addition.
32 The two constructors attach different tags. \(h_1\) sends \(M_1\) to \((1,M_1)\) and \(h_2\) sends \(M_2\) to \((2,M_2)\).
33 The intuitionistic countermodel makes each \(B_i\) true at \(w\) and uses slashed satisfaction for \(A\) at that world. The closing proof sign follows the accepted text.
35 The multiplication display applies addition to \(b\), with zero as the initial argument. The Arabic explains the right side before the factorial example.
36 The comparison attributes the weaker fixed point to Church. It uses \(Y_C\) on both sides of beta equality without requiring the indicated reduction.
37 In the summary both \(Y_Cg\) and \(g(Y_Cg)\) reduce to \(g(VV)\). Spacing leaves the arguments unchanged.
38 The minimization lemma calls its result \(h\) both in the statement and in the formula with the least \(y\).
39 The recursive search call supplies \(g\) with \(f\), the vector of arguments and the successor of \(y\), in that order. Both nested abstractions close.
41 The successor equation invokes \(g\) on the input, the counter and the earlier result of \(h\). The next paragraph explains iteration with a Church numeral.
42 The relation is a subset of \(\mathbb N^k\). Both truth alternatives use the same \(k\) arguments.
43 The account of notation uses للدلالة على to assign lowercase letters to variables and capitals to terms.
44 The phrase كما يبيّن introduces the example of cumbersome parentheses and leads into the conventions for omitting them.
46 The explanation of existential proof says أي إن شيئًا ما له الخاصية once. The Arabic subordination and sentence ending are complete.
47 The conclusion \(p\) omits the witness and is independent of \(a\in A\). The Arabic states that independence in the final argument.
48 The bracketed explanation first asks for \(A\cap(A\cup B)\subseteq A\), then its converse. Its next step explicitly starts part (أ).
49 At the end of the expanded proof the second conjunct is \(z\in A\cup B\). Its enumeration marker is separate from the balanced membership expression.
50 For the forth property \(q=p\) suffices when \(a\) is already named. The first listed choice of \(b\) is arbitrary for the empty map.
51 The term valuation in \(M'\) uses the primed interpretation of \(f\). The line applying \(h\) to the original interpretation closes both applications.
53 In the reverse implication completeness yields \(\neg A\in\Gamma\) given \(A\notin\Gamma\). The positive membership in the earlier contradiction is a separate step.
54 In the initial serial Euclidean diagram the edge from \(w_1\) to \(w_2\) is immediately followed by the reflexive edge at \(w_2\). This check concerns the original model.
57 The filtration description pairs the even worlds with the truth of \(p\) and the conditional, the odd worlds with necessity of \(p\). It gives the even class as the valuation.
62 The modal countermodel satisfies each premise and falsifies \(A\) at \(w\). The assignment sends the first label to that very world.
63 The disjunction case applies right inversion to \(\pi_1\) and left inversion to \(\pi_2\), each introduced once by قابلية عكس.
64 The implication rule licenses \(\Gamma\models A\to B\) from \(\Gamma+A\models B\). The earlier unqualified entailment of \(A\) explains proof from assumptions.
65 The renaming step takes a fresh constant and verifies the open assumptions before applying universal introduction. وهكذا يمكننا تطبيق introduces that inference once.
66 Replacing the dirty inference leaves أقل من \(n\) such inferences. The proof explicitly invokes strong induction on this smaller count.
68 The segment paragraph uses وتسمى to call elimination targets قطوعًا once, just before the formal definition of a cut.
69 After the finite atomic failure case, وإذا لم تتوقف الخوارزمية قط introduces nontermination once. The growing tree then gives the infinite failure branch.
70 A full stop follows الإنصاف at the end of the explanation of repeated reduction. The description of the algorithm’s stages begins separately.
72 Left conjunction has a single new premise. Its two new formulas receive indices \(k+1\) and \(k+2\), leaving the assigned set of constants unchanged.
73 Right conjunction has two separate premises, each assigning \(k+1\) to its own new formula. Each branch retains the same constant set.
74 The left existential rule indexes the instance \(B(c)\) by \(k+1\). The first unused constant \(c\) is added to the premise’s set.
77 The initial signed list ends with false \(D\). The Arabic refutation then makes \(A,B\) true and \(C,D\) false under one interpretation.
78 Closure permits both opposite signs on one formula and the alternative of true falsity. The example opens a width wrapper before its tableau.
79 The final branch brackets close first. The tableau then ends within the width wrapper, before the explanation of the checkmarks.
81 The finite open branch checks ordinary non-atomic formulas and applies the two repeating signed quantifiers to every available term.
82 The tableau translation starts its final proof inside the width wrapper, with an opening math delimiter before the first axiom.
83 The final left disjunction inference ends with a display command and a closing math delimiter, then the width wrapper closes.
85 The typing motivation joins domain \(A\) and range \(B\) once, then assigns the input variable to the former and outputs to the latter.
86 The propositional term-labelled rules use the key tab:tN3ip, identical to the calculus identifier in their caption.
87 The injection takes \(N\) with the second type supplied separately. The case rule binds \(x_1\) and \(x_2\) in the same order as its branches. The opening now states unique determination in a context directly.
88 The proposition gives exactly one type in the fixed context if any type exists, including the parenthetical explanation حد برهان صحيحًا.
89 The discussion compares the familiar rules with tN2i before introducing tN3i. Only the latter description points to tab:tN3ip.
91 Both right inferences in the universal contraction case use the universal label. In the last tree the instance \(B(a)\) yields the singly quantified conclusion.
92 The existential contraction argument retains \(B(t)\) in the induction result and in the final premise, with the same witness as the original inference.
93 The intuitionistic rules end with the key tab:G1i. The caption restricts the succedent to at most one formula and excludes right contraction.
95 The key tab:G3i matches the intuitionistic table heading. The older minimal-system names G1m and G1i in the caption also match the accepted text.
96 Local determination fixes \(A\) throughout. Both the occurrence condition and the final equality of truth values refer back to that formula.
98 The satisfaction expression encloses the full implication \(P\to A\), closes its formula argument and ends the sentence before the quantified construction.
100 The injectivity hypothesis requires both \(X(x)\) and \(X(y)\) alongside equality of the images. The mapping and surjectivity clauses still use \(Y\).
102 The notation warning restricts the reverse lexicographic relation to pairs drawn from the square of the disjoint sum.
103 In the successor isomorphism the two tagged products are joined by ordinary union. Disjoint sum still names the carrier on the other side of that equality.
104 For the zero summand the first tagged product remains after the empty second product drops out. No extra singleton enters the next order type.
105 Both requested ranks of the product have equality signs. The second equation appends ordinal addition of \(2\) to the maximum rank.
106 The Replacement statement and the concluding separation equation close \(\phi(x,y)\) inside the set builder. The displayed image sets have balanced arguments.
107 The construction identifies reals with فئات التكافؤ of Cauchy sequences, and subsequently defines the relation using convergence of the difference to zero.
108 Positivity requires a class distinct from real zero and an eventually positive representative. The definition opens once with نعرّف مفهومًا للترتيب.
111 The paragraph supplies the noun العمل for the labor of checking the ordered field property before turning to the immediate cut checks.
112 The first proof item uses nonemptiness of \(S\) to obtain a member cut, then uses an upper bound independently to find a rational outside the union.
113 The parenthesis uses للدلالة على to say that \(ab\) abbreviates \((a\times b)\), following the integer operations.
114 The comparison uses \(s-r\) in the sign test and again when writing a representative with nonnegative numerator and positive denominator.
115 The nonempty domain hypothesis \(A\ne\varnothing\) appears in the left inverse proposition and is repeated at the start of the proof.
116 The helper first compares \(A\) with \(C\) and concludes equivalence of \(A\) with \(B\). The next comparison has an empty first argument in the accepted English. The inherited proposal to insert \(B\) is excluded.
117 In the proof the parenthesis after the bijection from \(C\) to \(B\) gives \(B\) equivalent to \(C\). The composite from \(A\) to \(B\) establishes the other comparison.
118 Branch maximality tests each \(z\in A\setminus B\) for incomparability with a member of \(B\), using the carrier named in the definition of the tree.
119 The diagonal array paragraph gives a single biconditional linking placement of \(m\) in its column to \(m\in N_n\).
120 After inserting \((0,0)\) and skipping a space, the instructions name \((0,1)\) as the second pair. It occupies the third column in the first table.
121 The next instruction lists \((2,m)\) and then \((3,m)\) before the completed enumeration. These are successive first coordinates.
'''
def review():
 reasons={int(k):v for line in notes.splitlines() if line for k,v in [line.split(' ',1)]}
 assert set(reasons)==todo and len(set(reasons.values()))==len(todo)==85
 changes={int(r['hunk'].split()[-1]):r for tab in ['REPAIR_U_MORE','REPAIR_U_MORE2'] for r in read(OUT.parent/('proposals/'+tab+'.tsv'))}
 assert set(changes)=={9,87,88,107}
 result=[];quotes=[]
 for i,f,x,y,u,v,e,t in sections():
  s=dict(row=i,file=f,english_lines=f'{x}-{y}',arabic_lines=f'{u}-{v}')
  if i in changes:
   ch=changes[i]
   assert ch['file']==f and json.loads(ch['after']) in t and json.loads(ch['before']) not in t, i
  result.append(dict(s,decision='accepted English after repair' if i in changes else 'accepted English',reason=reasons[i]))
  quotes.append(dict(s,english=json.dumps(e,ensure_ascii=False),arabic=json.dumps(t,ensure_ascii=False)))
 assert [s['row'] for s in result]==sorted(todo)
 write(OUT/'U_more.tsv',result)
 write(OUT/'U_more_passages.tsv',quotes)
 print('Additional November comparisons',len(result),'locally repaired',len(changes))
if __name__=='__main__':
 if sys.argv[1:]:show(*map(int,sys.argv[1:]))
 else:review()
