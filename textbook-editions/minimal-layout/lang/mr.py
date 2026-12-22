# Marathi (mr), edition made by OpenAI Codex: what is particular to the language, for fork2/mkloc4.py
import re
from lang.common4 import *
babel='marathi'; REPO='OpenLogic-mr-Deva-IN'
fonts_main='\\usepackage{mathpazo}\n'+FONTIN; fonts_short=FONTIN
title_complete='संपूर्ण मजकूर'; title_debug='स्रोताच्या खुणांसह मजकूर'
title_lang=r'\quad (मराठी~/ \ollangid)'; title_rev='कृत्रिम बुद्धिमत्तेने केलेले भाषांतर (KokunoYumeto संग्रह)\\\\\n'+r'आवृत्ती\gitRel: \gitAbbrevHash{} (\gitBranch)\\'
keep_fonts=lambda p: p.split('/')[-1] in('OLMarathiSerif-Regular.ttf','OLMarathiSerif-Bold.ttf','OFL.txt','MANIFEST.json')
def config(t):
    s=[(m.group(1),m.group(2),m.group(3)) for m in re.finditer(r'(?m)^\s*\\mrsettexttoken\{([^}]*)\}\{([^}]*)\}\{([^}]*)\}',t) if m.group(1) not in UNUSED]
    o=[(m.group(1),m.group(2),m.group(3)) for m in re.finditer(r'(?m)^\s*\\mrsettokenoblique\{([^}]*)\}\{([^}]*)\}\{([^}]*)\}',t) if m.group(1) not in UNUSED]
    o=[(k,x,'निष्पत्तीं' if y=='निष्पत्त्यां' else y) for k,x,y in o]   # like उपपत्तीं, and as the chapters write it
    o+=[('derivability','निष्पन्नते','निष्पन्नतां'),('falsity','असत्यते','असत्यतां'),('truth','सत्यते','सत्यतां')]   # used before case endings in the chapters
    d=[x.strip() for x in t.split('\n') if re.match(r'\s*\\definetoken\{[dD]\}',x)]; assert len(d)==6 and len({x[0] for x in s})==len(s)
    a=t.index(r'\RenewDocumentCommand \Intro'); b=t.index(r'\DeclareDocumentMacro \TAss'); rules=t[a:b].rstrip()+'\n'
    return r'''% मराठी भाषांतरातील संज्ञा. ही फाइल प्रकल्पाच्या open-logic-config.sty नंतर वाचली
% जाते आणि तिच्यात जे बदलते तेवढेच आहे.
'''+'\n'.join(settok(*x) for x in s)+r'''

% मराठीत अनिश्चित उपपद (a, an) नाही.
'''+'\n'.join(art(x[0]) for x in s)+r'''

% सामान्यरूपे: मजकुरात \printtoken{oblique}{...} आणि \printtoken{oblique plural}{...}
'''+'\n'.join(r'\definetoken{oblique}{%s}{%s}\definetoken{oblique plural}{%s}{%s}'%(k,x,k,y) for k,x,y in o)+r'''

% कर्मणी रूपे: !!{derive}d, !!{prove}d, !!{lambda define}d
'''+'\n'.join(d)+'\n'+NOARTICLE_D+r'''
% नियमांची लघुरूपे
'''+rules+r'''
% नियमांतील आणि प्रसंगांनुसार दिलेल्या सिद्धतांतील शब्द
\RenewDocumentCommand{\TAss}{}{\text{गृहीतक}}
\RenewDocumentCommand \indcase { s t{!} m m +m }{%
  \DeclareDocumentMacro \indfrm {#3}%
  \DeclareDocumentMacro \indfrmp {#3}%
  \DeclareDocumentMacro \indcomplex {#4}%
  \IfBooleanTF{#1}{$#3$ हे अणुसूत्र आहे. }{$#3 \ident #4$: }%
  \IfBooleanTF{#2}{हा भाग सरावासाठी.}{#5}}

% संच-पदानुक्रमातील टप्प्यांविषयीच्या तत्त्वांची नावे
'''+stages(ed('mr','open-logic-native-helpers.sty'))+r'''
% अवस्था-आकृतीत प्रारंभिक अवस्थेच्या बाणापाशी असलेला शब्द
'''+start('प्रारंभ')+r'''
% शीर्षकांत तर्कपद्धतींची नावे बदलू नयेत (G2i, G2I नाही)
'''+NOCASE+r'''
% अक्षरजुळणी: ओळींमध्ये थोडी लवचीकता
\setlength{\emergencystretch}{3em}
'''
def locale():
    return '% मराठी भाषांतरातील कायमचे मजकूर\n\n'+captions(babel,{
 'photocredits':'छायाचित्रांचे श्रेय','history':'ऐतिहासिक टिपणे','reading':'अधिक वाचन','appendix':'परिशिष्ट','appendices':'परिशिष्टे',
 'theorem':'प्रमेय','example':'उदाहरण','definition':'व्याख्या','lemma':'पूर्वप्रमेय','proposition':'विधान','corollary':'अनुप्रमेय',
 'problem':'सराव','problems':'सरावप्रश्न','remark':'टीप','axiom':'स्वयंसिद्धक','note':'टीप','case':'प्रसंग','convention':'संकेतनरूढी',
 'OLP':'Open Logic Project','OLT':'The Open Logic Text','license':'क्रिएटिव्ह कॉमन्स श्रेय 4.0 आंतरराष्ट्रीय परवाना',
 'instigator':'प्रवर्तक','editorialboard':'संपादक मंडळ','contributors':'योगदानकर्ते'},
 [('preface','प्रस्तावना'),('contents','अनुक्रमणिका'),('chapter','प्रकरण'),('part','भाग'),('figure','आकृती'),('table','तक्ता'),
  ('listfigure','आकृत्यांची सूची'),('listtable','तक्त्यांची सूची'),('proof','सिद्धता'),('abstract','सारांश'),('bib','संदर्भसूची'),('ref','संदर्भ'),
  ('index','विषयसूची'),('glossary','संज्ञासूची')])+ensure(babel)+'\n'+names('mr',{'section':('विभाग','विभाग')})+r'''
% परवाना, मुखपृष्ठ आणि प्रारंभिक पानांवरील मजकूर
\renewcommand*{\ollicensetext}[3]
  {#2 यांच्या \textit{#1} या ग्रंथाचा मजकूर पुढील परवान्याखाली उपलब्ध
  आहे: #3.}
\renewcommand*{\olshortlicensetext}[1]
  {\textit{\href{\OLTlinkname}{\jobname}}
  \ifgitinfo\ 
  (#1) /
  \href{http://creativecommons.org/licenses/by/4.0/}{CC--BY}.}
\renewcommand*{\oluselicensetext}
  {हा ग्रंथ \href{http://openlogicproject.org/}{\OLPname} यांच्या
  \textit{\href{\OLTlinkname}{\OLTname}} या ग्रंथावर आधारलेला आहे. त्याचा
  मजकूर \href{http://creativecommons.org/licenses/by/4.0/}{\licensename} या
  परवान्याअंतर्गत वापरला आहे.}
\renewcommand*{\olshortuselicensetext}[2]
  {\textit{#1} (#2),
  \href{http://openlogicproject.org/}{OLP} वर आधारित /
  \href{http://creativecommons.org/licenses/by/4.0/}{CC--BY}.}

\renewcommand*{\olremixedby}
  {पुनःसंकलन: \OLPauthor}
\renewcommand*{\olacknowledgements}
  {कॅलगरी विद्यापीठाच्या
  \href{https://taylorinstitute.ucalgary.ca/}{Taylor Institute of Teaching
  and Learning} आणि अल्बर्टा सरकारच्या निधीतून चालणाऱ्या Alberta Open
  Educational Resources (ABOER) उपक्रमाचे उदार साहाय्य लाभल्याबद्दल Open
  Logic Project आभारी आहे.}
\renewcommand*{\olillustrations}
  {मुखपृष्ठावरील चित्रे \href{http://mattleadbeater.com}{Matthew Leadbeater}
  यांची आहेत. ती
  \href{https://creativecommons.org/licenses/by-nc/4.0/}{क्रिएटिव्ह कॉमन्स
  श्रेय–अव्यावसायिक 4.0 आंतरराष्ट्रीय परवान्याअंतर्गत} वापरली आहेत.}
\renewcommand*{\olcolophon}
  {मराठी मजकुराची अक्षरजुळणी Xe\LaTeX{} मध्ये OL Marathi Serif आणि TeX Gyre
  Pagella या मुद्राक्षरांत केली आहे.}
\renewcommand*{\olbookrevision}
  {\emph{\OLPbooktitle} या ग्रंथाची ही प्रत मराठी भाषांतराच्या
  \gitAbbrevHash{} (\gitAuthorDate) या आवृत्तीवरून तयार केली आहे. विनामूल्य
  उतरवून घेण्यासाठी:\\[.5ex]
  \url{\OLPsourcelink}}
'''
latexmkrc=latexmkrc(5,'mr','संपूर्ण मजकूर, पाठ्यपुस्तके आणि उतारे यांसाठी latexmk ची मांडणी','PDF च्या नावात भाषा जोडा: open-logic-complete-mr.pdf','पाठ्यपुस्तकांतील संज्ञासूची')
makefile=makefile('mr','Marathi',5,'भाग, प्रकरण, विभाग','Git आवृत्ती',BOOKS7)
TITLE='संच, तर्कशास्त्र, संगणन'
files={'.gitignore':GITIGNORE,'open-logic-fonts.tex':indic_fonts(babel,'Devanagari','OLMarathiSerif-Regular.ttf','OLMarathiSerif-Bold.ttf','','% मराठी मजकुराची मुद्राक्षरे (XeLaTeX). fonts/MANIFEST.json पाहा.\n'),
'README.md':'''# Open Logic Text: मराठी भाषांतर

हे [Open Logic Text](https://openlogicproject.org/) चे मराठी भाषांतर आहे. मूळ ग्रंथ तर्कशास्त्राचे मुक्त आणि घटकांनुसार रचलेले पुस्तक आहे; आकारिक तर्कशास्त्राचा प्राथमिक अभ्यासक्रम पूर्ण केलेल्या विद्यार्थ्यांसाठी ते आहे. विषय: संच, संबंध आणि फलने; विधानीय तर्कशास्त्र आणि प्रथम-क्रम तर्कशास्त्र; प्रतिमान सिद्धान्त; संगणनक्षमता; ट्यूरिंग यंत्रे; अपूर्णता; द्वितीय-क्रम तर्कशास्त्र; लॅम्डा कलन; बहुमूल्य, मोडल आणि अंतःप्रज्ञावादी तर्कशास्त्र तसेच प्रतिवास्तविक विधाने; सिद्धता उपपत्ती; संच उपपत्ती; सिद्धतेच्या पद्धती आणि तर्कशास्त्राचा इतिहास.

**[संपूर्ण मजकूर उतरवून घ्या (PDF)](%s)**

%s

## संकलन

या रिपॉझिटरीची मांडणी OpenLogic च्या स्थानिकीकरणांसारखी आहे ([LOCALIZATION.md](https://github.com/OpenLogicProject/OpenLogic/blob/master/locale/LOCALIZATION.md)): ती OpenLogic च्या रिपॉझिटरीत `locale/mr` म्हणून क्लोन करा. XeLaTeX आणि latexmk असलेले अलीकडचे TeX वितरण लागते. `latexmkrc` ही फाइल XeLaTeX निवडते आणि PDF च्या नावात `-mr` जोडते. देवनागरी मुद्राक्षरे `fonts/` मध्ये आहेत.

```sh
%s
```

शेवटच्या दोन ओळी एका प्रकरणाचे संकलन करतात. विभाग किंवा भागाचे संकलनही तसेच करता येते.

%s

## दुरुस्त्या

मजकुराच्या दुरुस्त्या `content/` मधील फायलींवर पुल विनंती (*pull request*) म्हणून पाठवा. एखाद्या संज्ञेचे वेगळे भाषांतर असावे असे वाटल्यास *issue* उघडा: “X या संज्ञेचे भाषांतर Y असावे”. संज्ञा `open-logic-config.sty` आणि [TERMS.tsv](TERMS.tsv) मध्ये आहेत.

## श्रेय आणि परवाना

मूळ मजकूर [Open Logic Project](https://openlogicproject.org/) आणि त्याच्या योगदानकर्त्यांचा आहे. प्रत्येक भागाचा स्रोत `content/` मधील फायलींत दिला आहे.

भाषांतर, संपादन आणि अक्षरजुळणी कृत्रिम बुद्धिमत्तेने केली आहे (KokunoYumeto संग्रह); कोणत्याही माणसाने त्याचे पुनरावलोकन केलेले नाही.

- आधीचे भाषांतर आणि तपासणी: OpenAI Codex (GPT-5.6 Sol आणि GPT-6 Sol, reasoning effort ultra); दुरुस्त्यांचे पुनरावलोकन: OpenAI Codex (GPT-6.1 Sol, reasoning effort ultra)
- इंग्रजीशी जुळवणी, पुनरावलोकन आणि पृष्ठमांडणी: OpenAI Codex (GPT-6 Astra, reasoning effort ultra) आणि GPT-6 Astra (ChatGPT Pro)
- बांधणीची तपासणी आणि समन्वय: Claude Opus 5.5 (Anthropic, effort max)
- इंग्रजी मजकुराच्या `a699128f` आवृत्तीशी जुळवणी: Gemini 4 Neon (Google, effort extra high)
- इंग्रजी मजकुराच्या `0c87d6b9` आवृत्तीनुसार भाषांतर, संपादन आणि अक्षरजुळणी: OpenAI Codex (GPT-6.3 Astra, reasoning effort max)
- इंग्रजी मजकुराशी तुलना, आणि आमच्या स्वतःच्या दुरुस्त्या व भर काढून टाकणे, जेणेकरून भाषांतर केवळ इंग्रजी मजकुराप्रमाणे असेल: Claude Opus 5.6 (Anthropic, effort high)
- *Sets, Logic, Computation* चे स्वतःचे मजकूर: OpenAI Codex (GPT-6.1 Sol आणि GPT-6 Astra, reasoning effort ultra; GPT-6.3 Astra, reasoning effort max), सध्याच्या इंग्रजी मजकुराशी तुलना: Claude Opus 5.6 (Anthropic, effort high); इतर सहा पाठ्यपुस्तकांचे स्वतःचे मजकूर: Claude Opus 5.6 (Anthropic, effort max), अंशतः Gemini 4 Neon च्या (Google, effort extra high) मसुद्यावरून; त्यांपैकी *Intermediate Logic* चे मजकूर OpenAI Codex च्या (GPT-6.1 Sol, reasoning effort ultra) भाषांतरावरून
- सध्याची मांडणी, संकलन आणि तपासणी: Claude Opus 5.6 (Anthropic, effort max)
- 21 डिसेंबर 2026 चे आधीचे प्रकाशन: Gemini 4 Neon (Google, effort extra high)
- समन्वय: Floris Alderliefste

आधीच्या आवृत्त्या, त्यांच्या टिपा आणि नोंदी [archive/codex-layout-2026-12-21](https://github.com/KokunoYumeto/OpenLogic-mr-Deva-IN/tree/archive/codex-layout-2026-12-21) आणि [archive/edition-2026-12](https://github.com/KokunoYumeto/OpenLogic-mr-Deva-IN/tree/archive/edition-2026-12) या शाखांत आणि [प्रकाशनांत](https://github.com/KokunoYumeto/OpenLogic-mr-Deva-IN/releases) आहेत.

हा मजकूर [क्रिएटिव्ह कॉमन्स श्रेय 4.0 आंतरराष्ट्रीय परवान्याअंतर्गत](https://creativecommons.org/licenses/by/4.0/) आहे. [छायाचित्रांच्या](https://github.com/OpenLogicProject/photos) स्वतःच्या अटी आहेत; त्या पुस्तकाच्या शेवटी छायाचित्रांच्या श्रेयात दिल्या आहेत. मुद्राक्षरे SIL Open Font License अंतर्गत आहेत (`fonts/OFL.txt`).

[इतर भाषांतरे](https://kokunoyumeto.github.io/OpenLogic-translations/)
'''%(pdf(REPO,'mr'),bookline('पाठ्यपुस्तके:',TITLE,REPO,'mr','Richard Zach यांच्या _Sets, Logic, Computation_ या पुस्तकाचे भाषांतर','पडद्यावर वाचण्यासाठी (PDF)','छपाईसाठी (PDF)','छपाईसाठी मुखपृष्ठ (PDF)','.'),CLONE%(REPO,'mr','mr'),ENGLISH4%('mr','XeLaTeX')),
'INDEX.md':index('mr',REPO,'mr',dict(h1='मराठीत Open Logic Project',
 site='या साइटवर [Open Logic Text](https://openlogicproject.org/) च्या मराठी भाषांतराच्या [LaTeX स्रोतांपासून](https://github.com/KokunoYumeto/OpenLogic-mr-Deva-IN) तयार केलेल्या PDF फायली आहेत.',
 others='Open Logic Text [अनेक भाषांत](https://builds.openlogicproject.org/locale/) उपलब्ध आहे.',
 complete='संपूर्ण मजकूर',completetext='संपूर्ण मजकुरात सर्व साहित्य सुसंगत क्रमाने, संपादकीय टिपणांसह मांडले आहे. ते पाठ्यपुस्तक म्हणून नाही, पण प्रकल्पात काय काय आहे हे त्यातून दिसते.',
 c='संपूर्ण मजकूर',cd='सर्व साहित्याची एक मोठी PDF, जादा खुणांशिवाय.',g='स्रोताच्या खुणांसह मजकूर',gd='एक मोठी PDF, जिच्यात जादा खुणा स्रोत फायली आणि Open Logic Text च्या स्वतःच्या आज्ञा दाखवतात.',
 books='पाठ्यपुस्तके',title=TITLE,intro=slc_intro('mr','अधितर्कशास्त्राचे परिचयात्मक पाठ्यपुस्तक: अनौपचारिक संचसिद्धान्त, प्रथम-क्रम तर्कशास्त्र, संपूर्णता प्रमेय, ट्यूरिंग यंत्रे आणि अनिर्णेयता.'),
 screen='पडद्यावर वाचण्यासाठी (PDF)',print='छपाईसाठी (PDF)',ai='भाषांतर कृत्रिम बुद्धिमत्तेने केले आहे (KokunoYumeto संग्रह).',desc='Open Logic Text च्या मराठी भाषांतराच्या LaTeX स्रोतांपासून तयार केलेल्या PDF फायली')),
'CITATION.cff':cff('Open Logic Text: मराठी भाषांतर','Open Logic Text चे मराठी भाषांतर, OpenLogic च्या स्थानिकीकरणांच्या मांडणीत. भाषांतर, संपादन आणि अक्षरजुळणी कृत्रिम बुद्धिमत्तेने केली आहे; कोणत्याही माणसाने त्याचे पुनरावलोकन केलेले नाही.',REPO,'या भाषांतराचा संदर्भ देताना लेखक म्हणून Open Logic Project आणि वापरलेली आवृत्ती नमूद करा.',['OpenAI Codex, GPT-5.6 Sol (reasoning effort ultra)','OpenAI Codex, GPT-6 Sol (reasoning effort ultra)','OpenAI Codex, GPT-6.1 Sol (reasoning effort ultra)','OpenAI Codex, GPT-6.3 Astra (reasoning effort max)'])}
photocredits=credits('mr')
