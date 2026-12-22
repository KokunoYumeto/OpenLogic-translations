import re
from lang.common import *
babel='telugu'; REPO='OpenLogic-te-Telu-IN'
fonts_main='\\usepackage{mathpazo}\n'+FONTIN; fonts_short=FONTIN
title_complete='పూర్తి పాఠం'; title_debug='డీబగ్ సంచిక'
title_lang=r'\quad (తెలుగు~/ \ollangid)'; title_rev='కృత్రిమ మేధ అనువాదం (KokunoYumeto సంకలనం)\\\\\n'+r'సవరణ\gitRel: \gitAbbrevHash{} (\gitBranch)\\'
def keep_fonts(p): return p.startswith('fonts/olp-telugu-serif-v1.1.0/') or p=='fonts/OFL.txt'
NEW={'height':('ఎత్తు','ఎత్తులు'),'introduction':('ప్రవేశ','ప్రవేశాలు'),'elimination':('తొలగింపు','తొలగింపులు'),'prove':('నిరూపించడం','నిరూపించడం'),'proving':('నిరూపించడం','నిరూపించడం'),'provable':('నిరూపణీయ','నిరూపణీయ'),'hp':('ఎత్తు-సంరక్షక','ఎత్తు-సంరక్షక'),'depth':('లోతు','లోతులు'),'colorC':('ఎరుపు','ఎరుపు'),'colorD':('నీలం','నీలం'),'colorE':('ఆకుపచ్చ','ఆకుపచ్చ')}
T={}
def table(t):
    if not T:
        for a,b,w in re.findall(r'\\definetoken\{([sp])\}\{([^}]*)\}\{([^}]*)\}',t): T.setdefault(b,{})[a]=w
        for k,(a,b) in NEW.items(): T[k]={'s':a,'p':b}
    return T
def args(t,i):
    out=[]; j=i+8
    for _ in (0,1):
        while t[j] in ' \n\t%':
            if t[j]=='%': j=t.index('\n',j)
            j+=1
        assert t[j]=='{'; d=0; k=j
        while True:
            if t[k]=='\\': k+=2; continue
            if t[k]=='{': d+=1
            if t[k]=='}': d-=1
            k+=1
            if d==0: break
        out.append(t[j+1:k-1]); j=k
    return out[0],out[1],j
def text(p,t):
    # \tetoken{word}{!!{term}}: the term itself where the word is its basic form, the word otherwise
    i=0
    while True:
        i=t.find('\\tetoken',i)
        if i<0: break
        x,y,j=args(t,i); w=re.sub(r'\s+',' ',x).strip(); m=re.match(r'^!!\^?a?\{([^}]*)\}s?$',re.sub(r'\s+',' ',y).strip()); r=x
        if m and m.group(1) in T:
            k=m.group(1); f=T[k]
            if w==f['s']: r='!!{%s}'%k
            elif w==f['p']: r='!!{%s}s'%k
            elif w=='ఒక '+f['s']: r='!!a{%s}'%k
            if r!=x and re.match(r'[A-Za-z]',t[j:j+1]): r=x
        t=t[:i]+r+t[j:]; i+=len(r)
    return t.replace('\\MPని','\\MP{}ని')
def config(t):
    F=table(t); o=[]
    for k,f in F.items(): o.append('\\settexttoken{%s}{%s}{%s}[%s][%s]\n\\definetoken{a}{%s}{ఒక}\\definetoken{A}{%s}{ఒక}'%(k,f['s'],f['p'],f['s'],f['p'],k,k))
    return r'''% తెలుగు అనువాదంలోని పారిభాషిక పదాలు. ఈ ఫైలు ప్రాజెక్టు యొక్క
% open-logic-config.sty తరువాత చదవబడుతుంది; మారేవి మాత్రమే ఇందులో ఉన్నాయి.
'''+'\n'.join(o)+'\n'+r'''
% నియమాలలోను, సందర్భాల వారీ నిరూపణలలోను వచ్చే పదాలు
\RenewDocumentCommand{\TAss}{}{పరికల్పన}
'''+indcase('పరమాణువు','సమస్య.')+r'''
% సమితుల క్రమానుగత వ్యవస్థలోని దశల గురించిన సూత్రాలు
'''+stages(helpers('te'))+r'''
% పేజీ శీర్షికలలో తర్కాల పేర్లు మారవు (G2i, G2I కాదు)
'''+NOCASE+r'''
% అక్షరకూర్పు: పంక్తులలో కొంత వెసులుబాటు
\setlength{\emergencystretch}{3em}
'''
def locale(t,names):
    cap='\n'.join(x for x in t.split('\n') if x.startswith(r'\setlocalecaption'))+'\n'
    return '% తెలుగు అనువాదంలోని స్థిర పాఠాలు\n\n'+cap+ensure(babel)+'\n'+names+r'''
% అనుమతి, అట్ట మరియు ముందు పేజీల పాఠాలు
\renewcommand*{\ollicensetext}[3]
  {\textit{#1}, రచన: #2. అనుమతి: #3.}
\renewcommand*{\olshortlicensetext}[1]
  {\textit{\href{\OLTlinkname}{\jobname}}, #1 /
  \href{http://creativecommons.org/licenses/by/4.0/}{CC--BY}.}
\renewcommand*{\oluselicensetext}
  {ఈ రచనకు ఆధారం \href{http://openlogicproject.org/}{\OLPname} రూపొందించిన
  \textit{\href{\OLTlinkname}{\OLTname}}; దానిని
  \href{http://creativecommons.org/licenses/by/4.0/}{\licensename} కింద
  ఉపయోగించాము.}
\renewcommand*{\olshortuselicensetext}[2]
  {\textit{#1}, #2; ఆధారం:
  \href{http://openlogicproject.org/}{OLP} /
  \href{http://creativecommons.org/licenses/by/4.0/}{CC--BY}.}
\renewcommand*{\olremixedby}{పునర్వ్యవస్థీకరణ: \OLPauthor}
\renewcommand*{\olcolophon}{\LaTeX{}తో కూర్చబడింది.}
\renewcommand*{\olbookrevision}
  {\emph{\OLPbooktitle} యొక్క ఈ రూపం తెలుగు అనువాదపు
  \gitAbbrevHash{} (\gitAuthorDate) సవరణ నుండి తయారైంది. ఉచిత
  డౌన్‌లోడ్:\\[.5ex]
  \url{\OLPsourcelink}}
\renewcommand*{\olacknowledgements}
  {\mbox{ఓపెన్} లాజిక్ ప్రాజెక్ట్, కాల్గరీ విశ్వవిద్యాలయపు
  \href{https://taylorinstitute.ucalgary.ca/}{టేలర్ బోధన, అభ్యసన సంస్థ}
  మరియు ఆల్బర్టా ప్రభుత్వ పెట్టుబడితో సాధ్యమైన ఆల్బర్టా బహిరంగ విద్యా
  వనరుల (ABOER) కార్యక్రమం అందించిన ఉదారమైన తోడ్పాటుకు కృతజ్ఞతలు
  తెలియజేయాలనుకుంటోంది.}
\renewcommand*{\olillustrations}
  {ముఖచిత్రాలు \href{http://mattleadbeater.com}{మాథ్యూ లీడ్‌బీటర్}
  గీసినవి; అవి
  \href{https://creativecommons.org/licenses/by-nc/4.0/}{క్రియేటివ్ కామన్స్
  అట్రిబ్యూషన్-నాన్‌కమర్షియల్ 4.0 అంతర్జాతీయ అనుమతి} కింద
  ఉపయోగించబడ్డాయి.}
'''
def italics(t):
    return t.replace('ItalicFont=OLPTeluguSerif-Regular.ttf,ItalicFeatures={FakeSlant=.15}','ItalicFont=OLPTeluguSerif-Italic.ttf').replace('BoldItalicFont=OLPTeluguSerif-Bold.ttf,BoldItalicFeatures={FakeSlant=.15}','BoldItalicFont=OLPTeluguSerif-BoldItalic.ttf')
latexmkrc=latexmkrc(5,'te','పూర్తి పాఠం, పాఠ్యపుస్తకాలు, భాగాలకు latexmk అమరికలు','PDF పేరుకు భాషను చేర్చండి: open-logic-complete-te.pdf','పాఠ్యపుస్తకాల పదకోశం')
makefile=makefile('te','Telugu',5,'భాగాలు, అధ్యాయాలు, విభాగాలు','Git సవరణ')
files={'.gitignore':GITIGNORE,'open-logic-fonts.tex':italics(indic_fonts(babel,'Telugu','OLPTeluguSerif-Regular.ttf','OLPTeluguSerif-Bold.ttf','olp-telugu-serif-v1.1.0/','% తెలుగు పాఠపు ఫాంట్లు (XeLaTeX). fonts/olp-telugu-serif-v1.1.0/DERIVATION_AND_LICENSE.md చూడండి.\n')),'README.md':'''# Open Logic Text: తెలుగు అనువాదం

ఇది [Open Logic Text](https://openlogicproject.org/)కు తెలుగు అనువాదం. మూలగ్రంథం స్వేచ్ఛగా ఉపయోగించగల, భాగాలుగా విడదీయగల తర్కశాస్త్ర గ్రంథం; ఆకారిక తర్కంలో ప్రాథమిక కోర్సు చదివిన విద్యార్థుల కోసం వ్రాయబడింది. విషయాలు: సమితులు, సంబంధాలు, ప్రమేయాలు; ప్రతిజ్ఞావాక్య తర్కం, ప్రథమ-క్రమ తర్కం; నమూనా సిద్ధాంతం; గణనీయత; ట్యూరింగ్ యంత్రాలు; అసంపూర్ణత; ద్వితీయ-క్రమ తర్కం; లాంబ్డా కలనం; బహుమూల్య, మోడల్, అంతఃప్రజ్ఞావాద తర్కాలు, ప్రతివాస్తవాలు; నిరూపణ సిద్ధాంతం; సమితి సిద్ధాంతం; నిరూపణ పద్ధతులు, తర్కశాస్త్ర చరిత్ర.

**[పూర్తి పాఠాన్ని డౌన్‌లోడ్ చేయండి (PDF)](%s)**

## సంకలనం

ఈ రిపోజిటరీ OpenLogic స్థానికీకరణల అమరికను అనుసరిస్తుంది ([LOCALIZATION.md](https://github.com/OpenLogicProject/OpenLogic/blob/master/locale/LOCALIZATION.md)): దీనిని OpenLogic రిపోజిటరీలో `locale/te`గా క్లోన్ చేయండి. XeLaTeX, latexmk ఉన్న తాజా TeX పంపిణీ కావాలి. `latexmkrc` ఫైలు XeLaTeXను ఎంచుకొని PDF పేర్లకు `-te` చేరుస్తుంది. తెలుగు ఫాంట్లు `fonts/`లో ఉన్నాయి.

```sh
%s
```

చివరి రెండు పంక్తులు ఒక అధ్యాయాన్ని సంకలనం చేస్తాయి. విభాగాన్ని లేదా భాగాన్ని కూడా అదే విధంగా సంకలనం చేయవచ్చు.

%s

## సవరణలు

పాఠపు సవరణలను `content/`లోని ఫైళ్లపై *pull request*గా పంపండి. ఒక పదాన్ని వేరుగా అనువదించాలని అనిపిస్తే *issue* తెరవండి: “Xను Yగా అనువదించాలి”. పారిభాషిక పదాలు `open-logic-config.sty`, [TERMS.tsv](TERMS.tsv) ఫైళ్లలో ఉన్నాయి.

## కృతజ్ఞతలు, అనుమతి

మూలగ్రంథం [Open Logic Project](https://openlogicproject.org/), దాని సహకారుల రచన. ప్రతి భాగపు మూలం `content/`లోని ఫైళ్లలో ఉంది.

అనువాదం, పునఃపరిశీలన, అక్షరకూర్పు కృత్రిమ మేధ చేసినవి (KokunoYumeto సంకలనం); ఏ మనిషీ సమీక్షించలేదు. అనువాదం: OpenAI Codexలో GPT-5.6 Sol, GPT-6 Sol, GPT-6.1 Sol (Ultra). డిసెంబర్ 2026 ఆంగ్ల పాఠానికి అనుగుణం: GPT-6 Astra (ChatGPT Pro మోడ్), Gemini 4 Neon (Google, effort extra high). ప్రస్తుత అమరిక: Claude Opus 5.5 (Anthropic, effort max). పాత సంచికలు, వాటి గమనికలు, రికార్డులు [archive/edition-2026-12](https://github.com/KokunoYumeto/OpenLogic-te-Telu-IN/tree/archive/edition-2026-12) శాఖలోను, [విడుదలలలోను](https://github.com/KokunoYumeto/OpenLogic-te-Telu-IN/releases) ఉన్నాయి.

ఈ పాఠం [క్రియేటివ్ కామన్స్ అట్రిబ్యూషన్ 4.0 అంతర్జాతీయ అనుమతి](https://creativecommons.org/licenses/by/4.0/deed.te) కింద లభిస్తుంది. [ఛాయాచిత్రాలకు](https://github.com/OpenLogicProject/photos) వేరే షరతులు ఉన్నాయి; అవి పుస్తకం చివర ఛాయాచిత్రాల మూలాలలో ఉన్నాయి. ఫాంట్లు SIL Open Font License కింద ఉన్నాయి (`fonts/OFL.txt`).

[ఇతర అనువాదాలు](https://kokunoyumeto.github.io/OpenLogic-translations/)
'''%(pdf(REPO,'te'),CLONE%(REPO,'te','te'),ENGLISH%('te','XeLaTeX')),
'INDEX.md':'''# తెలుగులో Open Logic Project

ఈ సైట్‌లో [Open Logic Text](https://openlogicproject.org/) తెలుగు అనువాదపు [LaTeX మూలాల](https://github.com/KokunoYumeto/OpenLogic-te-Telu-IN) నుండి తయారైన PDFలు ఉన్నాయి.

Open Logic Text [అనేక భాషలలో](https://builds.openlogicproject.org/locale/) ఉంది.

## పూర్తి పాఠం

పూర్తి పాఠంలో విషయమంతా తగిన క్రమంలో, రచయితల వ్యాఖ్యలతో ఉంటుంది. ఇది పాఠ్యపుస్తకం కాదు, కానీ ప్రాజెక్టులో ఏమేమి ఉన్నాయో చూపుతుంది.

- [Open Logic Text, పూర్తి పాఠం](open-logic-complete-te.pdf): అదనపు గుర్తులు లేకుండా విషయమంతా ఉన్న పెద్ద PDF.
- [Open Logic Text, డీబగ్ సంచిక](open-logic-debug-te.pdf): మూల ఫైళ్లను, Open Logic Text సొంత ఆదేశాలను చూపే గుర్తులతో ఉన్న పెద్ద PDF.

అనువాదం కృత్రిమ మేధ చేసినది (KokunoYumeto సంకలనం).

---
title: 'తెలుగులో Open Logic Project'
lang: te
author:
- Open Logic Project
description: |
  Open Logic Text తెలుగు అనువాదపు LaTeX మూలాల నుండి తయారైన PDFలు
---
''','CITATION.cff':cff('Open Logic Text: తెలుగు అనువాదం','Open Logic Text తెలుగు అనువాదం, OpenLogic స్థానికీకరణల అమరికలో. అనువాదం, పునఃపరిశీలన, అక్షరకూర్పు కృత్రిమ మేధ చేసినవి; ఏ మనిషీ సమీక్షించలేదు.',REPO,'ఈ అనువాదాన్ని ఉదహరించేటప్పుడు రచయితగా Open Logic Projectను, ఉపయోగించిన సంచికను పేర్కొనండి.',['OpenAI Codex, GPT-5.6 Sol, GPT-6 Sol and GPT-6.1 Sol (Ultra)'])}
PE='ప్రాజెక్టు నుండి రూపొందే వాణిజ్యేతర సామగ్రిలో ఈ చిత్రాన్ని\nచేర్చడానికి Open Logic Projectకు అనుమతి లభించింది.'
photocredits={
'cantor-georg':r'''గెయోర్గ్ కాంటర్ చిత్రం, చిత్రకారుడు: Otto Zeth;
\href{http://www.archiv.uni-halle.de/}{Universit\"atsarchiv,
Martin-Luther Universit\"at Halle--Wittenberg} సౌజన్యంతో. UAHW Rep.~40-VI, Nr.~3
Bild~102.''',
'church-alonzo':r'''అలోంజో చర్చ్ చిత్రం, తేదీ లేదు, ఛాయాగ్రాహకుడు తెలియదు. Alonzo
Church Papers; 1924--1995, (C0948) Box~60,
Folder~3. \href{http://rbsc.princeton.edu/divisions/manuscripts-division}{Manuscripts
Division, Department of Rare Books and Special Collections, Princeton
University Library}. \copyright{} Princeton University. '''+PE+r''' ఇతర ఉపయోగాలకు Princeton
University అనుమతి అవసరం.''',
'gentzen-gerhard':r'''పింగ్-పాంగ్ ఆడుతున్న గెర్హార్డ్ గెంట్సెన్ ఛాయాచిత్రం, Ekhart
Mentzler-Trott సౌజన్యంతో.''',
'goedel-kurt':r'''కుర్ట్ గ్యోడెల్ చిత్రం, సుమారు 1925, ఛాయాగ్రాహకుడు తెలియదు.
\href{https://library.ias.edu/archives}{Shelby White and Leon Levy
Archives Center, Institute for Advanced Study}, Princeton, NJ, USA నుండి;
Princeton University Libraryలో భద్రపరచబడింది:
\href{http://rbsc.princeton.edu/divisions/manuscripts-division}{Manuscript
Division, Department of Rare Books and Special Collections}, Kurt
G\"odel Papers, (C0282), Box 14b, \#110000. ప్రాజెక్టు నుండి రూపొందే
వాణిజ్యేతర సామగ్రిలో ఈ చిత్రాన్ని చేర్చడానికి సంస్థ అభిలేఖాగారం నుండి
Open Logic Projectకు అనుమతి లభించింది. ఇతర ఉపయోగాలకు ఆ అభిలేఖాగారం
అనుమతి అవసరం.''',
'noether-emmy':r'''ఎమ్మీ నోయెథర్ చిత్రం, సుమారు 1922;
\href{http://www.sub.uni-goettingen.de/en/contact/departments-a-z/departmental-and-unit-details/abteilunggruppe/handschriften-und-seltene-drucke/}{Abteilung
f\"ur Handschriften und Seltene Drucke, Nieders\"achsische Staats- und
Universit\"atsbibliothek G\"ottingen} సౌజన్యంతో, Cod.\ Ms.\ D.~Hilbert~754,
Bl.~14 Nr.~73. మూల స్కాన్ నుండి Joel Fuller పునరుద్ధరించారు.''',
'peter-rozsa':r'''రోజా పీటర్ చిత్రం, తేదీ లేదు, ఛాయాగ్రాహకుడు తెలియదు. B\'ela
Andr\'asfai సౌజన్యంతో.''',
'robinson-julia':r'''జూలియా రాబిన్సన్ చిత్రం, ఛాయాగ్రాహకుడు తెలియదు, Neil D.~Reid
సౌజన్యంతో. '''+PE+r''' ఇతర ఉపయోగాలకు అనుమతి అవసరం.''',
'russell-bertrand':r'''బెర్‌ట్రాండ్ రసెల్ చిత్రం, సుమారు 1907; William Ready
Division of Archives and Research Collections, McMaster University
Library సౌజన్యంతో. \href{http://www.mcmaster.ca/russdocs/russell.htm}{Bertrand Russell Archives}, Box 2, f.~4.''',
'tarski-alfred':r'''ఆల్ఫ్రెడ్ టార్స్కీ పాస్‌పోర్టు చిత్రం, 1939. టార్స్కీ పాస్‌పోర్టు స్కాన్
నుండి Joel Fuller కత్తిరించి పునరుద్ధరించారు. మూలం
\href{http://www.lib.berkeley.edu/libraries/bancroft-library}{Bancroft
  Library, University of California, Berkeley} సౌజన్యంతో. Alfred Tarski Papers,
Banc MSS~84/49. '''+PE+r''' ఇతర ఉపయోగాలకు Bancroft
Library అనుమతి అవసరం.''',
'turing-alan':r'''\href{http://www.npg.org.uk/collections/search/portrait/mw63680/Alan-Mathison-Turing?}{అలన్
మాథిసన్ ట్యూరింగ్} చిత్రం, Elliott \& Fry, 29 మార్చి 1951, NPG
x82217, \copyright{} National Portrait Gallery, London.
\href{http://creativecommons.org/licenses/by-nc-nd/3.0/}{క్రియేటివ్ కామన్స్
BY-NC-ND 3.0 అనుమతి} కింద ఉపయోగించబడింది.''',
'zermelo-ernst':r'''ఎర్న్‌స్ట్ సెర్మెలో చిత్రం, సుమారు 1922;
\href{http://www.sub.uni-goettingen.de/en/contact/departments-a-z/departmental-and-unit-details/abteilunggruppe/handschriften-und-seltene-drucke/}{Abteilung
f\"ur Handschriften und Seltene Drucke, Nieders\"achsische Staats- und
Universit\"atsbibliothek G\"ottingen} సౌజన్యంతో, Cod.\ Ms.\ D.~Hilbert~754,
Bl.~6 Nr.~25.''',
}

# CREDIT_20261221: the pass of 21 Dec 2026 that took our corrections out of the translation (Gemini), named in the
# credits of the README
_r=files['README.md']; _k=_r.index('అనువాదం, పునఃపరిశీలన, అక్షరకూర్పు కృత్రిమ మేధ చేసినవి'); _e=_r.index('\n\n',_k)
files['README.md']=_r[:_e]+' '+'21 డిసెంబర్ 2026న Gemini 4 Neon (Google, effort extra high) అనువాదాన్ని ఆంగ్ల పాఠంతో (రివిజన్ `0c87d6b9`) పోల్చి, ఆంగ్ల పాఠానికి మేము ప్రతిపాదించిన సవరణలను అనువాదం నుంచి తొలగించింది; దీంతో అనువాదం మళ్లీ ఆంగ్ల పాఠాన్నే అనుసరిస్తుంది. Claude Opus 5.5 (Anthropic, effort max) దాన్ని తనిఖీ చేసి విలీనం చేసింది.'+_r[_e:]

# The label of the start arrow in the state diagrams, in this edition's word (21 Dec 2026)
START_LABEL='% యంత్ర చిత్రాలలో ప్రారంభ స్థితి బాణంపై రాసే పదం\n\\AtBeginDocument{\\tikzset{initial text/.try=ప్రారంభం}}'
_config_before_start=config
def config(t): return _config_before_start(t).rstrip('\n')+'\n\n'+START_LABEL+'\n'

# Accented Latin letters: the accent commands give letter + combining accent (22 Dec 2026)
ACCENTS='% Accented Latin letters (G\\"odel, \\"uber): with Script=Telugu the shaper takes a ready-made letter such as o with\n% diaeresis apart and the font has no place for the accent in that script, so the accent commands give the letter followed\n% by the combining accent, which the font places (22 Dec 2026). Letters typed directly are not covered: write them as commands.\n\\makeatletter\n\\def\\olp@accent#1{\\@tfor\\olp@letter:=ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz\\do{%\n    \\expandafter\\let\\csname\\expandafter\\string\\csname TU\\endcsname\\string#1-\\olp@letter\\endcsname\\relax}%\n  \\expandafter\\def\\csname\\expandafter\\string\\csname TU\\endcsname\\string#1-\\string\\i\\endcsname{#1i}}\n\\@tfor\\olp@letters:=\\`\\\'\\^\\~\\"\\=\\.\\u\\v\\H\\r\\c\\d\\k\\do{\\expandafter\\olp@accent\\olp@letters}\n\\makeatother'
files['open-logic-fonts.tex']=files['open-logic-fonts.tex'].rstrip('\n')+'\n\n'+ACCENTS+'\n'
