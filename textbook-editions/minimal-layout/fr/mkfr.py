# mkfr.py: French main = its present files + the cleaned texts and the two books of the branch textbooks/fr-bc13, one latexmkrc, INDEX.md,
# metadata, and style files that work with cleveref (master) and zref-clever (zref). Writes new/ (changed and new files) and full/ (for test builds)
import os,re,shutil,json
R='F:/olp_lang_20261220/fr/'; REL='https://github.com/KokunoYumeto/OpenLogic-fr/releases/download/v1.2.0'
def tree(d):
    o={}
    for r,_,fs in os.walk(R+d):
        for f in fs: p=os.path.join(r,f); o[os.path.relpath(p,R+d).replace('\\','/')]=open(p,'rb').read()
    return o
M,B=tree('main'),tree('books'); N=dict(M)
for p,b in B.items():
    if p in('renvois.py','REFERENCES-CONSULTEES.md','README.md') or (p.endswith('/latexmkrc')): continue
    N[p]=b
def get(p): return N[p].decode('utf-8').replace('\r\n','\n')
def put(p,t): N[p]=t.encode('utf-8')
def sub(p,a,b,n=1):
    t=get(p); assert t.count(a)==n,(p,a[:60],t.count(a)); put(p,t.replace(a,b))
# links to the branch
for p in list(N):
    if (p.startswith('textbooks/') and p.endswith(('.tex','.xmpdata'))) or p=='open-logic-debug.tex':
        t=get(p); u=t.replace('/tree/textbooks/fr-bc13/','/tree/main/').replace('/blob/textbooks/fr-bc13/','/blob/main/')
        if u!=t: put(p,u)
# title pages and revision line: the revision of this repository, as in the English files
OLD=r'''\href{https://github.com/OpenLogicProject/OpenLogic/tree/bc13d531d748077d2fe6f2047d0c74bbbeab17ba}{Texte anglais bc13d531}\\
\href{https://github.com/KokunoYumeto/OpenLogic-fr/tree/db04c1be2f57c896132470e7bfb1609785eaf769}{Base française db04c1be}\\[1ex]
'''
NEW=r'''\href{https://github.com/OpenLogicProject/OpenLogic/tree/bc13d531d748077d2fe6f2047d0c74bbbeab17ba}{Texte anglais bc13d531}\\
Révision \gitAbbrevHash{} (\gitBranch)\\
\gitAuthorDate\\[1ex]
'''
for p in('open-logic-complete.tex','open-logic-debug.tex'): sub(p,OLD,NEW)
sub('textbooks/manuel.tex',r'''\href{https://github.com/KokunoYumeto/OpenLogic-fr/tree/db04c1be2f57c896132470e7bfb1609785eaf769}{Base française db04c1be}.
''',r'''Révision française \gitAbbrevHash{} (\gitAuthorDate).
''')
# the style file for both versions
loc=get('open-logic-locale.sty'); i=loc.index('% Noms des renvois (zref-clever).'); j=loc.index(r'\renewcommand*{\ollicensetext}')
z=loc[i:j]; rest=loc[j:]; a=rest.index("% Restore this locale's"); b=rest.index(r'\renewcommand*{\olshortlicensetext}'); hook=rest[a:b].strip()+'\n'; rest=rest[:a]+rest[b:]
ml=M['open-logic-locale.sty'].decode('utf-8').replace('\r\n','\n'); c=ml.index(r'\addto\extrasfrench{%'); d=ml.index(r'\renewcommand*{\ollicensetext}'); cref=ml[c:d]
assert cref.count(r'\crefname{')==14,cref.count(r'\crefname{')
hook=hook[hook.index(r'\AddToHook'):]
z=z.replace(r'''\zcsetup{cap=false}
''',r'''\zcsetup{cap=false}
% Un intervalle du texte (\zcref[range]) reste un intervalle même s'il n'a que deux éléments (réglages de Pedro Lima, 20 déc. 2026).
\zcsetup{rangetopair=false}
% Dans les annexes, zref-clever nomme « annexe » aussi les sections. En français, « la section B.4 » reste une section,
% et un paragraphe reste un paragraphe.
\AddToHook{cmd/appendix/after}{\zcsetup{countertype={section=section,subsection=section,subsubsection=section,paragraph=paragraph,subparagraph=paragraph}}}
% Exemples, lemmes, propositions, corollaires et définitions partagent le compteur des théorèmes. Sans cette ligne,
% les listes de renvois à plusieurs chapitres sortent dans le désordre.
\zcsetup{counterresetby={ex=chapter,lem=chapter,prop=chapter,cor=chapter,defn=chapter,probd=chapter}}
''')
comp=r'''% Noms des renvois. Les textes emploient \zcref et \zcpageref. Ces lignes conviennent aux deux versions de
% sty/open-logic.sty : avec zref-clever, les noms sont déclarés ici ; avec cleveref, \zcref est transmis à cleveref.
\ifdefined\zcsetup
'''+z.replace('% Noms des renvois (zref-clever). Les types','% Les types').rstrip()+'\n% Garder ces noms pour les types que les fichiers de style déclarent sans nom.\n'+hook+r'''\else
\makeatletter
\DeclareRobustCommand*\zcref[2][]{%
  \def\olzcreftype{#1}\def\olzcrefS{S}\def\olzcrefrange{range}%
  \ifx\olzcreftype\olzcrefS \Cref{#2}%
  \else\ifx\olzcreftype\olzcrefrange \olzcrefranges#2\@nil
  \else \cref{#2}\fi\fi}
\def\olzcrefranges#1,#2\@nil{\crefrange{#1}{#2}}
\DeclareRobustCommand*\zcpageref[1]{\cpageref{#1}}
\makeatother
'''+cref.rstrip()+'\n\\fi\n'
put('open-logic-locale.sty',loc[:i]+comp+rest)
# environments: thmtools says yes and no where keytheorems says true and false
t=get('open-logic-envs.sty')
for nm,new in (('probd','numbered=true'),('axiom','numbered=false')):
    m=re.search(r'\\declaretheorem\[\n(?:(?!\]\{).*\n)*.*'+re.escape(new)+r'\]\{'+nm+r'\}\n',t); s=m.group(0); s=s[s.rindex(r'\declaretheorem['):]
    old={'probd':'numbered=yes','axiom':'unnumbered'}[nm]
    t=t.replace(s,'\\ifdefined\\zcsetup\n'+s+'\\else\n'+s.replace(new,old)+'\\fi\n')
put('open-logic-envs.sty',t)
# templates for single sections, chapters and parts: as in the English files, without the external references
for k in('chapter','part','section'):
    sub('include/open-logic-%s.tex'%k,r'''\usepackage{zref-xr}
\IfFileExists{\jobname-renvois.aux}{%
  \zexternaldocument{\jobname-renvois}[\olpath/locale/fr/open-logic-complete-fr.pdf]%
}{}

''','')
# one latexmkrc for everything
put('latexmkrc',r'''# Réglages de latexmk pour toute l'édition française : le texte intégral, les manuels et les extraits.
# Dans ce dossier, latexmk les lit seul. Dans un manuel : latexmk -r ../../latexmkrc settheory-screen
# XeLaTeX: under pdfLaTeX French punctuation is active and breaks labels that contain a colon
$pdf_mode = 5;

# Ajouter la langue au nom du PDF : settheory-screen-fr.pdf
$jobname = '%A-fr';

# Glossaire. Le fichier .glo contient les clefs de tri françaises sans accents.
add_cus_dep('glo','gls',0,'frgloss');
sub frgloss {
  my ($base)=@_;
  return system('makeindex','-s',"$base.ist",'-t',"$base.glg",'-o',"$base.gls","$base.glo");
}
''')
put('Makefile',r'''# Open Logic Project, French localization (clone it as locale/fr of an OpenLogic checkout)
# Makefile

# YOU DO NOT HAVE TO USE THIS MAKEFILE
# Just run latexmk on whichever tex file you want to compile
# The job of this makefile is to compile *everything*

# Requires latexmk https://www.ctan.org/pkg/latexmk/ and XeLaTeX.
# The file latexmkrc chooses XeLaTeX and adds -fr to the names of the PDFs.
# The index pages also require pandoc http://pandoc.org/ and ImageMagick.

.PHONY : FORCE_MAKE all everything textbooks clean clean-all

ALLTEXFILES = open-logic-debug.tex open-logic-complete.tex \
	$(shell grep 'INPUT content/.*/.*\.tex' open-logic-debug-fr.fls | uniq | sed 's/INPUT //g' )

ALLPDFFILES = $(ALLTEXFILES:.tex=-fr.pdf)

TEXTBOOKS = sets-logic-computation incompleteness-computability boxes-and-diamonds set-theory intermediate-logic what-if sequents-proofs-types

all: open-logic-debug-fr.pdf open-logic-complete-fr.pdf index.html

everything: $(ALLPDFFILES) index.html

textbooks: FORCE_MAKE
	for text in $(TEXTBOOKS) ; do \
		$(MAKE) -C textbooks/$$text all ;\
	done

%-fr.pdf : %.tex FORCE_MAKE
	latexmk -r latexmkrc -cd $<

clean:
	latexmk -r latexmkrc -cd -c $(ALLTEXFILES)

clean-all:
	latexmk -r latexmkrc -cd -C $(ALLTEXFILES)

index.html: FORCE_MAKE
	cp INDEX.md index-fr.md
	echo "<h2>Parties, chapitres, sections</h2>" >> index-fr.md
	../../misc/htmltoc content content | sed -e "1d" -e 's/\.pdf>/-fr.pdf>/g' >> index-fr.md
	echo "<p>Révision Git <code>" >> index-fr.md
	grep shash .git/gitHeadInfo.gin |sed 's/[^{]*{\([^}]*\)},/\1/' >>index-fr.md
	grep authsdate .git/gitHeadInfo.gin |sed 's/[^{]*{\([^}]*\)},/(\1)/' >> index-fr.md
	echo "</code></p>" >> index-fr.md
	pandoc index-fr.md --template ../../misc/index-template.html -o index.html
''')
for d,f,title in(('set-theory','settheory','Théorie des ensembles'),('sets-logic-computation','slc','Ensembles, logique et calcul')):
    put('textbooks/%s/Makefile'%d,r'''# @T@
# Makefile

# YOU DO NOT HAVE TO USE THIS MAKEFILE
# Just run latexmk -r ../../latexmkrc on whichever tex file you want to compile

.PHONY: FORCE_MAKE all print clean

all: @F@-screen-fr.pdf @F@-print-fr.pdf @F@-print-cover-fr.pdf index.html

print: @F@-print-fr.pdf @F@-print-cover-fr.pdf

# the cover reads the number of pages of the print version
@F@-print-cover-fr.pdf: @F@-print-fr.pdf

%-fr.pdf: %.tex FORCE_MAKE
	latexmk -r ../../latexmkrc $<

index.html: README.md ../../../../misc/index-template.html @F@-screen-fr.pdf
	convert @F@-screen-fr.pdf[0] @F@.png
	pandoc --template ../../../../misc/index-template.html -f markdown -t html -o index.html README.md

clean:
	latexmk -r ../../latexmkrc -c @F@-screen.tex @F@-print.tex @F@-print-cover.tex
'''.replace('@T@',title).replace('@F@',f))
    put('textbooks/%s/README.md'%d,open(R+'texts/%s_README.md'%f,encoding='utf-8').read().replace('{{R}}',REL))
for p in('README.md','INDEX.md'): put(p,open(R+'texts/'+p,encoding='utf-8').read().replace('{{R}}',REL))
# what belongs to the older reader (PDF and EPUB of version 1.1.0) leaves main; it stays in the tag v1.1.0 and on the branch archive/lecteur-v1.1
OLDP=('tools/','upstream/','reader/','content/supplements/'); OLDF=('reader.tex','reader-full.tex','reader-cumulative.tex','reader-partial-references.tex','REBUILD-PDF-EPUB.md')
for p in [p for p in N if p.startswith(OLDP) or p in OLDF]: del N[p]
mt=[l.rstrip('\n').split('\t')[0] for l in open(R+'../fr_main.tsv',encoding='utf-8')]
json.dump(sorted(p for p in mt if p.startswith(OLDP) or p in OLDF),open(R+'delete.json','w',encoding='utf-8'),ensure_ascii=False,indent=0)
gi=get('.gitignore').rstrip('\n').split('\n')
for x in ('*.glo','*.gls','*.glg','*.ist','*.lof','*.lot','*.xmpi','*.bcf','/textbooks/*/*.pdf','/textbooks/*/settheory*.png','/textbooks/*/slc*.png','index.html','index-fr.md'):
    if x not in gi: gi.append(x)
put('.gitignore','\n'.join(gi)+'\n')
cf=get('CITATION.cff')
put('CITATION.cff','''cff-version: 1.2.0
message: "Pour citer un manuel, indiquez son auteur et le titre du volume."
title: "OpenLogic, édition française : texte intégral, Théorie des ensembles, Ensembles, logique et calcul"
type: dataset
authors:
  - name: "Open Logic Project"
  - family-names: Button
    given-names: Tim
  - family-names: Zach
    given-names: Richard
version: "1.2.0"
abstract: >-
  Édition française de l’Open Logic Text, avec deux manuels : Théorie des
  ensembles, par Tim Button, et Ensembles, logique et calcul, par Richard
  Zach. Traduction, révision et composition par IA. Collection
  KokunoYumeto. Texte sous CC BY 4.0, portraits de Matthew Leadbeater sous
  CC BY-NC 4.0, photographies sous conditions distinctes pour
  l’enseignement à des fins non commerciales.
url: "https://github.com/KokunoYumeto/OpenLogic-fr"
license: CC-BY-4.0
references:
  - type: dataset
    authors:
      - name: "Open Logic Project"
    title: "Open Logic Text"
    url: "https://github.com/OpenLogicProject/OpenLogic/tree/bc13d531d748077d2fe6f2047d0c74bbbeab17ba"
''')
ch={p:b for p,b in N.items() if M.get(p)!=b}
for d,X in(('new',ch),('full',{p:b for p,b in N.items() if p.startswith(('content/','include/','bib/','photocredits/','textbooks/')) or '/' not in p})):
    shutil.rmtree(R+d,ignore_errors=True)
    for p,b in X.items(): os.makedirs(os.path.dirname(R+d+'/'+p),exist_ok=True); open(R+d+'/'+p,'wb').write(b)
left=[p for p,b in N.items() if p.startswith(('content/','textbooks/','include/')) or '/' not in p for _ in [0] if b'fr-bc13' in b or b'db04c1be' in b]
old=[p for p,b in N.items() if p.startswith(('content/','textbooks/')) and p.endswith('.tex') and re.search(rb'\\[cC]ref(range)?\b|\\cpageref',b)]
print(len(N),'files in main afterwards;',len(ch),'changed or new; old links left:',left,'; old reference commands left:',old)
print(sorted(p for p in ch if not p.startswith('content/')))
