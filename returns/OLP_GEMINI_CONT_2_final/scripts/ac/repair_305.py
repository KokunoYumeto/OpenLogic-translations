# SPDX-License-Identifier: MIT
"""Narrow formula and missing-passage restorations identified in comparison cases 305–398."""
from repair_follow import *
import re
paths={int(x['case']):x['file'][8:-4]for x in read(R/'records/ar-classical/structure/phase2/CANDIDATES.tsv')}
def typed(text):
 def conv(m):
  x=m[0]
  if x in (r'\Gamma',r'\Delta',r'\alpha'):return r'{\OLId{greek-variable}{'+x[1:]+'}}'
  if x.startswith('\\') or len(x)>1:return x
  if x.isdigit():return r'{\OLMathNumeral{'+x+'}}'
  if x in 'B' and text[m.start()-1]=='!':return x
  if x.isupper() and text[m.start()-1]=='!':return x
  return r'{\OLId{latin-'+('looped' if x.isupper()else 'ordinary')+'}{'+x+'}}'
 return re.sub(r'\\[A-Za-z]+|[A-Za-z]+|[0-9]',conv,text)
def line(case,n):return (B/'content'/(paths[case]+'.tex')).read_text().splitlines()[n-1]
def fix(k,a,b,x,y,new,reason,check,kind='unregistered departure'):
 n=int(k.split('-')[0])
 splice('gap-'+k,paths[n],a,b,x,y,new,reason,kind,check)
def run():
 fix('309-end',238,241,249,252,line(309,238).replace(r'\le\max',r'=\max'),'The height equality was weakened to an inequality and followed by a new derivation for other rules and left weakening. The accepted example ends at the equality.','تعالج قواعد')
 fix('309-side',46,47,49,50,'','The extra explanation of star labels between the comparison and the question is absent from this example and is outside the registered edits.','star')
 fix('312',187,187,192,194,typed(r'$\Delta$؛ فلا تظهر، من باب أولى،'),'Only the succedent is mentioned in the stipulated absence test here. Remove the additional antecedent and quantified formula conditions, distinct from the earlier renaming in 482-66.',r'\lforall')
 fix('314',34,36,35,37,line(314,34).split('. والمقصود')[0]+'،'+typed(r''' حيث
$\Subst{\Gamma}{t}{c} =
\Setabs{!A(t)}{!A(c) \in \Gamma}$.'''),'The displayed definition of substitution on a context was replaced by a multiplicity convention. Restore the set-builder identity, leaving the closedness condition of 482-81 intact.','متعددة المجموعات','missing formula')
 fix('320-end',174,174,192,193,line(320,174).replace('Numeral{2}','Numeral{4}').replace(r'\Sequent',r'\fCenter'),'The claimed upper bound in this example is four. It remains a valid bound for the height two just computed, and 482-94 concerns an earlier multiset example.','Numeral{2}','formula mismatch')
 fix('320-term',52,53,57,59,line(320,52).replace('إلا أن','إلا أنه عوضًا عن حد كيف اتفق~'+typed('$t$'))+'\n'+'يجب أن تكون '+line(320,53).replace(' يجب أن تكون',''),'Restore the explicit contrast with an arbitrary term before the restriction to a constant.','المقدمة الفعالة','missing qualifier')
 fix('331-codes',102,107,96,98,line(331,102).split('؛')[0]+'.\n  وإن ضاق المجال عن ذلك،\n  فلم توجد\n'+line(331,105).replace('، امتنع','،\nامتنع')+'\n'+line(331,106),'Keep the unique coding condition in 478-10, but omit the extra assertion on what a nonunique encoding establishes. The following small-domain qualification remains.','غير المتفرّد')
 fix('331',86,87,81,82,line(331,86).split('][((')[0]+'][('+ '\n'+line(331,87).replace(']) ','] '),'In the Cantor sentence the accepted function is injective throughout. The added pair of domain restrictions was independent of the recorded uniqueness edits to later sentences.',r'\land','formula mismatch')
 fix('334',80,82,79,81,line(334,80).split(' وأخيرًا')[0],'The limit argument of 479-02 ends at the union giving the index. The submitted final monotonicity proof of uniqueness is additional.','وأخيرًا')
 fix('336',63,63,60,60,line(336,63).replace('cantorcor','lem:SizePowerset2Exp'),'The original powerset-size lemma is present under its accepted label. This proof changed it to a distinct Cantor corollary without a qualifying proposal.','cantorcor','reference mismatch')
 fix('337',142,146,159,160,'وهذا البناء متعين\nلجميع الأعداد الترتيبية.\nفتكون، بحسب التصور،\nالخريطة\n'+line(337,146).split(' متزايدة')[0],'The calculation justifying growth of the successive stages was added after the definition. Keep the actual injection using positive stages in 479-08, with no separate demonstration.','كاردينال')
 fix('340',88,90,90,93,line(340,88).split(' ولو')[0]+r'''
وبحسب~\olref[z][infinity-again]{defnomega} يكون
$\beta$ غير متناه أيضًا، ومن''','The cited definition alone is invoked in the accepted proof. The inserted finite predecessor contradiction has no entry in the proposed corrections.','ولو كان')
 fix('347',98,98,98,100,line(347,98)+'\n'+typed(r'  &= \ordtype{(\alpha \times \{0\}) \cup (0 \times \{1\}), \rlexless} \\'),'The first equality in the zero case was skipped. Restore the order type of the full tagged union before simplifying it.','ordplus','missing equality')
 fix('352',110,110,106,106,typed(r'&= \funimage{f}{\Setabs{f^{-1}(y) \in A}{f^{-1}(y) < a}} \\'),'The intermediate image of the inverse-value set was replaced by a direct condition on target elements. Keep the accepted image expression exactly.','Setabs','formula mismatch')
 fix('354',78,79,85,86,line(354,78).split('، وكانت')[0]+'،\nأمكن بالفصل أن نحصل على','The accepted separation argument proceeds directly from inclusion. Neither the added potency hypothesis nor the intermediate membership formula belongs to the recorded framework qualifications.','مقتدرة')
 fix('360',35,37,31,33,line(360,35).split('، فإما')[0]+'، كان\n'+line(360,36).split('؛ وإما')[0]+'،\nومن ثم','The successor proof attributes inclusion to the induction hypothesis. Its supplemental reflexivity case lies outside the later correction to the contrapositives.','بانعكاس')
 fix('371-p',39,41,41,43,typed(r'''نقول إن الخاصية $P$ \emph{محفوظة تحت} الدالة $f(x)$ إذا كان،
لكل شيء $a$ من مجال $f$، صدق $P(a)$ مستلزمًا لصدق
$P(f(a))$ (أي إذا اتصف $a$ بالخاصية $P$ اتصف بها $f(a)$ أيضًا).'''),'The property-preservation clause had been generalized to multiple inputs. Restore the unary implication and the missing parenthetical restatement.','مدخلات','arity mismatch')
 fix('371-c',26,28,28,29,typed(r'''نقول إن المجموعة $S$ \emph{مغلقة} تحت الدالة $f$
إذا وفقط إذا كان، كلما كان $x \in S$،
كان $f(x) \in S$.'''),'The initial closure definition takes one argument and contains no extra definedness proviso. The later proposal on formula constructors does not change this definition.','موضعية','arity mismatch')
 fix('372',52,53,56,57,line(372,52).split(' فبما')[0]+'\nولتكن '+line(372,53).split('ولتكن ')[1],'The proof applies closure directly to the given bijection. Its introductory reinterpretation as a self-map is extra, separate from the ambient set in 472-19.','فبما')
 fix('373',58,58,64,65,line(373,58).replace(typed('$A$ نفسها'),typed(r'$\ran{f}\cup\{o\}$')),'The existence witness in the proof is the range together with the distinguished element. The ambient set condition of 472-22 does not change that witness.','نفسها','formula mismatch')
 fix('391',17,17,25,26,line(391,17).split('، لكل')[0]+' تقف على الدخل','The input tuple and function type already specify the data. Remove the added universal input clause before the display in this definition.','، لكل')
if __name__=='__main__':run()
