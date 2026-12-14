# SPDX-License-Identifier: MIT
"""Audit correction records against the Arabic working copy. Source editing is separate."""
from pr_tools import *
live=Path('work/locale/ar')
base=rows(ORIG/'PROPOSED_CORRECTIONS_CARRIED.tsv')
draft=rows('inputs/ar/PROPOSED_CORRECTIONS_CARRIED_DRAFT.tsv')
def path(r):return r['file_and_line'].split(':')[0]
def encode(*seq):return [json.dumps(s,ensure_ascii=False)for s in seq]
def repairs():
 d=[]
 for n,a,b,before,after,note in [
 (528,134,139,'وبفرض الاستقراء تصدق الصيغة عند هذا العالم؛ فبحسب','وبحسب','After membership of B in the successor set, the text immediately cites the definition of satisfaction. The inserted induction step anticipates a proposed explanation.'),
 (948,74,75,'إذ لا يمكن أن تأخذ~$h$ إلا القيمة~$0$\nإذا كانت معرفة','إذ لا يمكن أن تأخذ~$h$ القيمة~$0$\nإلا إذا كانت معرفة','The parenthesis requires h to be defined for h to take value zero. Placing the restriction on the value alone would incorrectly rule out the other output of this test.')]:
  f=path(base[n-1]);en='\n'.join(p.read(p.EN,f)[a-1:b]);ar='\n'.join(p.read(live,f))
  assert ar.count(before)==1,(n,f)
  line=1+ar[:ar.index(before)].count('\n')
  d.append(['ar',f,line,*encode(en,before,after),'missing or divergent passage',note,'CARRIED-'+str(n)])
 save('REPAIR_LEGACY.tsv','edition file line english before after case reason hunk',d)
if __name__=='__main__' and '--repairs' in sys.argv:repairs()
# Each search phrase is an Arabic or mathematical anchor, unique or resolved by nearby line position.
cases={
120:(137,144,132,4,3,r'\lforall[x_n][\lnot !A_n]','The first tag has the explicit argument, while the alternate tag starts with bare A subscript n, followed by the printed pair of double negations.'),
134:(39,45,36,1,5,r'\Sat{M}{!A(t)}$','The first satisfaction expression has no assignment suffix. The subsequent biconditional supplies s and its modified assignment, followed by the caution about variables.'),
215:(61,67,61,1,5,r'\ollabel{prop:provability-quantifiers}','The two tagged consequences introduce the existential and instantiate the universal in order. The proposition adds no further proviso on the term.'),
219:(39,47,38,1,5,'علامة صح','The stated checkmark convention applies after use on every open branch, with no requirement to revisit the formula. The inherited note instead points to an exercise. Its three signed entries are already separate.'),
278:(93,95,85,2,0,r'!E(\gn{!E(x)})','The existential in E contains the diagonal relation and B applied to y. The following formula substitutes the code of E into E, independently of the earlier quotation discussion.'),
339:(19,20,19,1,0,r'\Prop{M}{!A} \colon \Frm','The inductive extension still types the proposition of A as a map from formulas to subsets of W. A separate function and application convention would change the displayed notation.'),
401:(1,9,9,8,0,r'\olfileid[ar]{lam}{syn}{bet}','Both chapter comments identify syntax. The Arabic section key uses the syntax namespace syn to keep local references distinct. The English identifier int differs from its chapter name.'),
516:(17,23,17,0,6,r'\ollabel{defn:Gammaproves}','The definition gives the premise list and nested implication and closes there. No convention about a list of length zero follows.'),
528:(134,139,148,4,1,r'\olref[syn][trw]{defn:mmodels}','The successor belongs to the indicated world set, bears the accessibility relation and contains B. The next step cites the definition of modal satisfaction directly.'),
754:(121,124,121,0,3,r'\caption{قواعد \Log{LK}','The eigenconstant condition is followed by exactly the three sequence names Gamma, Delta and Pi. The two local logical macros identify the same right universal and left existential rules.'),
791:(84,93,88,1,10,r'\tuple{\gamma+1, \gamma + 1}','After the maximum and the ordered-pair comparison, the displayed estimate considers an infinite maximum, applies induction and uses cardinality. There is no separate finite case.'),
848:(48,54,48,2,3,r's(x) = x\cup\{x\}','The distinguished element is the empty set and the claimed injection takes x to its union with its singleton. The Dedekind algebra reference follows without a new injectivity proof.'),
947:(27,35,26,2,5,r'\mModel{M}=\tuple{W,R,V}','The model is written as the triple W, R, V. Individual relations indexed by agents in G appear in the enumeration only.'),
948:(73,76,71,1,2,'إذ لا يمكن أن تأخذ~$h$ القيمة','The sentence infers zero from definedness of g. The following parenthesis concerns h and places the only-if restriction on its definedness.'),
949:(19,22,18,1,1,r'\fn{const}_n(x)','The example introduces multiplication by two using the general constant subscript n in prose and the subscript two in the expansion.'),
950:(47,48,45,0,1,r'$h(e,x)=0$ إذا كانت','The sentence explicitly includes both the undefined computation and the case of an invalid index. Arabic إذا and وكذلك preserve the two sufficient conditions.'),
951:(87,87,82,0,1,r'\Log{K}!A_1\dots!A_n \Proves \Ax{K}','The proof line uses the axiom macro on the right of the turnstile, followed by ordinary K as the member of Sigma.'),
952:(85,85,85,0,0,r'\Diamond!B \lor \Diamond!A','Proof line seven leaves the consequent diamonds in B, A order while the antecedent disjunction has A, B. The justification still cites six.'),
953:(26,66,25,0,39,r'\Log{KT} \Proves \Log{D}','In the first justification D is a logic symbol, and the later theorem uses logic symbols for four and five as well. The axiom references within the example remain distinct.'),
954:(102,107,102,0,3,r'\caption{قواعد~\Log{N2c}','The restriction on a occurs twice. The Arabic names for the introduction and elimination rules use the logical quantifier macros both times, with the same eigenvariable condition and exclusion of the falsity rule.'),
955:(106,110,101,0,3,r'\label{sfr:siz:red-alt:prob:nat-nat}','The alternate reduction exercise retains functions from the naturals to themselves and the surjection onto binary sequences. Its key uses red-alt so the two versions can coexist without a duplicate label.')}
def legacy():
 details=[]
 for n,(a,b,near,up,down,key,reason) in cases.items():
  r=base[n-1];f=path(r);ar=p.read(live,f)
  index=min([k for k,z in enumerate(ar,1)if key in z],key=lambda j:abs(near-j))
  i=index-up;j=index+down
  if n==953:j=next(k for k,z in enumerate(ar,1) if r'\Log{KTB} \Proves/ \Log{5}' in z)
  assert 0<i<=j<=len(ar),(n,i,j)
  en='\n'.join(p.read(p.EN,f)[a-1:b]);text='\n'.join(ar[i-1:j])
  if n==219:assert r'\sFmla{\True}{!A \lor !B}, \sFmla{\True}{\lnot !B}, \sFmla{\False}{!A}' in '\n'.join(ar)
  if n==528:assert 'وبفرض الاستقراء' not in text and r'\Diamond' in text
  if n==754:assert r'\Lambda' not in text and r'\Pi' in text
  if n==948:assert 'إلا إذا كانت معرفة' in text
  details.append([n,r['proposal'],f,f'{a}-{b}',f'{i}-{j}',*encode(en,text),reason])
 save('CARRIED_NON_PR.tsv','row proposal file english_lines arabic_lines english arabic reason',details)
 lookup={(k,f):n for n,k,f,*_ in details}
 assert len(lookup)==21 and len(draft)==1138 and len(base)==955
 hunks=rows(OUT/'OPEN_PR_HUNKS_ar.tsv')
 assert len(hunks)==921
 for seq,out in [(base,'PROPOSED_CORRECTIONS_INDEX_ar.tsv'),(draft,'DRAFT_INDEX_ar.tsv')]:
  data=[]
  for n,r in enumerate(seq,1):
   f=path(r);k=r['proposal']
   if k.startswith('#'):
    options=[x['hunk']for x in hunks if x['hunk'].split('-')[0]==k[1:] and x['file']==f]
    assert options,(n,k,f)
    lhs=p.norm(r['english_a699128f'])
    exact=[h for h in options if lhs==p.norm(p.H[h]['old']) and lhs]
    data.append([n,k,f,'OPEN_PR_HUNKS_ar.tsv',' '.join(exact or options),'hunk'])
   else:
    index=lookup[k,f]
    if seq is base:assert n==index
    data.append([n,k,f,'CARRIED_NON_PR.tsv',index,'row'])
  save(out,'source_row legacy_id file evidence keys key_column',data)
  print(out,len(data),collections.Counter(r[-1]for r in data))
if __name__=='__main__' and '--repairs' not in sys.argv:legacy()
