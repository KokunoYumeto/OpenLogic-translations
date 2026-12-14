# SPDX-License-Identifier: MIT
"""Decisions on source interventions and untranslated terminology comments. No change to the locale itself."""
from eh_notes import *
# Entry number, action (retain or remove), accepted lines, reason for that decision.
reviews=r"""1 - 29-37 Neither model tuple in the definition now names a family of agent-indexed relations. The note claims both do.
2 + 97-103 الفاعل identifies the epistemic agent in both learning clauses, as the local terminology comment says.
3 - 100-105 The relation powers start with $R^0 = R$. The previous annotation says the numbering starts at one.
4 - 75-81 The reduction uses both projections directly. The extra pair-code check and default value described by this comment have gone.
5 + 46-54 تستخرج names extraction of the final result from the coded computation, precisely the translation choice described.
6 - 20-24 The note explicitly rejects the sequence wording still present in the theorem.
7 + 46-49 إثبات المقدّم renders modus ponens for the material conditional and introduces the correct inference.
8 + 34-37 The strict conditional example uses the same standard Arabic name of modus ponens. The note concerns its translation.
9 + 15-20 The introductory explanation measures arity by argument places, distinguishing it from the order of the logic.
10 + 226-231 The separate domain of relations has its arity specified by مواضع. This note documents the localized technical term.
11 - 123-127 The accepted counterexample already uses $t'$ for the alternative representative. Calling that substitution a local correction misstates its status.
12 - 32-36 The preorder is on some set. Its definition does not impose the extra nonemptiness condition claimed in the comment.
13 - 104-112 The two tableaux are combined without a new eigenconstant condition. The comment advocating an additional renaming belongs outside the text.
14 + 19-24 تدارك describes Julia Robinson catching up on missed schooling with private tutors. This is biographical text.
15 - 121-128 The Arabic construction uses the same decreasing-count argument as the English. The annotation wrongly describes a replacement by finite-index fairness.
16 + 34-40 غير المسقطة renders undischarged as an adjective qualifying the assumptions. Its comment records a valid grammatical choice.
17 - 143-151 Only freshness of the immediate prefix is tested. No added prefix closure invariant remains in the intuitionistic argument.
18 - 95-100 The converse for Gödel logic is unqualified. A local note limiting it to finite premises is outside the accepted paragraph.
19 - 18-24 Infinite-valued Łukasiewicz logic has the four primitives listed in the English. The claim of an independent source correction is superseded.
20 - 92-97 The infinite-valued Łukasiewicz converse is likewise unconditional. Remove the contrary note about infinite sets of premises.
21 + 12-16 روابط القضايا is the local rendering of propositional connectives. The annotation describes a grammatical change.
22 - 83-88 The two expressions use entailment again, and the corollary is unrestricted. The proposed change of notation and restriction are absent.
23 - 90-95 The weak Kleene matrix lists just the four English operators. The added comment on the effect of removing falsity is not part of the passage.
24 - 77-82 The three-valued Łukasiewicz definition directly lists the accepted connectives and needs no historical intervention note.
25 - 234-237 The expression for negated possibility still receives the undefined value. The annotation asserts the false value instead.
26 + 60-64 The expansion by a predicate and the associated relation both give arity by counting places. This is a vocabulary choice.
27 + 29-35 The substructure clauses express function and predicate arities with مواضع. The comment concerns this term alone.
28 - 14-19 The restriction to models validating the system comes from the unaccepted version of the inconsistency explanation.
29 - 108-112 The nonemptiness assertion is about the intersection. The comment describes a distinct proof concerning the family.
30 - 65-67 The theorem still uses the system name command in both nonprovability claims. The comment instead specifies axiom names.
31 - 20-26 No extra consistency condition accompanies the canonical model definition. The comment supplies that missing condition.
32 - 122-129 The converse excludes joint membership and then states the conclusion. No argument via both negations survives.
33 - 17-21 The frame completeness theorem assumes a normal modal logic and the indicated schema. The note adds another restriction.
34 - 21-23 The introduction states validity as a sufficient condition for derivability. It has no separate explanation after the proof symbol.
35 - 52-55 The distinction about the general construction is not in the accepted statement on a single world.
36 - 47-52 The diamond branch uses متى for whenever. The note demands the stronger biconditional.
37 - 119-124 Both modal closure memberships already appear in the English. The old proof correction annotation is redundant.
38 - 172-175 The corollary quantifies over the class and its filtrations. The note adds an existence hypothesis.
39 - 61-68 The size bound depends on the formula. The comment requiring effective calculation gives a different criterion.
40 - 103-109 Only the direction from the quotient to the original model is shown for the box. The earlier claim of both directions is obsolete.
41 - 13-18 The opening links decidability to the finite model property without listing further effectiveness requirements.
42 + 15-17 Separate Arabic clauses for truth and falsity render both parenthetical alternatives in the same finite model property.
43 - 100-105 The local definition uses $P$ for the binary predicate. The comment says that the symbol was standardized to $Q$.
44 + 6-9 The terminology decision describes the Arabic rendering of the part title. It does not change any mathematical content.
45 - 84-95 Both leftward moves again show the source’s right negation label. The note states that they were relabelled.
46 + 89-96 The simultaneous and iterated substitution examples use complete row breaks. The local note concerns their formatting.
47 + 48-51 يصدق كل من distributes the assertion over the two judgments in each constant case, as the grammar note describes.
48 - 76-81 Branch extension and repetition lead directly to closure. A new argument using modal depth is absent despite the annotation.
49 - 29-34 The countermodel construction asserts finite generation of prefixes without adding the decreasing-depth justification.
50 - 229-233 The rule citing the second line again has the true box label. The old correction to false box does not apply.
51 - 167-173 The modal proof assumes only a new prefix on the branch. The annotation about precluding earlier descendants adds a condition.
52 - 109-114 The original biconditional is present and a separate witness for the converse has not been introduced.
53 - 63-70 The text identifies the orbit itself with an enumeration. The annotation claims a separate removal of repetitions at this point.
54 + 31-36 Both transfinite induction and transfinite recursion use the same terminology for going beyond the finite.
55 - 57-59 The source merely induces a map on pairs. It does not explicitly require both maps to be bijections.
56 + 12-16 التأسيس is the Arabic name used for Foundation in the list of axioms, as the terminology note indicates.
57 - 38-44 The ordered pair still uses the original bound letters and membership test. No domain restrictions or renamed variables remain.""".splitlines()
def collect():
 assert len(nodes)==len(reviews)==57
 check=[];reps=[]
 for row in reviews:
  n,act,e,why=row.split(' ',3);i=int(n);f,j,s=nodes[i]
  x,y=map(int,e.split('-'));en=span(readfile(EN/f),x,y);assert en.strip()
  check.append(dict(id=i,file=f,prior_line=j,english_lines=e,arabic=s,decision='retain' if act=='+' else 'remove',reason=why))
  if act=='-':
   b=s+'\n'; assert before(f).count(b)==1 and b.lstrip().startswith('%')
   reps.append(change(f,j,en,b,'',why,'Source comment '+n))
 def fix(i,x,y,b,a,why):
  f=nodes[i][0];t=before(f)
  assert t.count(b)==1,(i,t.count(b),b);ln=t[:t.index(b)].count('\n')+1
  reps.append(change(f,ln,span(readfile(EN/f),x,y),b,a,why,'Text near source comment '+str(i)))
 fix(6,21,24,'لكل أعداد طبيعية $e$','لكل متتالية $e$','Restore the sequence introducing the displayed list of parameters and inputs. The local substitution of natural numbers loses the stated sequence wording.')
 fix(28,14,19,'في نموذج يصح فيه النسق عند عالم واحد','في نموذج عند عالم واحد','The opening statement refers to satisfaction at a world in a model. It does not limit that model to those validating the system.')
 fix(34,21,23,r'$\Proves !A$، أي إنها قابلة للاشتقاق.',r'$\Proves !A$.','The validity example ends with the derivability judgment. Remove the second verbal gloss that followed the notation.')
 fix(35,52,55,'ولا يكفي في البناء العام أن نبني','ولا يكفي أن نبني','The claim that a single world is insufficient has no qualification restricting it to a general construction.')
 fix(38,172,175,'فئة من النماذج، وكان لكل نموذج منها\n    ترشيح واحد على الأقل، وكانت','فئة من النماذج، وكانت','The second part of the corollary gives the class of filtrations without a further assumption that each model has a filtration.')
 fix(40,90,94,'في~$\\mModel{M}$؛ أي إذا وفقط إذا كان\n$\\mSat{M}{p}[u]$','في~$\\mModel{M}$؛ أي\n$\\mSat{M}{p}[u]$','The gloss on agreement contains one equivalence between the two satisfaction judgments. An additional opening equivalence before the first judgment duplicated it.')
 b=span(before(nodes[41][0]),13,17)
 a=b.replace('إثبات \\emph','إثبات قابلية نظمنا في المنطق الجهوي للقرار بإظهار اتصافها بـ\\emph').split(' وإذا أمكن،')[0]
 assert a.endswith('}.')
 fix(41,13,17,b,a,'Restore the stated way to establish decidability, preserving both truth-value alternatives. The conditions on computing a bound, enumeration and testing had been inserted.')
 b=span(before(nodes[55][0]),59,61)
 a=b.replace('خذ تقابلًا~','يكفي أن نجعل~').replace(' يشهد الفرض؛ فتكون الخريطة',' تستحث الخريطة').replace(' تقابلًا هي الأخرى، وهذا كاف.','.')
 fix(55,57,59,b,a,'Follow the short proof exactly. Let the function induce the displayed pair map without supplementing the proof with explicit bijectivity claims.')
 reps.sort(key=lambda z:(z['file'],-z['line']))
 for f in {r['file'] for r in reps}:
  text=before(f)
  for r in reps:
   if r['file']!=f:continue
   old,new=json.loads(r['before']),json.loads(r['after'])
   assert text.count(old)==1
   text=text.replace(old,new)
 write(O/'NOTES.tsv',check);write(O/'REPAIR_NOTES.tsv',reps)
 print(len(check),len(reps))
if __name__=='__main__':collect()
