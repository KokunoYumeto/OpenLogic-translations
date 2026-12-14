# SPDX-License-Identifier: MIT
"""Record accepted-English readings checked in the integrated Modern Standard Arabic tree."""
from pr_check import *
from pr_legacy import encode
# Observations that depend on the language, typography or particular repair in this rendering.
opinions={
'480-35':r'The worlds use \(\PosInt\). The valuation quantifies over \(\Nat\), and the Arabic sentence says جميع الأعداد الزوجية without a positivity restriction.',
'480-79':'The qualification لكل صيغة موقعة belongs to the preceding propositional rule. The Arabic clause on prefix generation specifies one application and one new prefix.',
'483-80':r'The constructor in the conclusion of the disjunction rule has no argument \(N\). The next displayed rule retains the argument on the falsity constructor.',
'377-01':'The Arabic explanation ends the document. No exercise environment intervenes between the closing commands.',
'391-01':'The first import after أساسيات نظرية النماذج is the section on reducts and expansions. The proposed overview is absent.',
'391-02':'The new overview has no counterpart in the pinned tree. Neither the Arabic chapter nor its imports introduce it.',
'391-03':'The proof reads تمرين. The next environment begins a separate problem.',
'391-04':'The planning notice keeps the name of the intended contributor next to the original issue reference.',
'392-01':'The two revisions belong to the documentation submodule. No textbook passage exists at this path in either tree.',
'461-01':'The English spacing error follows the string notation. Arabic separates that notation from سلسلة and retains the length equation.',
'470-01':'The Arabic opening calls the proof the first attempt. The additional claim about selecting a binary adaptation is absent.',
'470-02':'The choice of binary expansions leads directly to the interleaving. The alternating example and discussion of recurring decimals are retained without imposing uniqueness in advance.',
'470-04':'The cross-reference is introduced by في الفصل. This preserves the explicit reference to a chapter.',
'470-05':'The argument evaluates points in the square and uses the diagonal bound. A uniform convergence argument with nested intervals would replace that reasoning.',
'470-06':'The continuity discussion still uses an open subinterval and the same grid cell at later stages, without a new three-term estimate.',
'470-10':'The axis command leaves the second positive tick in its original position.',
'470-11':'The phrase لا تزيد على coexists with the strict upper bound in the formula. There is no lower bound excluding the centre.',
'470-12':'The date reads ففي 5 يناير 1874. The English preposition has no separate effect on the day, month or year.',
'470-13':'The modifier أملس expresses smoothness, the property named in the question about mapping a line onto a plane.',
'471-02':'The Arabic word الأقواس is compatible with both English terms. The example still uses square delimiters.',
'471-03':r'The right operand in the middle alternative is the italic \(b\), in contrast to its upright appearance in the preceding example.',
'471-05':'The definition of the initial segment and the accompanying argument allow the empty case implicitly.',
'471-07':'The expression تلزم فقط attaches the conclusion to the existential assumption alone.',
'472-02':'The phrase ينخفض إلى النصف states halving exactly at each step.',
'472-09':'The stray less-than character remains after the token for elements. It has no operands at this location.',
'472-10':'The adjective الموجب selects the positive square root.',
'472-18':r'The operator joins two formulas. Arabic uses the schematic formula token \( !A \) in the constructor and closure examples because the malformed article would consume the next delimiter.',
'472-21':'The clause calls this the smallest successor-closed set. The reference to zero was absent from this version of the condition.',
'472-39':'The informal account of the diagonal changes one into zero twice, before giving the definition by cases.',
'473-09':r'The same plural sentence token governs both \(\Gamma\) and \( !A \).',
'473-22':'The Arabic construction ties consistency to a set of sentences and describes constructing a structure. The extra English article and agreement error do not require another Arabic clause.',
'473-24':'The text passes directly from two contradictions to inconsistency using the two tagged references. There is no intermediate appeal to transitivity.',
'473-27':'The phrase وهي وحدها restricts the sentences that are true in the given structures.',
'473-28':'The preorder is defined on مجموعة ما using reflexivity and transitivity. The proposed nonemptiness condition is absent.',
'473-29':'The many-place expression modifies the second occurrence of the token for constants.',
'473-44':'The exercise calls this صيغة سكولم السوية, the normal form named in the English.',
'473-45':'The assignment example describes a mapping to five. The display beneath still has the equals sign before the line break.',
'473-46':'The Arabic noun حجم explicitly introduces the size of the domain.',
'473-52':'The words إلى نفسه return to the domain itself. No Cartesian power is specified.',
'473-54':'The definition of the operator position is described as عودي, preserving the recursion terminology.',
'473-66':'The singular قيمة الصدق introduces a single propositional variable, followed by formulas built from the variables.',
'473-67':'The proof starts بالاستقراء في المبرهنات and appeals to item three of the semantic facts.',
'474-09':'The Arabic names the same rule for the last step of the first derivation. The indexed letter remains unprefixed.',
'474-21':'The phrase قاعدتنا الوحيدة preserves the unrestricted claim about modus ponens. Arabic supplies its name at the second mention.',
'474-29':'The output of the falsity rule is still described as موجبة.',
'474-33':'The operator occurs in the sentence of the end-sequent, explicitly في التتابعية النهائية.',
'474-39':'The noun for structure precedes the conditional branch. Only the symbol varies with the tag.',
'474-42':'The opening assigns the historical priority to axiomatic derivations. The Arabic possessive suffix refers to the same subject.',
'474-43':r'The clause identifies \(\Gamma\) with the sentences justified under item two. The explanatory aside about a larger premise set is absent.',
'474-47':'The two final reasons for the tableau entries both use the true implication rule with the second line as justification.',
'474-50':'The proof-theoretic notions editorial says الاستنتاج الطبيعي, even though its chapter concerns sequent calculus.',
'474-55':'The exchange in the first tree after the disjunction has a right-hand label. The sequent itself still permutes the antecedents.',
'474-60':'The final propositional problem says تتطلب هذه كلها, requiring contraction in every example.',
'474-77':'The first tree has the two true conjuncts in order. The signed-formula macro receives the sign and the formula as separate arguments for typesetting.',
'474-78':'The second tree again gives the two true conjuncts separately, retaining both references to line two. The sign and the formula occupy separate macro arguments.',
'474-89':'The proof outline refers twice to a structure, using بنية with no alternate evaluation branch.',
'474-94':'The introduction mentions natural deduction while naming the tableau tag.',
'475-03':'The word فأدق marks the greater difficulty of the intersection construction. The English spelling slip has no Arabic analogue.',
'475-06':r'The assertion and exercise both direct the reduction from \(K\) to \(K_0\).',
'475-17':'The first clause speaks of a partial computable function that is كلية for the class in question. The title still refers to a universal function.',
'475-25':'The last function is called عودية أحادية الحجة, with no second partiality qualifier.',
'475-30':'The construction أمكننا الحصول supplies the implicit subject of the composition example in ordinary Arabic grammar.',
'475-34':'The name الأصغر من denotes strict comparison even though the inequality printed beside it permits equality.',
'475-50':'The Arabic verb تكون supplies the link with the initial state and preserves the machine description.',
'475-57':'The standard machine is asked to compute another machine, using تحسب.',
'475-74':'The lemma asks whether the machine has halted after the stated number of steps. Its induction hypothesis still refers to the time before the corresponding step.',
'476-20':'The informal statement of the second theorem imposes strength alone, as distinct from the preceding description of the first theorem.',
'476-40':'The basic representation statement calls the object الدالة الممثلة before introducing the formula for zero.',
'476-45':'The parallel passage on representability also uses الدالة الممثلة in its general claim.',
'476-64':'The proof asks the reader to determine membership, using لتقرير. No qualification about semidecision has been inserted.',
'476-67':'The corollary asserts absence of a decidable extension without restricting it to consistent extensions.',
'477-14':'The domain of the first structure is described as a subset of بنية أخرى. This leaves the second domain implicit.',
'477-15':'The induced structure remark includes every subset. No condition of nonemptiness occurs there.',
'477-16':'The set in the definability equivalence consists of formulas. Ordinary Arabic إذا وفقط إذا supplies the full biconditional.',
'477-56':'The last argument uses مجال, the source term for domain.',
'480-44':'The verb تقسم introduces أقسام, disjoint parts whose union covers the set. The wording retains the division terminology.',
'481-01':'The phrase فلا بد makes conspiracy necessary for the second conditional to hold in this illustration.',
'481-02':'The report and absence of conspiracy are the two assumptions. A separate premise about an alternative killer is absent.',
'481-24':'The phrase جديدة واحدة specifies one new formula at each stage.',
'481-32':'The parenthesis لا في عالم آخر denies truth at another world.',
'481-51':'The guard includes the existential and universal definition tags after the propositional tags.',
'481-56':'The year is 1921. The discussion immediately turns to the sea battle, with no additional source footnote.',
'482-36':'The clause retains order and the number of propositional inferences below the matched quantifier steps. The misspelling in English has no separate Arabic effect.',
'482-45':'The two truth alternatives lead to the induction argument for soundness. The misplaced verb and spelling error do not affect this Arabic reading.',
'482-60':'The description names المتتاليتين as the operands of the multiset union.',
'482-83':'The assumption about the term interrupts the comparison of the two sets of eigenvariables. Arabic places the conjunction before the second proof.',
'482-91':r'The caption names \(\mathrm{mG1m}\) and \(\mathrm{mG1i}\). The local table key disambiguates the repeated English identifier.',
'482-92':'The informal height definition counts المتتاليات between the final and an initial sequent.',
'483-24':r'The proof takes \(\delta_1\) to be \(\delta\) followed by implication introduction. There is no aside about vacuous discharge.',
'483-66':'The Arabic word مدى names the range in both occurrences of the function explanation.',
'483-68':'The rule for implication elimination is compared to تنميط لحدود التركيب, typing of composition terms.',
'483-89':'The closing explanation describes reduction of subterms and the printed indices. The names of beta and lambda are expressed in Arabic prose.',
'484-49':r'The abstraction ends just before the final operand in \(\lambd[x][(fx)]N\). There is no extra capture proviso.',
'484-51':r'The definition of scope names \(N\) after the abstraction with body \(M\).',
'484-54':'The first two representatives share one math span. The Arabic continuation وهكذا appears immediately afterward in prose.'}
def main():
 facts={r['id']:r['reason'] for f in sorted(Path('run/records/proposals').glob('PR???.tsv')) for r in rows(f)}
 assert len(facts)==921 and set(facts)==set(p.H)
 facts.update(opinions)
 assert not any(re.search('[\u0900-\u097f]|marathi|pashto|REFERENCE_REPAIRS',t,re.I)for t in facts.values())
 patches=collections.defaultdict(list)
 for r in rows('run/REPAIR.tsv'):
  if r['edition']!='ar':continue
  for k in re.findall(r'(?<![0-9])4[78][0-9]-[0-9][0-9](?![0-9])',r['passage']):
   if k in p.H and p.H[k]['path']==r['file']:patches[k].append(r)
 result=[];spans=[]
 for k,h in p.H.items():
  f,a,b,i,j,m=location(k)
  a,b,i,j,en,ar=window(k)
  if not en:
   assert not ar and k in ('391-02','392-01')
   answer='proposed file absent' if k=='391-02' else 'documentation pointer'
  else:
   assert ar and 0<a<=b<=len(p.read(p.EN,f)) and 0<i<=j<=len(p.read(p.AR,f))
   answer='accepted reading'
   for r in patches[k]:
    t=r['after'];q='\n'.join(p.read(p.AR,f))
    if len(t.strip())<6 or q.count(t)!=1:continue
    start=q[:q.index(t)].count('\n')+1
    i=min(i,start);j=min(len(p.read(p.AR,f)),max(j,start+t.count('\n')))
   ar='\n'.join(p.read(p.AR,f)[i-1:j])
  note=facts[k]
  if patches[k]:note+=' Arabic edits '+', '.join(dict.fromkeys(r['id']for r in patches[k]))+'.'
  result.append([k,f,f'{a}-{b}'if a else '',f'{i}-{j}'if i else '',m,answer,note,sha(en),sha(ar)])
  spans.append([k,*encode(en,ar,h['old'],h['new'])])
 assert len(result)==len(spans)==len(set(x[6] for x in result))==921
 save('OPEN_PR_HUNKS_ar.tsv','hunk file english_lines arabic_lines hunk_context result reason english_sha256 arabic_sha256',result)
 save('OPEN_PR_PASSAGES_ar.tsv','hunk english arabic removed_in_proposal added_in_proposal',spans)
 print(len(result),sum(bool(v) for v in patches.values()),'direct edit groups',collections.Counter(r[4]for r in result))
if __name__=='__main__':main()
