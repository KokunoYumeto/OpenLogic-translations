# shared pieces of the four editions made by OpenAI Codex (bn, gu, jv, mr) in Richard Zach's localization layout, on his master
# 0c87d6b9. They add to lang/common.py. sty/open-logic.sty at 0c87d6b9 loads zref-clever, so these editions carry only its names.
# Fork 2, Claude Opus 5.6 at effort max, 21 Dec 2026
import os,re
from lang.common import *
R='F:/olp_lang_20261220/'
def ed(l,p):
    """a file of the edition as it stands on main (gemini_codex4/<l>)"""
    return open(R+'gemini_codex4/%s/%s'%(l,p),encoding='utf-8-sig').read().replace('\r\n','\n')
# term keys of the former term files that no text uses and that his open-logic-config.sty does not have
UNUSED={'main','propositional','sentences'}
def key(x): return re.match(r'\\\w+(?:\{(?:a|A)\})?\{([^}]*)\}',x).group(1)
def settok(k,s,p,S=None,P=None): return r'\settexttoken{%s}{%s}{%s}[%s][%s]'%(k,s,p,S or s,P or p)
def art(k,a='',A=''): return r'\definetoken{a}{%s}{%s}\definetoken{A}{%s}{%s}'%(k,a,k,A)
def used(lines): return [x for x in lines if key(x) not in UNUSED]
# as NOARTICLE of lang/common.py, for the two languages in which !!{derive}d, !!{prove}d and !!{lambda define}d have a form of their own
NOARTICLE_D=r"""\makeatletter
\RenewDocumentCommand \@printtoken { t^ ta m !ts !td } {%
  \IfBooleanTF {#5}%
    {\IfBooleanTF {#1}{\printtoken{D}{#3}}{\printtoken{d}{#3}}}%
    {\IfBooleanTF {#1}%
      {\IfBooleanTF {#2}%
        {\ifcsstring{TOK@A@#3}{}%
          {\IfBooleanTF {#4}{\printtoken{P}{#3}}{\printtoken{S}{#3}}}%
          {\Article{#3}~\IfBooleanTF {#4}{\printtoken{p}{#3}}{\printtoken{s}{#3}}}}%
        {\IfBooleanTF {#4}{\printtoken{P}{#3}}{\printtoken{S}{#3}}}}%
      {\IfBooleanTF {#2}%
        {\ifcsstring{TOK@a@#3}{}{}{\article{#3}~}}%
        {}%
       \IfBooleanTF {#4}{\printtoken{p}{#3}}{\printtoken{s}{#3}}}}%
}
\makeatother
"""
def start(word):
    """the label of the arrow into the first state of a state diagram (tikz library automata)"""
    return '\\AtBeginDocument{\\tikzset{initial text/.try=%s}}\n'%word
ENGLISH4='''*In English:* this repository has the layout of an OpenLogic localization. Clone it as `locale/%s` of an OpenLogic checkout and run `latexmk` (%s) as above, on the complete text or on any section, chapter or part. Corrections are welcome as pull requests to the files in `content/`, or as remarks on a term (“X should be translated as Y”) in an issue.'''
def hb_fonts(babel,script,reg,bold,com=''):
    """fonts for a script that LuaLaTeX shapes with HarfBuzz"""
    o='[Path=\\olfontpath,Script=%s,Renderer=HarfBuzz,\n    BoldFont=%s,\n    ItalicFont=%s,ItalicFeatures={FakeSlant=.15},\n    BoldItalicFont=%s,BoldItalicFeatures={FakeSlant=.15}]{%s}\n'%(script,bold,reg,bold,reg)
    return com+r'''\PassOptionsToPackage{provide=*}{babel}
\usepackage[no-math]{fontspec}
\setmainfont{TeX Gyre Pagella}
\setsansfont{TeX Gyre Heros}
\setmonofont{TeX Gyre Cursor}
% The whole path, because luaotfload keeps the path of a font in its cache and
% chapters are compiled in other folders
\edef\olfontpath{\directlua{tex.sprint((lfs.currentdir():gsub("\string\\","/")))}/\olpath/locale/\ollangid/fonts/}
\AddToHook{package/babel/after}{%
  \babelprovide[import,onchar=ids fonts]{english}
  \babelfont[english]{rm}{TeX Gyre Pagella}
  \babelfont[english]{sf}{TeX Gyre Heros}
  \babelfont[english]{tt}{TeX Gyre Cursor}
  \babelprovide[import,onchar=ids fonts]{'''+babel+'}\n'+''.join('  \\babelfont[%s]{%s}%s'%(babel,f,o) for f in('rm','sf','tt'))+'''}
'''
def names(l,words={},edits=()):
    """the names for \\zcref and \\zcpageref: the words of the edition (fork2/z_<l>.txt, from its open-logic-locale.sty), in the form
    of the other ten localizations; words: {type:(singular,plural)} where the edition has another word than its texts and headings"""
    t=open(R+'fork2/z_%s.txt'%l,encoding='utf-8').read(); i=t.index('\\zcLanguageSetup{'); k=t.index('{',i+len('\\zcLanguageSetup{')); n=0
    for j in range(k,len(t)):
        n+={'{':1,'}':-1}.get(t[j],0)
        if n==0: break
    z=t[:j+1]+'\n'; babel=re.search(r'\\zcsetup\{cap=false,lang=(\w+)\}\n',z).group(1)
    for ty,(sg,pl) in words.items():
        a=z.index('type=%s,'%ty); b=z.find('type=',a+5); b=len(z) if b<0 else b; s=z[a:b]
        for f,w in(('name-sg',sg),('name-pl',pl),('Name-sg',sg),('Name-pl',pl)): s,c=re.subn(r'(?m)^(\s*%s=)\{[^}]*\}'%f,lambda m:m.group(1)+'{%s}'%w,s); assert c==1,(l,ty,f)
        z=z[:a]+s+z[b:]
    for a,b in edits: assert a in z,(l,a); z=z.replace(a,b)
    z=z.replace('\\zcsetup{cap=false,lang=%s}\n'%babel,"\\zcsetup{cap=false,lang=%s}\n%% A range in the text (\\zcref[range]) stays a range when it has only two members (Pedro Lima's settings, 20 Dec 2026).\n\\zcsetup{rangetopair=false}\n"%babel)
    assert z.count('rangetopair=false')==1
    return r"""% Names for cross-references. The texts use \zcref and \zcpageref.
% Examples, lemmas, propositions, corollaries and definitions share the theorem
% counter, and exercises restart in every chapter. Without this line, lists of
% references to several chapters come out in the wrong order.
\zcsetup{counterresetby={ex=chapter,lem=chapter,prop=chapter,cor=chapter,defn=chapter,probd=chapter}}
% In an appendix, a section keeps the name of a section, and a paragraph that of a paragraph.
\AddToHook{cmd/appendix/after}{\zcsetup{countertype={section=section,subsection=section,subsubsection=section,paragraph=paragraph,subparagraph=paragraph}}}
"""+z+r"""% keep the names declared here for the types that the style files set up without a name
\AddToHook{begindocument/end}[olp-locale-reference-names]{%
 \zcRefTypeSetup{equation}{name-sg,name-pl,Name-sg,Name-pl}%
 \zcRefTypeSetup{axiom}{name-sg,name-pl,Name-sg,Name-pl}%
 \zcRefTypeSetup{case}{name-sg,name-pl,Name-sg,Name-pl}%
 \zcRefTypeSetup{conv}{name-sg,name-pl,Name-sg,Name-pl}%
 \zcRefTypeSetup{note}{name-sg,name-pl,Name-sg,Name-pl}%
}
"""
CAPS=('photocredits','history','reading','appendix','appendices','','theorem','example','definition','lemma','proposition','corollary','problem','problems','remark','axiom','note','case','convention','','OLP','OLT','OLTlink','license','instigator','editorialboard','contributors')
def captions(babel,c,more):
    """the fixed texts in the order of Richard's open-logic-locale.sty, then those that babel's own files lack or word otherwise"""
    c=dict(c); c.setdefault('OLTlink','https://github.com/OpenLogicProject/OpenLogic'); o=[]
    for k in CAPS: o.append('\\setlocalecaption{%s}{%s}{%s}'%(babel,k,c.pop(k)) if k else '')
    assert not c,c
    return '\n'.join(o)+'\n\n'+'\n'.join('\\setlocalecaption{%s}{%s}{%s}'%(babel,k,v) for k,v in more)+'\n'
def bookline(label,title,repo,i,by,screen,prt,cover,end):
    """the line of README.md with the textbook Sets, Logic, Computation (tb7/gen/repo_lists2.py adds the other six after it)"""
    u=lambda k:'https://github.com/KokunoYumeto/%s/releases/latest/download/slc-%s-%s.pdf'%(repo,k,i)
    return '**%s** _[%s](textbooks/sets-logic-computation)_, %s: [%s](%s), [%s](%s), [%s](%s)%s'%(label,title,by,screen,u('screen'),prt,u('print'),cover,u('print-cover'),end)
def index(l,repo,i,o):
    """INDEX.md: his headings, the two PDFs of the complete text, the textbook Sets, Logic, Computation, the metadata at the end"""
    d='textbooks/sets-logic-computation'
    return '''# %(h1)s

%(site)s

%(others)s

## %(complete)s

%(completetext)s

- [Open Logic Text, %(c)s](open-logic-complete-%(i)s.pdf): %(cd)s
- [Open Logic Text, %(g)s](open-logic-debug-%(i)s.pdf): %(gd)s

## %(books)s

### [*%(title)s (Sets, Logic, Computation)*](%(d)s/)

[![](%(d)s/slc.png)](%(d)s/)%(intro)s

- [%(screen)s](%(d)s/slc-screen-%(i)s.pdf)
- [%(print)s](%(d)s/slc-print-%(i)s.pdf)
- [GitHub](https://github.com/KokunoYumeto/%(repo)s/tree/main/%(d)s): `%(d)s`

%(ai)s

---
title: '%(h1)s'
lang: %(i)s
author:
- Open Logic Project
description: |
  %(desc)s
---
'''%dict(o,d=d,i=i,repo=repo)
def credits(l):
    """the photo credits: the working copies in fork2/work/<l>/photocredits, with Richard's file names"""
    d=R+'fork2/work/%s/photocredits/'%l
    return {f[:-len('-credit.tex')]:open(d+f,encoding='utf-8-sig').read().replace('\r\n','\n') for f in sorted(os.listdir(d)) if f.endswith('-credit.tex')}
SRC=lambda repo:'https://github.com/KokunoYumeto/'+repo
BOOKS7='sets-logic-computation incompleteness-computability boxes-and-diamonds set-theory intermediate-logic what-if sequents-proofs-types'
def slc_intro(l,default):
    """the first paragraph of the translated README of Sets, Logic, Computation, for INDEX.md (as tb7/gen/repo_lists2.py does for the other six)"""
    p=R+'fork2/slc/%s/README.md'%l
    if not os.path.isfile(p): return default
    for x in open(p,encoding='utf-8-sig').read().replace('\r\n','\n').split('\n\n'):
        x=x.strip()
        if x and not x.startswith(('#','[','!','-','<')): return x
    raise SystemExit('no paragraph in '+p)
def accents(t,com):
    """open-logic-fonts.tex with fork2/accents_tu.tex at its end: in Bengali and Gujarati script HarfBuzz takes a ready-made letter such as ö apart and the
    accent stands beside the letter; written as letter + accent it is put together correctly"""
    return t if 'olp@accent' in t else t.rstrip('\n')+'\n'+com+open(R+'fork2/accents_tu.tex',encoding='utf-8').read()
