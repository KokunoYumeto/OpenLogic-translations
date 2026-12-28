# subheads.py FOLDER [print] : headings that stand alone at the foot of a page (0), or with one line below them (1), in every PDF of FOLDER.
# A heading is found by its type: whole lines in bold from the left edge, not the head of a statement. So unnumbered subheadings and titles of two lines are found too, which hits.py does not see,
# also when most of the page below them is empty. Lines of the contents and ordinary lines that happen to be bold are left out as far as the program can tell; look at every page it names.
# Claude Opus 5.6 (effort max), 28 December 2026. CC0 1.0
import fitz,sys,glob,os,re
NAMES='Definition|Theorem|Lemma|Corollary|Example|Problem|Remark|Axiom|Claim|Case|Proposition|Définition|Théorème|Lemme|Corollaire|Exemple|Exercice|Problème|Remarque|Axiome|Affirmation|Convention|Cas|Règle|Conjecture|Fait|Thèse|Note'
bold=lambda s: 'Bold' in s['font'] or '-B' in s['font'] or 'Heros' in s['font']
for f in sorted(glob.glob(sys.argv[1]+'/*.pdf')):
    if 'debug' in f or 'cover' in f or ('print' in f)!=(len(sys.argv)>2) and 'complete' not in f: continue
    d=fitz.open(f); O=[]; top,bot=(108,690) if 'complete' in f else ((35,550) if 'screen' in f else (60,596))
    for i,p in enumerate(d):
        L=[]
        for b in p.get_text('dict',flags=fitz.TEXTFLAGS_DICT&~fitz.TEXT_PRESERVE_IMAGES)['blocks']:
            for l in b.get('lines',[]):
                S=[s for s in l['spans'] if s['text'].strip()]
                if S and top<S[0]['origin'][1]<bot: L.append((S[0]['origin'][1],l['bbox'][0],' '.join(s['text'].strip() for s in S),all(map(bold,S)),max(s['size'] for s in S)))
        R=[]
        for y,x,t,b,z in sorted(L):
            if R and y-R[-1][0]<4: R[-1]=[R[-1][0],min(R[-1][1],x),R[-1][2]+' '+t,R[-1][3] and b,max(R[-1][4],z)]
            else: R.append([y,x,t,b,z])
        if len(R)<3: continue
        left=min(r[1] for r in R)
        for n in (0,1):
            k=len(R)-1-n; h=[]
            if n and R[-1][3]: break
            while k>=0 and R[k][3] and 9.5<=R[k][4]<17: h.insert(0,R[k]); k-=1
            if not h or k<0 or len(h)>3 or abs(h[0][1]-left)>2: continue
            t=' '.join(r[2] for r in h)
            if re.match(r'(?:%s)\b.*\d'%NAMES,t) or re.search(r'(?:[.:;,!?]|\s\d+)$',t) or len(t)<4 or h[0][0]-R[k][0]<18: continue
            O.append((i+1,n,t[:50]))
    print(os.path.basename(f),O)
