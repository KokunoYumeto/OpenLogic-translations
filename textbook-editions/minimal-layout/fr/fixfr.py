r"""fixfr.py: the French content back to Richard's structure (0c87d6b9): Proof Theory imported, his editorial notes
in French, our part notices, introductory paragraphs and macros out (kept in removed/fr/). Reads fr/m4 (main 4ca247b4),
writes the changed files to fr/fix/ and a full tree for test builds to fr/full2/."""
import json,re,os,sys,shutil,textwrap
R='F:/olp_lang_20261220/'; FR=R+'fr/m4/'; OUT=R+'fr/fix/'; FULL2=R+'fr/full2/'; RM=R+'removed/fr/'
sys.path.insert(0,R+'fr'); from fixfr_anchor import find; from fixfr_texts import NOTES,FULL
N=json.load(open(R+'fr_notes_en.json',encoding='utf-8'))
files={}; orig={}; removed={}
def get(p):
    if p not in files: files[p]=open(FR+p,encoding='utf-8').read(); orig[p]=files[p]
    return files[p]
def put(p,t): get(p); files[p]=t
def keep(p,what,txt): removed.setdefault(p,[]).append((what,txt))
def sub1(p,a,b,n=1):
    t=get(p); assert t.count(a)==n,(p,a[:70],t.count(a)); put(p,t.replace(a,b))
def block(txt):
    w=textwrap.wrap(txt,width=68,break_long_words=False,break_on_hyphens=False)
    return '\\begin{editorial}\n'+'\n'.join('  '+x for x in w)+'\n\\end{editorial}'
C='content/'
# 1. Proof Theory in the root list
sub1(C+'content.tex','\\olimport[set-theory]{set-theory}\n','\\olimport[set-theory]{set-theory}\n\n\\olimport[proof-theory]{proof-theory}\n')
# 2. part notices of ours -> \olpart
for p in [x for x in list(N) if 0]: pass
NOTICE=re.compile(r'\\begin\{OLPartNotice\}\{(\\olpart\{\w+\}\{[^{}]*(?:\{[^{}]*\}[^{}]*)*\})\}\n(.*?)\\end\{OLPartNotice\}\n',re.S)
for d,_,fs in os.walk(FR+C):
    for f in fs:
        p=os.path.relpath(os.path.join(d,f),FR).replace('\\','/')
        if not f.endswith('.tex') or 'OLPartNotice' not in open(FR+p,encoding='utf-8').read(): continue
        t=get(p); ms=NOTICE.findall(t); assert len(ms)==1,(p,len(ms))
        keep(p,'part notice of ours (replaced Richard\'s editorial note)',ms[0][1]); put(p,NOTICE.sub(lambda m:m.group(1)+'\n',t))
# 3. paragraphs of ours in part and chapter files, where Richard has only his note and the imports
STRUCT=re.compile(r'^\s*(%|\\ol|\\OL|\\documentclass|\\begin\{document\}|\\end\{document\}|\\iftag|\\tag|\{\\ol|\}|\\clearpage|\\begingroup|\\endgroup|\\begin\{editorial\}|\\end\{editorial\}|$)')
def prose_out(p):
    en=open(R+'z/OpenLogic/'+p,encoding='utf-8').read().replace('\r\n','\n')
    if '\\olimport' not in en: return
    t=get(p); L=t.split('\n'); out=[]; gone=[]
    for x in L:
        (out if STRUCT.match(x) else gone).append(x)
    if gone:
        keep(p,'introductory text of ours (in place of Richard\'s editorial note)','\n'.join(gone)+'\n')
        s='\n'.join(out); s=re.sub(r'\n{3,}','\n\n',s); put(p,s)
for o in N:
    if o['f'] in FULL: continue
    prose_out(C+o['f'])
# 4. sequences of our own in Proof Theory
p=C+'proof-theory/sequent-calculus/sequent-calculus.tex'; t=get(p); m=re.search(r'\\begingroup\n.*?\\endgroup\n\\clearpage\n',t,re.S); assert m
keep(p,'tables of related calculi, a section of ours',m.group(0)); put(p,t.replace(m.group(0),'\n'))
p=C+'proof-theory/proof-theory.tex'; sub1(p,'\\olimport[proof-search]{proof-search}\n',''); keep(p,'chapter import of ours','\\olimport[proof-search]{proof-search}\n')
p=C+'proof-theory/propositions-as-types/propositions-as-types.tex'; sub1(p,'\n\\olimport{sequent-natural-deduction}\n','\n%\\olimport{sequent-natural-deduction}\n')
# 5. our proof-version macro -> Richard's \oliflabeldef
FPV=re.compile(r'\\frproofversions\{([^{}]*)\}\{([^{}]*)\}\{([^{}]*)\}')
for p in (C+'sets-functions-relations/size-of-sets/comparing-size.tex',C+'sets-functions-relations/size-of-sets/equinumerous-sets.tex'):
    t=get(p); ms=FPV.findall(t); assert len(ms)==1,p
    keep(p,'headings of our proof-version macro',ms[0][0]+' / '+ms[0][1]); put(p,FPV.sub(lambda m:'\\oliflabeldef{%s}'%m.group(3),t))
# 6. Richard's notes
cnt={}
for n,o in enumerate(N):
    f=o['f']; p=C+f
    if f in FULL: continue
    en=open(R+'z/OpenLogic/'+p,encoding='utf-8').read().replace('\r\n','\n').split('\n')
    E=[j for j,x in enumerate(en) if re.match(r'\s*\\begin\{editorial\}',x)]
    i=next(k for k,j in enumerate(E) if ' '.join(' '.join(en[j+1:j+40]).split()).startswith(o['en'][:40].strip())) if len(E)>1 else 0
    fr=get(p).split('\n')
    if n==48:
        js=[j for j,x in enumerate(fr) if x.strip()=='Ainsi, $\\cardle{A}{\\Pow{A}}$.']; assert len(js)==1; at=js[0]
    else:
        at=find(f,i,en,fr); assert isinstance(at,int),(n,f,at)
    fr[at+1:at+1]=['',block(NOTES[n]),'']
    s='\n'.join(fr); s=re.sub(r'\n{3,}','\n\n',s); put(p,s)
# 6b. editorial notes of ours, in files where Richard has none
ED=re.compile(r'\n?\\begin\{editorial\}.*?\\end\{editorial\}\n?',re.S)
for d,_,fs in os.walk(FR+C):
    for f in fs:
        if not f.endswith('.tex'): continue
        p=os.path.relpath(os.path.join(d,f),FR).replace('\\','/'); q=R+'z/OpenLogic/'+p
        if not os.path.exists(q) or '\\begin{editorial}' in open(q,encoding='utf-8').read(): continue
        t=get(p)
        if '\\begin{editorial}' not in t: continue
        for m in ED.findall(t): keep(p,'editorial note of ours (Richard\'s file has none)',m.strip('\n')+'\n')
        put(p,re.sub(r'\n{3,}','\n\n',ED.sub('\n',t)))
# 7. three sections translated again from 0c87d6b9
for f,txt in FULL.items():
    p=C+f; keep(p,'the whole former French text of this section (rewritten by us)',get(p)); put(p,txt)
# 8. the two macros of ours in the configuration
p='open-logic-config.sty'; t=get(p)
a=t.index('% Le lecteur complet expose les variantes'); b=t.index('\\renewcommand{\\TAss}')
keep(p,'proof-version macro of ours',t[a:b]); t=t[:a]+t[b:]
a=t.index('% Sur papier, placer la notice'); b=t.index('% Open Logic sync, 30 November 2026')
keep(p,'part-notice environment of ours',t[a:b]); t=t[:a]+t[b:]
# the label of the start arrow in the state diagrams (21 Dec 2026)
t=t.rstrip('\n')+'\n\n'+"% Étiquette de la flèche de l'état initial dans les diagrammes de machines\n\\AtBeginDocument{\\tikzset{initial text/.try=départ}}"+'\n'; put(p,t)
# write
if os.path.isdir(OUT): shutil.rmtree(OUT)
ch=[p for p in files if files[p]!=orig[p]]
for p in ch:
    q=OUT+p; os.makedirs(os.path.dirname(q),exist_ok=True); open(q,'w',encoding='utf-8',newline='\n').write(files[p])
if os.path.isdir(FULL2): shutil.rmtree(FULL2)
shutil.copytree(FR,FULL2)
for p in ch: open(FULL2+p,'w',encoding='utf-8',newline='\n').write(files[p])
for p,L in removed.items():
    q=RM+p+'.removed.txt'; os.makedirs(os.path.dirname(q),exist_ok=True)
    open(q,'w',encoding='utf-8',newline='\n').write(''.join('%% Taken out of %s on 20 Dec 2026 (OpenLogic-fr main 4ca247b4): %s\n%s\n'%(p,w,x) for w,x in L))
print(len(ch),'files changed;',len(removed),'files with text kept in removed/fr')
