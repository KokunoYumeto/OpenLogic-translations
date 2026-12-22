r"""mkloc4.py [--content] <bn|gu|jv|mr> ... : Codex's four editions in Richard Zach's localization layout, on his master 0c87d6b9.
A variant of mkloc.py: Richard's files are read from src0c87 (mkloc.py reads a slightly different archive), the edition from gemini_codex4/<l>
(the present main), and open-logic-locale.sty gets the zref-clever names only, because sty/open-logic.sty at 0c87d6b9 loads zref-clever.
--content: only the texts, into fork2/work/<l>/content (the copy in which the readers put back Richard's text).
Without it: min/<l>/ (whole repository); the texts come from fork2/work/<l>/content if that exists, else from the edition.
Fork 2, Claude Opus 5.6 at effort max, 21 Dec 2026"""
import sys,os,re,shutil,json
sys.path.insert(0,'F:/olp_lang_20261220'); sys.path.insert(0,'F:/olp_lang_20261220/fork2')
import mkloc as M, edits4
from convert import refs
R='F:/olp_lang_20261220/'; S=R+'src0c87/OpenLogicProject-OpenLogic-0c87d6b/'; W=R+'fork2/work/'
def up(p):
    q=S+p
    if not os.path.isfile(q): raise KeyError(p)
    return open(q,encoding='utf-8-sig').read().replace('\r\n','\n')
M.up=up
SKIPDIR={'.git','.github'}
def base(l):
    r=R+'gemini_codex4/'+l; o={}
    for d,ds,fs in os.walk(r):
        ds[:]=[x for x in ds if x not in SKIPDIR]
        for f in fs: q=os.path.join(d,f); o[os.path.relpath(q,r).replace('\\','/')]=open(q,'rb').read()
    return o
def content(l,p,t):
    t=t.replace('\r\n','\n'); t=refs(t,l,p); t=re.sub(r'(\\ol(?:part|chapter))\[%s\]'%re.escape(l),r'\1',t)
    t=M.tidy(p,t); t=edits4.text(l,p,t); t=M.floats(p,t); return M.struct(l,p,t)
def work(l):
    B=base(l); n=c=0
    for p,b in B.items():
        if not(p.startswith('content/') and p.endswith('.tex')): continue
        a=b.decode('utf-8-sig').replace('\r\n','\n'); t=content(l,p,a); q=W+l+'/'+p; os.makedirs(os.path.dirname(q),exist_ok=True)
        open(q,'w',encoding='utf-8',newline='\n').write(t); n+=1
        if t!=a: c+=1; print('   changed',p)
    print(l,n,'texts,',c,'changed')
def drivers4(L,l):
    """Richard's include files and drivers at 0c87d6b9 with the localization lines on, the language set, its fonts and its title words"""
    o={}; one=M.sub1
    def lang(t): return one(one(t,r'% \newcommand*{\ollangid}{<langid>}'+'\n',r'\newcommand*{\ollangid}{%s}'%l+'\n'),r'% \newcommand*{\ollanguage}{<language>}'+'\n',r'\newcommand*{\ollanguage}{%s}'%L.babel+'\n')
    def path(t):
        """comment his \\olpath out, uncomment the one for localizations"""
        a=re.search(r'\n(\\newcommand\*?\{\\olpath\}\{([./]*)\}\n)',t); q=a.group(2); t=one(t,a.group(0),'\n% '+a.group(1))
        w='../..' if q=='.' else q+'/../..'; b=re.findall(r'\n% (\\newcommand\*?\{\\olpath\}\{'+re.escape(w)+r'\}\n)',t); assert len(b)==1,(q,b)
        return one(t,'\n% '+b[0],'\n'+b[0])
    for k in('section','chapter','part'):
        p='include/open-logic-%s.tex'%k; t=lang(path(up(p))); s='\\input{\\olpath/sty/open-logic.sty}\n'; o[p]=one(t,s,L.fonts_short+s)
    import mktb
    fit=mktb.fitcomplete(l,L,4 if 'open-logic-fonts.tex' in L.files else 1)
    for f,w in(('open-logic-complete.tex',L.title_complete),('open-logic-debug.tex',L.title_debug)):
        t=lang(path(up(f)))
        if f=='open-logic-complete.tex':
            t=one(t,'\\usepackage{mathpazo}\n\\usepackage{helvet}\n\\usepackage{courier}\n',L.fonts_main); t=one(t,'\nComplete Build\n','\n'+w+'\n')
        else:
            t=one(t,'\\usepackage{gitinfo2}\n',L.fonts_short+'\n\\usepackage{gitinfo2}\n'); t=one(t,'\nDebug Build\n','\n'+w+'\n')
        t=one(t,r'\quad (\ollanguage~/ \ollangid)',L.title_lang); t=one(t,r'Revision~\gitDescribe{} (\gitBranch)\\',L.title_rev)
        o[f]=one(t,'\\begin{document}\n',fit+'\n\\begin{document}\n')
    return o
def terms_tsv(b):
    import csv,io
    rows=csv.DictReader(io.StringIO(b.decode('utf-8-sig')),delimiter='\t'); o=io.StringIO(); w=csv.writer(o,delimiter='\t',lineterminator='\n'); w.writerow(['english','translation']); seen=set()
    for r in rows:
        k=(r['english'].strip(),r['translation'].strip())
        if k in seen or not k[0] or not k[1]: continue
        seen.add(k); w.writerow(k)
    return o.getvalue().encode('utf-8')
def build(l):
    import zipfile,importlib
    L=importlib.import_module('lang.'+l); B=base(l); N={}
    N['open-logic-config.sty']=L.config(B['open-logic-config.sty'].decode('utf-8-sig').replace('\r\n','\n'))
    # the fitting that the finished localizations have at the end of their configuration (tb7/gen/config_fit.py), and :=, which Palatino lacks
    f=lambda n: open(R+'fork2/'+n,encoding='utf-8').read()
    N['open-logic-config.sty']=N['open-logic-config.sty'].rstrip('\n')+'\n\n'+(f('coloneq.tex') if 'open-logic-fonts.tex' in L.files else '')+f('locfit.tex')
    d=W+l+'/content'; assert os.path.isdir(d)
    for r,_,fs in os.walk(d):
        for f in fs:
            if f.endswith('.tex'): q=os.path.join(r,f); N['content/'+os.path.relpath(q,d).replace('\\','/')]=open(q,encoding='utf-8').read()
    want={p for p in B if p.startswith('content/') and p.endswith('.tex')}; have={p for p in N if p.startswith('content/')}; assert want==have,(sorted(want^have)[:5])
    en={'content/'+os.path.relpath(os.path.join(r,f),S+'content').replace('\\','/') for r,_,fs in os.walk(S+'content') for f in fs if f.endswith('.tex')}; assert en==have,('against his content',sorted(en^have)[:8])
    N.update(drivers4(L,l)); N['open-logic-complete-config.sty']=up('open-logic-complete-config.sty')
    N['open-logic-locale.sty']=L.locale(); N['latexmkrc']=L.latexmkrc; N['Makefile']=L.makefile; N.update(L.files)
    for n,t in L.photocredits.items(): N['photocredits/%s-credit.tex'%n]=t.strip('\n')+'\n'
    N={p:t.encode('utf-8') for p,t in N.items()}
    N['LICENSE.md']=zipfile.ZipFile(R+'repos/pt.zip').read('OpenLogic-pt-main/LICENSE.md'); N['TERMS.tsv']=terms_tsv(B['TERMS.tsv'])
    if os.path.exists(W+l+'/TERMS.tsv'): N['TERMS.tsv']=open(W+l+'/TERMS.tsv','rb').read()   # made by terms_sync.py: the words the edition uses now
    for p,b in B.items():
        if p.startswith('fonts/') and L.keep_fonts(p):
            if p.endswith('.md'): b=b.replace(b'open-logic-layout-preamble.tex',b'open-logic-fonts.tex')
            N[p]=b
    ov=R+'overlay/'+l+'/'
    if os.path.isdir(ov):
        for r,_,fs in os.walk(ov):
            for f in fs: q=os.path.join(r,f); N[os.path.relpath(q,ov).replace('\\','/')]=open(q,'rb').read()
    # the textbooks are generated into min/<l>/textbooks by make_textbooks4.py: they are kept here
    o=R+'min/'+l; keep={}
    if os.path.isdir(o):
        for x in os.listdir(o):
            if x=='textbooks': continue
            y=o+'/'+x; shutil.rmtree(y) if os.path.isdir(y) else os.remove(y)
    for p,b in N.items(): os.makedirs(os.path.dirname(o+'/'+p),exist_ok=True); open(o+'/'+p,'wb').write(b)
    tb={os.path.relpath(os.path.join(r,f),o).replace('\\','/') for r,_,fs in os.walk(o+'/textbooks') for f in fs}
    json.dump(sorted(p for p in B if p not in N and p not in tb),open(R+'min/'+l+'.delete.json','w',encoding='utf-8'),ensure_ascii=False,indent=0)
    bad=[p for p in N if p.endswith('.tex') and p.startswith('content/') and re.search(rb'\\(c|C)ref(range)?\b|\\cpageref',N[p])]
    print(l,len(N),'files |',len(tb),'textbook files |',sum(p not in N and p not in tb for p in B),'files leave main | old reference commands left:',bad,'| root:',sorted(p for p in N if '/' not in p))
if __name__=='__main__':
    a=sys.argv[1:]
    if a and a[0]=='--content':
        for l in a[1:]:
            assert not os.path.isdir(W+l),'work/%s exists already'%l
            work(l)
    else:
        for l in a: build(l)
