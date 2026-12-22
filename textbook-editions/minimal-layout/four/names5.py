r"""names5.py <gu|mr|bn> <rules.tsv> [--go] [--own] : one spelling for each name and word. Rules: old (regular expression, from the beginning of a word; $ = end of the word) <tab> new.
Without --own: the chapters and SLC; with --own: the texts of the six books. Fork 2, Claude Opus 5.6 at effort max, 22 Dec 2026"""
import os,re,sys,collections
sys.stdout.reconfigure(encoding='utf-8')
l,rf=sys.argv[1:3]; go='--go' in sys.argv; F='F:/olp_lang_20261220/'
L={'bn':'\u0980-\u09ff','gu':'\u0a80-\u0aff','mr':'\u0900-\u0963\u0966-\u097f'}[l]+'\u200c\u200d'; B='(?<![%s])'%L; E='(?![%s])'%L
R=[(re.compile(B+'(?:'+a.replace('$',E)+')'),b) for a,b in (x.rstrip('\n').split('\t')[:2] for x in open(rf,encoding='utf-8') if x.strip() and not x.startswith('#'))]
D=[F+'tb7/%s/run/T/en/'%l,F+'tb7/%s/readme/'%l,F+'tb7/%s/run_il/T/en/'%l] if '--own' in sys.argv else [F+'fork2/work/%s/content/'%l,F+'fork2/slc/%s/'%l]
C=collections.Counter(); X=collections.defaultdict(list); n=0
for d in D:
    for r,_,fs in os.walk(d):
        for f in sorted(fs):
            if not f.endswith(('.tex','.md','.tsv')): continue
            p=os.path.join(r,f); t=t0=open(p,encoding='utf-8',newline='').read()
            for a,b in R:
                for m in a.finditer(t):
                    if m.group(0)!=b: C[m.group(0)+' > '+b]+=1; X[m.group(0)].append(f[:-4]+': '+re.sub('\\s+',' ',t[max(0,m.start()-28):m.end()+22]))
                t=a.sub(b,t)
            if t!=t0:
                n+=1; assert t.count('\n')==t0.count('\n')
                if go: open(p,'w',encoding='utf-8',newline='').write(t)
print(l,'files','changed' if go else 'to change',n,'places',sum(C.values()))
for k,v in C.most_common(): print(k,v,'|',' || '.join(X[k.split(' > ')[0]][:3 if v<9 else 1]))
