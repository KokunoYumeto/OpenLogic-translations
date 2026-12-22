# termscan.py <l,...> [terms file]: for each English technical term, the word stem of the translation that goes with it most, how many of the paragraphs with the term have it,
# and the runners-up; paragraphs without any of the first stems are the places to look at (-> termscan_<l>.json). Fork 2, Claude Opus 5.6 at effort max, 22 Dec 2026
import re,sys,json,collections,math
sys.stdout.reconfigure(encoding='utf-8')
T='''conjuncts?|disjuncts?|connectives?|antecedents?|consequents?|premises?|conclusions?|sentences?~sentences? of|statements?|minimization|composition|projections?|substitution|substitutable|scope|free variables?|bound variables?|variable assignments?|satisfiable|satisfie[sd]|satisfaction|truth[- ]values?|truth tables?|valuations?|tautolog(?:y|ies)|tautological(?:ly)?|contradictions?|consistent|inconsistent|inconsistency|soundness|completeness|compactness|axioms?|axiom schemas?|schemas?|inference rules?|rules? of inference|theorems?|lemmas?|corollar(?:y|ies)|proof systems?|deduction theorem|derivability|entails?|entailment|logical consequences?|equivalen(?:t|ce)|equivalence class(?:es)?|equivalence relations?|partitions?|partial orders?|linear orders?|total orders?|well[- ]order(?:ings?|ed)?|well[- ]founded|ordinals?|cardinals?|cardinality|transfinite|successors?|limit ordinals?|subsets?|proper subsets?|power sets?|unions?|intersections?|ordered pairs?|cartesian products?|relations?|domains?|codomains?|ranges?|injective|surjective|bijections?|inverses?|enumerations?|diagonal(?:ization)?|halting|halts?|tapes?|states?|instructions?|configurations?|inputs?|outputs?|computable|computably enumerable|decidab(?:le|ility)|undecidab(?:le|ility)|recursive|primitive recursive|partial recursive|characteristic functions?|representab(?:le|ility)|numerals?|standard models?|nonstandard|isomorphi(?:c|sms?)|elementar(?:y|ily)|substructures?|expansions?|reducts?|overspill|interpolants?|interpolation|definab(?:le|ility)|accessible|accessibility|possible worlds?|necessar(?:y|ily)|frames?|canonical models?|filtrations?|counterfactuals?|knowledge|intuitionistic|constructions?|cut elimination|sequent calculus|natural deduction|normal forms?|normalization|eigenvariables?|subformulas?|main (?:operator|connective)s?|height|degree|rank|branch(?:es)?|prefix(?:es)?|assumptions?|induction hypothesis|inductive step|induction basis|by induction|abstractions?|applications?|reduc(?:es|tion)|redex(?:es)?|combinators?|fixed points?|iterations?|hierarch(?:y|ies)|stages?|urelements?|separation|replacement|foundation|choice'''.split('|')
# the list is split at top-level bars only
s='|'.join(T); terms=[]; d=0; c=''
for ch in s:
    if ch=='(' : d+=1
    if ch==')' : d-=1
    if ch=='|' and d==0: terms.append(c); c=''
    else: c+=ch
terms.append(c)
MA=re.compile(r'\\\[.*?\\\]|(?<!\\)\$(?:[^$\\]|\\.)*?\$|\\begin\{(align\*?|equation\*?|multline\*?|gather\*?|prooftree|tikzpicture|oltableau)\}.*?\\end\{\1\}',re.S)
def clean(t):
    t=MA.sub(' ',t); t=re.sub(r'!!\^?a?\{[^}]*\}s?',' ',t); t=re.sub(r'\\(?:ol[a-z]*|label|cite\w*|zcref|ref|begin|end|includegraphics|tag\w*|iftag|input|index|usetoken|printtoken)\*?(?:\[[^\]]*\])*(?:\{[^{}]*\})*',' ',t); return re.sub(r'\\[A-Za-z]+\*?',' ',t)
def stems(t,l):
    W=re.findall(r'[^\s\W\d_](?:[^\s\W\d_]|[\u0300-\u036f\u0900-\u0dff\u200c\u200d])*',t); o=set()
    for w in W:
        w=w.lower().replace('\u200d','').replace('\u200c','')
        if len(w)<3: continue
        k=5 if l!='jv' else 6
        o.add(w[:k] if len(w)>k else w)
    return o
for l in sys.argv[1].split(','):
    P=json.load(open('read_%s/para.json'%l,encoding='utf-8'))['pairs']; E=[clean(q['en']) for q in P]; S=[stems(clean(q['tr']),l) for q in P]; N=len(P); df=collections.Counter(x for s_ in S for x in s_)
    print('=====',l); out={}
    for t in terms:
        q=t.split('~')[0]; R=re.compile(r'(?<![\w\-])(?:%s)(?![\w])'%q,re.I); I=[i for i in range(N) if R.search(E[i])]
        if len(I)<6: continue
        c=collections.Counter(x for i in I for x in S[i]); n=len(I)
        sc=sorted(((c[x]/n-(df[x]-c[x])/max(1,N-n))*math.sqrt(c[x]/n),x) for x in c if c[x]>=2)[::-1][:6]
        if not sc: continue
        first=[sc[0][1]]; left=[i for i in I if first[0] not in S[i]]; line='%s %d: %s %d%%'%(t.split('~')[0].replace('(?:','('),n,sc[0][1],100*c[sc[0][1]]/n)
        for _ in range(2):      # what stands in the rest
            c2=collections.Counter(x for i in left for x in S[i]); m=len(left)
            if m<3: break
            s2=sorted(((c2[x]/m-df[x]/N)*math.sqrt(c2[x]/m),x) for x in c2 if c2[x]>=2 and x not in first)[::-1][:1]
            if not s2 or s2[0][0]<0.12: break
            x=s2[0][1]; line+=' | %s %d'%(x,c2[x]); first.append(x); left=[i for i in left if x not in S[i]]
        line+=' | rest %d'%len(left); out[t]=[first,left]; print(line)
    json.dump(out,open('termscan_%s.json'%l,'w',encoding='utf-8'),ensure_ascii=False)
