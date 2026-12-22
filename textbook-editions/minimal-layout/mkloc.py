# mkloc.py <lang> ... : one language edition in the layout of locale/LOCALIZATION.md, nothing else.
# Reads repos/<lang>.zip (the present main) and lang/<lang>.py (what is particular to the language), writes min/<lang>/ (the whole repository)
import sys,re,zipfile,os,shutil,json,importlib.util
sys.path.insert(0,'F:/olp_lang_20261220'); R='F:/olp_lang_20261220/'
from convert import refs,ID
from lang.common import tidy
UP=zipfile.ZipFile(R+'repos/up_zref.zip'); UPRE=UP.namelist()[0].split('/')[0]+'/'
up=lambda p:UP.read(UPRE+p).decode('utf-8').replace('\r\n','\n')
def base(l):
    z=zipfile.ZipFile(R+'repos/'+l+'.zip'); n=z.namelist()[0].split('/')[0]+'/'; return {x.filename[len(n):]:z.read(x) for x in z.infolist() if not x.is_dir()}
def load(l):
    s=importlib.util.spec_from_file_location('L_'+l,R+'lang/'+l+'.py'); m=importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
def sub1(t,a,b):
    assert t.count(a)==1,(t.count(a),a[:80]); return t.replace(a,b)
def drivers(L,l):
    i=ID.get(l,l); o={}
    head=lambda t,path:sub1(sub1(t,r'% \newcommand*{\ollangid}{<langid>}'+'\n',r'\newcommand*{\ollangid}{%s}'%i+'\n'),r'% \newcommand*{\ollanguage}{<language>}'+'\n',r'\newcommand*{\ollanguage}{%s}'%L.babel+'\n'+(('%% cleveref has no names for %s. They are in open-logic-locale.sty.\n\\newcommand*{\\olreferencelanguage}{english}\n'%L.babel.capitalize()) if L.babel not in('spanish','french') else ''))
    for k,d in(('section','../../..'),('chapter','../..'),('part','..')):
        p='include/open-logic-%s.tex'%k; t=up(p); a=re.search(r'\n\\newcommand\*?\{\\olpath\}\{([./]*)\}\n',t); q=a.group(1)
        t=t.replace(a.group(0),a.group(0).replace('\n\\newcommand','\n% \\newcommand')); b='% \\newcommand*{\\olpath}{'+('../..' if q=='.' else q+'/../..')+'}\n'; t=sub1(t,b,b[2:]); t=head(t,p)
        t=sub1(t,'\\input{\\olpath/sty/open-logic.sty}\n',L.fonts_short+'\\input{\\olpath/sty/open-logic.sty}\n'); o[p]=t
    for f,w in(('open-logic-complete.tex',L.title_complete),('open-logic-debug.tex',L.title_debug)):
        t=up(f); a=re.search(r'\n\\newcommand\*?\{\\olpath\}\{\.\}\n',t); t=t.replace(a.group(0),a.group(0).replace('\n\\newcommand','\n% \\newcommand'))
        b=re.search(r'\n% (\\newcommand\*?\{\\olpath\}\{\.\./\.\.\}\n)',t); t=t.replace(b.group(0),'\n'+b.group(1)); t=head(t,f)
        if f=='open-logic-complete.tex':
            t=sub1(t,'\\usepackage{mathpazo}\n\\usepackage{helvet}\n\\usepackage{courier}\n',L.fonts_main)
            t=sub1(t,'\\usepackage{gitinfo2}\n','% Load open-logic-complete-config.sty also when latexmk adds the language to\n% the name of the PDF\n\\newcommand*{\\oljobname}{open-logic-complete}\n\n\\usepackage{gitinfo2}\n')
            t=sub1(t,'\nComplete Build\n','\n'+w+'\n')
            if getattr(L,'bibstyle',None): t=sub1(t,r'\bibliographystyle{\olpath/bib/natbib-oup}',r'\bibliographystyle{%s}'%L.bibstyle)
        else:
            m=re.search(r'\n(Debug Build)\n',t); t=sub1(t,'\nDebug Build\n','\n'+w+'\n')
            x=re.search(r'\\usepackage\{lmodern\}\n|\\usepackage\{mathpazo\}\n\\usepackage\{helvet\}\n\\usepackage\{courier\}\n',t)
            t=t.replace(x.group(0),L.fonts_short) if x else sub1(t,'\\usepackage{gitinfo2}\n',L.fonts_short+'\n\\usepackage{gitinfo2}\n')
            t=sub1(t,'\\usepackage{gitinfo2}\n','\\newcommand*{\\oljobname}{open-logic-debug}\n\n\\usepackage{gitinfo2}\n')
        t=sub1(t,r'\quad (\ollanguage~/ \ollangid)',L.title_lang); t=sub1(t,r'Revision\gitRel: \gitAbbrevHash{} (\gitBranch)\\',L.title_rev)
        # fitting, as in the textbooks (mktb.fitcomplete): for the languages whose textbooks are fitted (21 Dec 2026)
        import mktb
        uni=re.search(r'\\input\{\\olpath/locale/\\ollangid/open-logic-(?:fonts|rtl)\.tex\}',o.get('open-logic-complete.tex',t))
        fit=mktb.fitcomplete(l,L,4 if uni else 1)
        if fit: t=sub1(t,'\\begin{document}\n',fit+'\n\\begin{document}\n')
        o[f]=t
    return o
NAMES=r'''% Names for cross-references. The texts use \zcref and \zcpageref.
\ifdefined\zcsetup
% sty/open-logic.sty loads zref-clever.
% Examples, lemmas, propositions, corollaries and definitions share the theorem
% counter, and exercises restart in every chapter. Without this line, lists of
% references to several chapters come out in the wrong order.
\zcsetup{counterresetby={ex=chapter,lem=chapter,prop=chapter,cor=chapter,defn=chapter,probd=chapter}}
% In an appendix, a section keeps the name of a section, and a paragraph that of a paragraph.
\AddToHook{cmd/appendix/after}{\zcsetup{countertype={section=section,subsection=section,subsubsection=section,paragraph=paragraph,subparagraph=paragraph}}}
@@Z@@\else
% sty/open-logic.sty loads cleveref: pass \zcref on to it.
\makeatletter
\DeclareRobustCommand*\zcref[2][]{%
  \def\olzcreftype{#1}\def\olzcrefS{S}\def\olzcrefrange{range}%
  \ifx\olzcreftype\olzcrefS \Cref{#2}%
  \else\ifx\olzcreftype\olzcrefrange \olzcrefranges#2\@nil
  \else \cref{#2}\fi\fi}
\def\olzcrefranges#1,#2\@nil{\crefrange{#1}{#2}}
\DeclareRobustCommand*\zcpageref[1]{\cpageref{#1}}
\makeatother
\newcommand*\olreferencenames{%
@@C@@}
% here, so that cleveref prepares its formats for lists, and again after babel
% has switched the language
\olreferencenames
\AddToHook{begindocument/end}{\olreferencenames}
\fi
'''
def names(L,l,B):
    # zref-clever names: from the December conversion (convert.py wrote them to out/<lang>)
    q=open(R+'out/'+l+'/open-logic-locale.sty',encoding='utf-8').read()
    k=q.index('}}}\n',q.index('cmd/appendix/after'))+4  # the end of the appendix hook (with or without paragraph, R8)
    z=q[k:q.index('\\else\n\\makeatletter')]
    z=re.sub(r'\n\n+','\n',z)
    for a,b in getattr(L,'zref_edits',[]): z=sub1(z,a,b)
    # R8 (Pedro Lima's settings, 20 Dec 2026): two consecutive references as a range, after the cap line (fork 1, 21 Dec 2026)
    if 'rangetopair' not in z:
        z=re.sub(r'^(\\zcsetup\{cap=[^\n]*\n)',lambda m:m.group(1)+"% A range in the text (\\zcref[range]) stays a range when it has only two members (Pedro Lima's settings, 20 Dec 2026).\n\\zcsetup{rangetopair=false}\n",z,count=1,flags=re.M)
        assert 'rangetopair' in z,l
    # cleveref names
    u=B['open-logic-reference-ui.sty'].decode('utf-8').replace('\r\n','\n'); a=u.index(r'\newcommand*\OLPLocaleReferenceNames{%')+len(r'\newcommand*\OLPLocaleReferenceNames{%')+1; c=u[a:u.index('\n}\n',a)+1]
    c=''.join('  '+x+'\n' for x in c.split('\n') if x.strip() and 'figurename' not in x and 'tablename' not in x)
    ap=q[q.index('[olp-locale-reference-appendix]{%\n')+len('[olp-locale-reference-appendix]{%\n'):]; ap=ap[:ap.index('\n}\n')+1]
    for a,b in getattr(L,'cref_edits',[]): c=sub1(c,a,b)
    return NAMES.replace('@@Z@@',z).replace('@@C@@',c+ap)
FL=re.compile(r'(\\begin\{(?:figure|table|wrapfigure|longtable|tabular|array)\*?\})(\[[^\]]*\])?')
def floats(p,t):
    """figures and tables are placed as in Richard's English"""
    try: e=up(p)
    except KeyError: return t
    a=FL.findall(e); b=FL.findall(t)
    if [x[0] for x in a]!=[x[0] for x in b] or a==b: return t
    k=iter(a); return FL.sub(lambda m:m.group(1)+next(k)[1],t)
def struct(l,p,t):
    """the structure of Richard's English: the parts he imports, his chapter ids, and no editorial
    note of ours where his file has none (what is taken out is kept in removed/<lang>/)"""
    try: e=up(p)
    except KeyError: return t
    nc=lambda s: re.sub(r'(?<!\\)%.*','',s)
    if p=='content/content.tex' and r'\olimport[proof-theory]{proof-theory}' in e and r'\olimport[proof-theory]{proof-theory}' not in t:
        a=r'\olimport[set-theory]{set-theory}'; assert t.count(a)==1,(l,p)
        t=t.replace(a,a+'\n\n'+r'\olimport[proof-theory]{proof-theory}',1)
    CH=re.compile(r'(\\olchapter\*?\s*(?:\[[^\]]*\])?\s*)\{([^}]*)\}\s*\{([^}]*)\}')
    ue=CH.findall(nc(e)); ut=CH.findall(nc(t))
    if len(ue)==len(ut) and [x[1:] for x in ue]!=[x[1:] for x in ut]:
        k=iter(ue); t=CH.sub(lambda m:m.group(1)+'{%s}{%s}'%next(k)[1:],t)
    ED=re.compile(r'\n?\\begin\{editorial\}.*?\\end\{editorial\}\n?',re.S)
    if not re.search(r'\\begin\{editorial\}',nc(e)) and re.search(r'\\begin\{editorial\}',nc(t)):
        gone=ED.findall(t); t=ED.sub('\n',t)
        q=R+'removed/%s/%s'%(l,p); os.makedirs(os.path.dirname(q),exist_ok=True)
        open(q,'w',encoding='utf-8',newline='\n').write('% Taken out of '+p+' on 20 Dec 2026: an editorial note of ours that Richard Zach\'s text does not have\n'+''.join(gone))
    return t
def build(l):
    L=load(l); B=base(l); i=ID.get(l,l); N={}
    g=lambda p:B[p].decode('utf-8-sig').replace('\r\n','\n')
    N['open-logic-config.sty']=L.config(g('open-logic-config.sty')).encode('utf-8')  # first: the texts may need its terms
    for p,b in B.items():
        if p.startswith('content/') and p.endswith('.tex'):
            t=b.decode('utf-8-sig').replace('\r\n','\n'); t=refs(t,l,p)
            t=re.sub(r'(\\ol(?:part|chapter))\[%s\]'%re.escape(i),r'\1',t)
            t=tidy(p,t)
            t=L.text(p,t) if hasattr(L,'text') else t
            t=floats(p,t)
            t=struct(l,p,t)
            N[p]=t.encode('utf-8')
        elif p.startswith('fonts/') and (L.keep_fonts(p) if callable(getattr(L,'keep_fonts',None)) else getattr(L,'keep_fonts',True)): N[p]=b
    for p,t in drivers(L,l).items(): N[p]=t.encode('utf-8')
    N['open-logic-complete-config.sty']=up('open-logic-complete-config.sty').encode('utf-8')
    N['open-logic-locale.sty']=L.locale(g('open-logic-locale.sty'),names(L,l,B)).encode('utf-8')
    # 22 Dec 2026 (fork 1): the bibliography words for OpenLogicProject/OpenLogic#488 (fork 2's, fork2/bibl/words/for_editions/),
    # appended to the locale file as in the committed editions; no effect until that pull request is merged
    # 22 Dec 2026, 17:0x UTC (fork 1): Richard's master sets the bibliography with biblatex since 22 Dec (#496, #498); the editions carry
    # biblatex's words (fork2/blx/strings/<l>.sty, put in by fork2/blx/switch.py), and the natbib words of lang/bib/ are then not added
    if os.path.exists(R+'lang/bib/'+l+'.sty') and 'DefineBibliographyStrings' not in N['open-logic-locale.sty'].decode('utf-8'):
        N['open-logic-locale.sty']=(N['open-logic-locale.sty'].decode('utf-8').rstrip('\n')+'\n\n'+open(R+'lang/bib/'+l+'.sty',encoding='utf-8').read().replace('\r\n','\n').strip('\n')+'\n').encode('utf-8')
    N['latexmkrc']=L.latexmkrc.encode('utf-8'); N['Makefile']=L.makefile.encode('utf-8')
    N['LICENSE.md']=zipfile.ZipFile(R+'repos/pt.zip').read('OpenLogic-pt-main/LICENSE.md')
    for p,t in L.files.items(): N[p]=t.encode('utf-8')
    import csv,io
    if 'TERMS.tsv' in B and 'TERMS.tsv' not in N:
        rows=list(csv.DictReader(io.StringIO(B['TERMS.tsv'].decode('utf-8-sig')),delimiter='\t')); o=io.StringIO(); w=csv.writer(o,delimiter='\t',lineterminator='\n'); w.writerow(['english','translation'])
        seen=set()
        for r in rows:
            k=(r['english'].strip(),r['translation'].strip())
            if k in seen or not k[0] or not k[1]: continue
            seen.add(k); w.writerow(k)
        N['TERMS.tsv']=o.getvalue().encode('utf-8')
    for n,t in L.photocredits.items(): N['photocredits/%s-credit.tex'%n]=(t.strip('\n')+'\n').encode('utf-8')
    for p,b in getattr(L,'binary',{}).items(): N[p]=b
    o=R+'min/'+l; shutil.rmtree(o,ignore_errors=True)
    if os.path.exists(R+'tb/%s.py'%l):   # the textbook Sets, Logic, Computation
        import mktb; mktb.add(l,L,N)
    # overlay/<l>/: files edited by hand after generation (merged second passes, single fixes), laid over the result, so that
    # a regeneration keeps them (the snapshot in repos/<l>.zip is the frozen archive/edition-2026-12, not the published main)
    ov=R+'overlay/'+l+'/'
    if os.path.isdir(ov):
        for d,_,fs in os.walk(ov):
            for f in fs: q=os.path.join(d,f); N[os.path.relpath(q,ov).replace('\\','/')]=open(q,'rb').read()
    for p,b in N.items(): os.makedirs(os.path.dirname(o+'/'+p),exist_ok=True); open(o+'/'+p,'wb').write(b)
    json.dump(sorted(p for p in B if p not in N),open(R+'min/'+l+'.delete.json','w',encoding='utf-8'),ensure_ascii=False,indent=0)
    ch=[p for p in N if p.startswith('content/') and N[p]!=B.get(p)]; old=[p for p in N if p.endswith('.tex') and p.startswith('content/') and re.search(rb'\\(c|C)ref(range)?\b|\\cpageref',N[p])]
    print(l,len(N),'files |',len(ch),'texts changed |',sum(p not in N for p in B),'files leave main | old reference commands left:',old,'| root:',sorted(p for p in N if '/' not in p))
if __name__=='__main__':
    for l in sys.argv[1:]: build(l)
