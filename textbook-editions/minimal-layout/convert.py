# convert.py <lang> ... : makes one language edition work on both versions of Richard's style file
# (cleveref on master, zref-clever on the zref branch). Reads repos/<lang>.zip, writes out/<lang>/ (changed files only) and out/<lang>.deleted
import sys,re,zipfile,os,shutil,json
R='F:/olp_lang_20261220/'; D='C:/Users/Floris/Documents_bulk/olp_status_20261115/whole_returns_20261201/OLP_WHOLE_FINISH_3_checkpoint_41_20261204T1822Z_unzipped/zref/'
ID={'arc':'ar-classical'}
def base(l):
    z=zipfile.ZipFile(R+'repos/'+l+'.zip'); return {x.filename.split('/',1)[1]:z.read(x) for x in z.infolist() if not x.is_dir()}
SENT={('tr','content/sets-functions-relations/size-of-sets/zig-zag.tex','sfr:siz:zigzag:prob:posint-n'),('tr','content/turing-machines/machines-computations/combining-machines.tex','tur:mac:dis:prob:disc-succ')}
def refs(t,l,p):
    n=0
    def f(m):
        nonlocal n; n+=1; c=m.group(1); a=m.group(2)
        if c=='cpageref': return r'\zcpageref{'+a+'}'
        return (r'\zcref[S]{' if c=='Cref' or (l,p,a) in SENT else r'\zcref{')+a+'}'
    t=re.sub(r'\\crefrange\{([^{}]*)\}\{([^{}]*)\}',lambda m:r'\zcref[range]{'+m.group(1)+','+m.group(2)+'}',t)
    t=re.sub(r'\\(Cref|cref|cpageref)\{([^{}]*)\}',f,t); return t
COMPAT=r'''% ---------------------------------------------------------------------------
% Names for cross-references.
% The texts use \zcref and \zcpageref. These lines work with both versions of
% sty/open-logic.sty. If it loads zref-clever, the names are declared below
% and the \crefname lines in the files of this translation have no effect.
% If it loads cleveref, \zcref is passed on to cleveref.
\ifdefined\zcsetup
\providecommand*\crefname[3]{}
\providecommand*\Crefname[3]{}
\providecommand*\crefformat[2]{}
\providecommand*\Crefformat[2]{}
\providecommand*\crefpairconjunction{}
\providecommand*\crefmiddleconjunction{}
\providecommand*\creflastconjunction{}
\providecommand*\crefpairgroupconjunction{}
\providecommand*\crefmiddlegroupconjunction{}
\providecommand*\creflastgroupconjunction{}
\providecommand*\crefrangeconjunction{}
% Examples, lemmas, propositions, corollaries and definitions share the theorem
% counter, and exercises restart in every chapter. Without this line, lists of
% references to several chapters come out in the wrong order.
\zcsetup{counterresetby={ex=chapter,lem=chapter,prop=chapter,cor=chapter,defn=chapter,probd=chapter}}
% In an appendix, a section keeps the name of a section, and a paragraph that of a paragraph.
\AddToHook{cmd/appendix/after}{\zcsetup{countertype={section=section,subsection=section,subsubsection=section,paragraph=paragraph,subparagraph=paragraph}}}
@@ZREF@@\else
\makeatletter
\DeclareRobustCommand*\zcref[2][]{%
  \def\olzcreftype{#1}\def\olzcrefS{S}\def\olzcrefrange{range}%
  \ifx\olzcreftype\olzcrefS \Cref{#2}%
  \else\ifx\olzcreftype\olzcrefrange \olzcrefranges#2\@nil
  \else \cref{#2}\fi\fi}
\def\olzcrefranges#1,#2\@nil{\crefrange{#1}{#2}}
\DeclareRobustCommand*\zcpageref[1]{\cpageref{#1}}
\makeatother
@@CREF@@\fi
% ---------------------------------------------------------------------------

'''
def lower(s,l): # the sentence-internal form of the word for "appendix", following the case the language uses for the other names
    return s[0].lower()+s[1:] if l in('es','tr') else s
def run(l):
    B=base(l); i=ID.get(l,l); ch={}; dele=[]
    def get(p): return (ch.get(p) or B[p]).decode('utf-8-sig')
    def put(p,t):
        b=t.replace('\r\n','\n').encode('utf-8')
        if b!=B.get(p): ch[p]=b
    # 1. the texts
    for p in sorted(B):
        if p.startswith('content/') and p.endswith('.tex'):
            t=get(p); u=refs(t,l,p)
            if u!=t: put(p,u)
    # 2. the language file
    q=open(D+i+'/files/open-logic-locale.sty',encoding='utf-8').read(); q=q[q.find('% zref-clever reference names'):].split('\n',1)[1]
    q=q.replace('% End of zref-clever language definition.\n',''); q=re.sub(r"\n% Restore this locale's.*?remain active\.\n",'\n% keep the names declared here for the types that the style files set up without a name\n',q,flags=re.S).strip()+'\n'
    loc=get('open-logic-locale.sty'); cfg=get('open-logic-config.sty')
    a=re.search(r'setlocalecaption\{(\w+)\}\{appendix\}\{(.*)\}',loc) or re.search(r'setlocalecaption\{(\w+)\}\{appendix\}\{(.*)\}',cfg)
    b=re.search(r'setlocalecaption\{\w+\}\{appendices\}\{(.*)\}',loc) or re.search(r'setlocalecaption\{\w+\}\{appendices\}\{(.*)\}',cfg)
    A,P=a.group(2),b.group(1)
    if 'type=appendix' not in q and l!='es':
        g=re.search(r'type=axiom,\n((?:    (?:gender|variant)=.*\n)*)',q).group(1)
        g=re.sub(r'gender=\w+','gender='+{'hi':'m','te':'n','ta':'n','ar':'m','arc':'m','pnb':'m','ps':'f'}.get(l,'m'),g)
        n='    name-sg={%s},\n    name-pl={%s},\n    Name-sg={%s},\n    Name-pl={%s},\n'%(lower(A,l),lower(P,l),A,P)
        blk='  type=appendix,\n'+g+n
        if l in('ar','arc'): blk+='    variant=acc,\n'+n+'    variant=gen,\n'+n
        q=q.replace('  type=axiom,\n',blk+'  type=axiom,\n',1)
    c='\\AddToHook{begindocument/end}[olp-locale-reference-appendix]{%\n'+''.join('  \\crefname{%s}{%s}{%s}\\Crefname{%s}{%s}{%s}%%\n'%(k,lower(A,l),lower(P,l),k,A,P) for k in('appendix','subappendix'))+'}\n'
    blk=COMPAT.replace('@@ZREF@@',q).replace('@@CREF@@',c)
    L=loc.split('\n'); k=0
    while k<len(L) and (L[k].startswith('%') or not L[k].strip()): k+=1
    put('open-logic-locale.sty','\n'.join(L[:k])+'\n'+blk+'\n'.join(L[k:]))
    # 3. environments: the copies in Hindi and Chinese repeat Richard's file
    if l in('hi','zh'): dele.append('open-logic-envs.sty')
    # 4. photo credits
    p='open-logic-credit-field-direction.sty'
    if p in B:
        t=get(p); m=re.search(r'\\long\\def\\OLPCreditSplitItem.*?\n\}\n',t,re.S); s=m.group(0); assert s.count(r'\cpageref')==2
        t=t.replace(s,'\\ifdefined\\zcsetup\n'+s.replace(r'\cpageref',r'\zcpageref')+'\\else\n'+s+'\\fi\n'); put(p,t)
    # 5. single places
    if l=='tr': t=get('open-logic-config.sty'); assert t.count(r'\Cref{\taglist@result}')==1; put('open-logic-config.sty',t.replace(r'\Cref{\taglist@result}',r'\zcref[S]{\taglist@result}'))
    if l=='pnb':
        p='open-logic-reference-gap.sty'; t=get(p); t=t.replace('\\makeatletter\n','\\ifdefined\\zcsetup\\else\n\\makeatletter\n',1); assert t.rstrip().endswith('\\makeatother'); put(p,t.rstrip()+'\n\\fi\n')
    if l=='arc':
        p='open-logic-fixed-stems-20261130.tex'; t=get(p)
        for s,e in ((r'\NewCommandCopy\OLBuildOriginalProbd\probd','\n}\n'),(r'\cs_new_nopar:Npn\ol_build_expected_grouped_theorem_counter:','hierarchy-and-values-unchanged}\n}\n'),(r'\def\OLBuildExpectedBabelLeqnoFlip','companion-label-export-only}%\n}\n')):
            assert t.count(s)==1; x=t.index(s); y=t.index(e,x)+len(e); t=t[:x]+'\\ifdefined\\zcsetup\\else\n'+t[x:y]+'\\fi\n'+t[y:]
        put(p,t)
    # 6. build settings: a clone compiles with TeX alone
    t=get('latexmkrc'); t=re.sub(r'\n?# BEGIN OLP COVERAGE PREFLIGHT.*?# END OLP COVERAGE PREFLIGHT\n','\n',t,flags=re.S)
    m=re.search(r'# BEGIN OLP NATIVE LINK INK COVERAGE\n(.*?)# END OLP NATIVE LINK INK COVERAGE\n',t,re.S)
    if m:
        body=''.join('  '+x+'\n' for x in m.group(1).strip().split('\n'))
        t=t.replace(m.group(0),"# Optional: fit the clickable areas of the links to the right-to-left text.\n# Needs Python 3.11 and requirements-native-links.txt; set OLP_FIT_LINKS=1 to use it.\nif ($ENV{'OLP_FIT_LINKS'}) {\n"+body+"}\n")
    put('latexmkrc',re.sub(r'\n{3,}','\n\n',t))
    return B,ch,dele
if __name__=='__main__':
    for l in sys.argv[1:]:
        B,ch,dele=run(l); o=R+'out/'+l; shutil.rmtree(o,ignore_errors=True)
        for p,b in ch.items(): os.makedirs(os.path.dirname(o+'/'+p),exist_ok=True); open(o+'/'+p,'wb').write(b)
        json.dump(dele,open(R+'out/'+l+'.deleted','w'))
        left=[p for p in B if (p.startswith('content/') or '/' not in p) and p.endswith('.tex') and re.search(r'\\(c|C)ref(range)?\b|\\cpageref',(ch.get(p) or B[p]).decode('utf-8','replace')) and p not in dele]
        print(l,len(ch),'changed',dele,'| still direct old commands:',left)
