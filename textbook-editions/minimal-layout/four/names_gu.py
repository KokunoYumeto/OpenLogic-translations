r"""names_gu.py [--go] [--own] : Gujarati, one spelling for each name and for each word that stood in two spellings; "corollary" is ઉપસિદ્ધાંત, as the printed theorem name.
Without --own: the chapters and SLC; with --own: the texts of the six books. Fork 2, Claude Opus 5.6 at effort max, 22 Dec 2026"""
import os,re,sys,collections
sys.stdout.reconfigure(encoding='utf-8')
go='--go' in sys.argv; F='F:/olp_lang_20261220/'; L='\u0a80-\u0aff\u200c\u200d'; B='(?<![%s])'%L; E='(?![%s])'%L
R=[('કૅન્ટર|કેન્ટર|કેન્ટોર','કૅન્ટૉર'),('પીઆનો|પિયાનો|પેનો(?=[%s]*\\s+અંકગણિત)'%L,'પેયાનો'),('તાર્સ્કી','ટાર્સ્કી'),('ફોન(?=\\s+નોયમ)','વૉન'),('નોયમાન','નોયમન'),('જેન્ટ્ઝેન','ગેન્ટ્ઝેન'),('ગેન્ટ્ઝનનું','ગેન્ટ્ઝેનનું'),
('ગેન્ટ્ઝને','ગેન્ટ્ઝેને'),('ડેડકિન્ડ','ડેડેકિન્ડ'),('રોસેર','રોસર'),('ડાવિડ','ડેવિડ'),('લેવેન્હાઇમ','લેવેનહાઇમ'),('ફ્રેન્કલ','ફ્રેન્કેલ'),('લુઇસ','લૂઈસ'),('અવિગાડ','એવિગાડ'),('રિચાર્ડ','રિચર્ડ'),('પેટર','પેટેર'),('બ્રાઉવર','બ્રાઉર'),
('વાયર્સ્ટ્રાસ','વાયરસ્ટ્રાસ'),('બુલિયન|બૂલીય'+E,'બૂલિયન'),('અકરમાન','એકરમાન'),('ત્યૂરિંગ','ટ્યુરિંગ'),('ગોટલોબ|ગૉટલૉબ','ગોટ્લોબ'),('રૉબિન્સન','રોબિન્સન'),('લૂકા'+E,'લુકા'),('ફૉર્ટી','ફોર્ટી'),('જ્યોર્જ','જ્યૉર્જ'),('હોસ્પિટલ','હૉસ્પિટલ'),
('ઓનલાઇન','ઑનલાઇન'),('કમ્પ્યૂટર','કમ્પ્યુટર'),('મહત્વ','મહત્ત્વ'),('નહિ'+E,'નહીં'),('નહીંતર','નહિતર'),('હંમેશા'+E,'હંમેશાં'),('સ્થૂળ','સ્થૂલ'),('તત્કાળ','તત્કાલ'),('તકનિકી','તકનીકી'),('ઊલટાવ','ઉલટાવ'),('લૅમ્બ્ડા','લૅમ્બડા'),('પરાચલ','પ્રાચલ'),
('યથાવત'+E,'યથાવત્'),('માંગ(?=[ીેોવણ]|'+E+')','માગ'),('વાંચનીય','વાચનીય'),('વિપરિત','વિપરીત'),('સાબિતિક્ષમ','સાબિતીક્ષમ'),('અનિર્ણિત','અનિર્ણીત'),('એકકી','એકી'),('પહેલાથી','પહેલાંથી')]
SPEC={'computability/computability-theory/complement-ce.tex':[('પ્રમેય અને પરિણામ બતાવે','પ્રમેય અને ઉપસિદ્ધાંત બતાવે')],
'computability/computability-theory/rice-theorem.tex':[('તાત્કાલિક પરિણામ તેના','તાત્કાલિક ઉપસિદ્ધાંત તેના')],
'first-order-logic/completeness/completeness-thm.tex':[('ઉપપ્રમેય','ઉપસિદ્ધાંત')],'first-order-logic/sequent-calculus/soundness.tex':[('અનુપ્રમેયો','ઉપસિદ્ધાંતો'),('પરિણામનાં ઉપસિદ્ધાંતો','પરિણામના ઉપસિદ્ધાંતો')],
'first-order-logic/tableaux/soundness.tex':[('ઉપપ્રમેયો','ઉપસિદ્ધાંતો')],'incompleteness/introduction/undecidability.tex':[('આ પરિણામથી $\\Th{Q}$ અપૂર્ણ','આ ઉપસિદ્ધાંતથી $\\Th{Q}$ અપૂર્ણ')],
'methods/proofs/introduction.tex':[('પ્રમેય, લેમા અથવા પરિણામ','પ્રમેય, લેમા અથવા ઉપસિદ્ધાંત')]}
W=F+'fork2/work/gu/content/'; D=(F+'tb7/gu/run/T/en/',F+'tb7/gu/readme/') if '--own' in sys.argv else (W,F+'fork2/slc/gu/')
C=collections.Counter(); X=collections.defaultdict(list); n=0
for d in D:
    for r,_,fs in os.walk(d):
        for f in sorted(fs):
            if not f.endswith(('.tex','.md','.tsv')): continue
            p=os.path.join(r,f).replace('\\','/'); t=t0=open(p,encoding='utf-8',newline='').read(); q=p[len(W):] if p.startswith(W) else f
            for a,b in SPEC.get(q,[]):
                k=re.compile('\\s+'.join(map(re.escape,a.split()))); m=k.search(t)
                if not m: print('NOT FOUND',q,a); continue
                ws=re.findall('\\s+',m.group(0)); y=b.split(' '); t=k.sub(lambda m:''.join(x+(ws[i] if i<len(ws) else (' ' if i<len(y)-1 else '')) for i,x in enumerate(y)),t); C['corollary']+=1
            for a,b in R:
                for m in re.finditer(B+'(?:'+a+')',t): C[m.group(0)+' > '+b]+=1; X[m.group(0)].append(f+': '+re.sub('\\s+',' ',t[max(0,m.start()-30):m.end()+22]))
                t=re.sub(B+'(?:'+a+')',b,t)
            if t!=t0:
                n+=1; assert t.count('\n')==t0.count('\n')
                if go: open(p,'w',encoding='utf-8',newline='').write(t)
print('files',n,dict(C)); print('\n'.join('%s | %s'%(k,' || '.join(v[:5])) for k,v in X.items() if len(v)<7))
