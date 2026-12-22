import re
from lang.common import *
from lang.carried import EN
babel='hindi'; REPO='open-logic-hi'
fonts_main='\\usepackage{mathpazo}\n'+FONTIN; fonts_short=FONTIN
title_complete='संपूर्ण पाठ'; title_debug='डिबग संस्करण'
title_lang=r'\quad (हिन्दी~/ \ollangid)'; title_rev='कृत्रिम बुद्धिमत्ता द्वारा अनुवाद (KokunoYumeto संग्रह)\\\\\n'+r'संशोधन\gitRel: \gitAbbrevHash{} (\gitBranch)\\'
def text(p,t): return t
def config(t):
    s,d=terms(t); o=[]
    note={r'\settexttoken{propositional variable}':'% IGNOU की हिंदी तर्कशास्त्र-सामग्री में proposition के लिए "प्रतिज्ञप्ति" है।\n',
     r'\settexttoken{surjective}':'% NCERT, कक्षा 12, "संबंध एवं फलन" की शब्दावली\n',
     r'\settexttoken{enumerable}':'% CSTT: गणन, गणनीय समुच्चय\n'}
    for x in s:
        for k,c in note.items():
            if x.startswith(k): o.append('\n'+c.rstrip())
        o.append(x)
    return r'''% हिंदी अनुवाद के पारिभाषिक शब्द। यह फ़ाइल परियोजना की open-logic-config.sty
% के बाद पढ़ी जाती है और इसमें केवल वही है जो बदलता है।
'''+'\n'.join(o)+r'''

% हिंदी में अनिश्चयवाचक उपपद (a, an) नहीं होता।
'''+'\n'.join(d)+'\n'+NOARTICLE+r'''
% नियमों और स्थितियों के अनुसार दिए गए प्रमाणों में आने वाले शब्द
\RenewDocumentCommand{\TAss}{}{मान्यता}
'''+indcase('परमाण्विक है','अभ्यास।')+r'''
% समुच्चय-पदानुक्रम के चरणों के बारे में सिद्धांत
'''+stages(helpers('hi'))+r'''
% शीर्षकों में तर्कशास्त्रों के नाम न बदलें (G2i, G2I नहीं)
'''+NOCASE+r'''
% अक्षर-संयोजन: पंक्तियों में थोड़ा लचीलापन
\setlength{\emergencystretch}{3em}
'''
def locale(t,names):
    i=t.index(r'\addto\extrashindi{%'); j=t.index(r'\renewcommand*{\ollicensetext}'); k=t.index('% Keep the repository URL')
    cap=t[t.index(r'\setlocalecaption'):i].rstrip()+'\n\\setlocalecaption{hindi}{proof}{प्रमाण}\n\\setlocalecaption{hindi}{figure}{आकृति}\n\\setlocalecaption{hindi}{table}{सारणी}\n'
    lic=t[j:k].rstrip(); a=lic.index(r'\renewcommand*{\olbookrevision}')
    lic=lic[:a]+r'''\renewcommand*{\olbookrevision}
  {\emph{\OLPbooktitle} का यह रूप हिंदी अनुवाद के संशोधन \gitAbbrevHash{}
  (\gitAuthorDate) से बना है। निःशुल्क डाउनलोड:\\[.5ex]
  \url{\OLPsourcelink}}
'''
    return '% हिंदी अनुवाद के स्थायी पाठ\n\n'+cap+ensure(babel)+'\n'+names+'\n% लाइसेंस, आवरण और आरंभिक पृष्ठों के पाठ\n'+lic
latexmkrc=latexmkrc(5,'hi','संपूर्ण पाठ, पाठ्यपुस्तकों और अंशों के लिए latexmk की सेटिंग','PDF के नाम में भाषा जोड़ें: open-logic-complete-hi.pdf','पाठ्यपुस्तकों की शब्दावली')
makefile=makefile('hi','Hindi',5,'भाग, अध्याय, अनुभाग','Git संशोधन')
files={'.gitignore':GITIGNORE,'open-logic-fonts.tex':indic_fonts(babel,'Devanagari','OLPDevanagariSerif-Regular.ttf','OLPDevanagariSerif-Bold.ttf','','% हिंदी पाठ के फ़ॉन्ट (XeLaTeX)। fonts/FONT_DERIVATION.md देखें।\n'),'README.md':'''# Open Logic Text: हिंदी अनुवाद

यह [Open Logic Text](https://openlogicproject.org/) का हिंदी अनुवाद है। मूल पाठ तर्कशास्त्र की मुक्त और मॉड्यूलर पुस्तक है; यह उन विद्यार्थियों के लिए है जो आकारिक तर्कशास्त्र का आरंभिक पाठ्यक्रम पढ़ चुके हैं। विषय: समुच्चय, संबंध और फलन; प्रतिज्ञप्ति तर्कशास्त्र और प्रथम-क्रम तर्कशास्त्र; निदर्श सिद्धांत; संगणनीयता; ट्यूरिंग मशीनें; अपूर्णता; द्वितीय-क्रम तर्कशास्त्र; लैम्ब्डा कलन; बहुमूल्य, मोडल और अंतःप्रज्ञावादी तर्कशास्त्र तथा प्रतितथ्यात्मक सशर्त; प्रमाण सिद्धांत; समुच्चय सिद्धांत; प्रमाण की विधियाँ और तर्कशास्त्र का इतिहास।

**[संपूर्ण पाठ डाउनलोड करें (PDF)](%s)**

## संकलन

इस रिपॉज़िटरी की व्यवस्था OpenLogic के स्थानीयकरणों जैसी है ([LOCALIZATION.md](https://github.com/OpenLogicProject/OpenLogic/blob/master/locale/LOCALIZATION.md)): इसे OpenLogic की रिपॉज़िटरी के भीतर `locale/hi` के रूप में क्लोन करें। XeLaTeX और latexmk वाला नया TeX वितरण चाहिए। `latexmkrc` फ़ाइल XeLaTeX चुनती है और PDF के नाम में `-hi` जोड़ती है। देवनागरी के फ़ॉन्ट `fonts/` में हैं।

```sh
%s
```

अंतिम दो पंक्तियाँ एक अध्याय का संकलन करती हैं। अनुभाग या भाग का संकलन भी इसी तरह होता है।

%s

## सुधार

पाठ के सुधार `content/` की फ़ाइलों पर *pull request* के रूप में भेजें। यदि किसी शब्द का दूसरा अनुवाद होना चाहिए, तो *issue* खोलें: “X का अनुवाद Y होना चाहिए”। पारिभाषिक शब्द `open-logic-config.sty` और [TERMS.tsv](TERMS.tsv) में हैं।

इस अनुवाद में हमारे वे सुधार अभी भी हैं जो हमने अंग्रेज़ी पाठ के लिए प्रस्तावित किए हैं और जो वहाँ अभी नहीं आए हैं (*pull request* 470–484 आदि)। इन्हें हटाया जा रहा है; [सूची](https://github.com/KokunoYumeto/open-logic-hi/blob/archive/edition-2026-12/PROPOSED_CORRECTIONS_CARRIED.tsv) अभिलेख शाखा में है।

## श्रेय और लाइसेंस

मूल पाठ [Open Logic Project](https://openlogicproject.org/) और उसके योगदानकर्ताओं की कृति है। हर भाग का स्रोत `content/` की फ़ाइलों में दिया है।

अनुवाद, पुनरीक्षण और अक्षर-संयोजन कृत्रिम बुद्धिमत्ता ने किया है (KokunoYumeto संग्रह); किसी मनुष्य ने इसकी समीक्षा नहीं की है। अनुवाद: OpenAI Codex, GPT-5.6 Sol (Ultra)। दिसंबर 2026 के अंग्रेज़ी पाठ से मिलान: GPT-6 Astra (ChatGPT का Pro मोड)। वर्तमान व्यवस्था: Claude Opus 5.5 (Anthropic, effort max)। पहले के संस्करण, उनकी टिप्पणियाँ और अभिलेख [archive/edition-2026-12](https://github.com/KokunoYumeto/open-logic-hi/tree/archive/edition-2026-12) शाखा और [प्रकाशनों](https://github.com/KokunoYumeto/open-logic-hi/releases) में हैं।

यह पाठ [क्रिएटिव कॉमन्स एट्रिब्यूशन 4.0 अंतरराष्ट्रीय लाइसेंस](https://creativecommons.org/licenses/by/4.0/deed.hi) के अधीन है। [चित्रों](https://github.com/OpenLogicProject/photos) की अपनी शर्तें हैं, जो पुस्तक के अंत में चित्र-श्रेय में दी गई हैं। फ़ॉन्ट SIL Open Font License के अधीन हैं (`fonts/OFL.txt`)।

[अन्य अनुवाद](https://kokunoyumeto.github.io/OpenLogic-translations/)
'''%(pdf(REPO,'hi'),CLONE%(REPO,'hi','hi'),ENGLISH%('hi','XeLaTeX')+EN%'[list](https://github.com/KokunoYumeto/open-logic-hi/blob/archive/edition-2026-12/PROPOSED_CORRECTIONS_CARRIED.tsv)'),
'INDEX.md':'''# Open Logic Project हिंदी में

इस साइट पर [Open Logic Text](https://openlogicproject.org/) के हिंदी अनुवाद के [LaTeX स्रोतों](https://github.com/KokunoYumeto/open-logic-hi) से बनी PDF फ़ाइलें हैं।

Open Logic Text [कई भाषाओं](https://builds.openlogicproject.org/locale/) में उपलब्ध है।

## संपूर्ण पाठ

संपूर्ण पाठ में सारी सामग्री उचित क्रम में और लेखकों की टिप्पणियों के साथ है। यह पाठ्यपुस्तक नहीं है, पर इससे पता चलता है कि परियोजना में क्या-क्या है।

- [Open Logic Text, संपूर्ण पाठ](open-logic-complete-hi.pdf): सारी सामग्री की एक बड़ी PDF, बिना अतिरिक्त चिह्नों के।
- [Open Logic Text, डिबग संस्करण](open-logic-debug-hi.pdf): एक बड़ी PDF, जिसमें अतिरिक्त चिह्न स्रोत फ़ाइलें और Open Logic Text के अपने कमांड दिखाते हैं।

अनुवाद कृत्रिम बुद्धिमत्ता ने किया है (KokunoYumeto संग्रह)।

---
title: 'Open Logic Project हिंदी में'
lang: hi
author:
- Open Logic Project
description: |
  Open Logic Text के हिंदी अनुवाद के LaTeX स्रोतों से बनी PDF फ़ाइलें
---
''','CITATION.cff':cff('Open Logic Text: हिंदी अनुवाद','Open Logic Text का हिंदी अनुवाद, OpenLogic के स्थानीयकरणों की व्यवस्था में। अनुवाद, पुनरीक्षण और अक्षर-संयोजन कृत्रिम बुद्धिमत्ता ने किया है; किसी मनुष्य ने इसकी समीक्षा नहीं की है।',REPO,'इस अनुवाद का उल्लेख करते समय लेखक के रूप में Open Logic Project और प्रयुक्त संस्करण लिखें।',['OpenAI Codex, GPT-5.6 Sol (Ultra)'])}
PE='Open Logic Project को परियोजना से बनी\nगैर-व्यावसायिक सामग्री में यह चित्र शामिल करने की अनुमति मिली है।'
photocredits={
'cantor-georg':r'''गेऑर्ग कांटोर का चित्र, ओटो ज़ेथ द्वारा;
\href{http://www.archiv.uni-halle.de/}{Universit\"atsarchiv,
Martin-Luther Universit\"at Halle--Wittenberg} के सौजन्य से। UAHW Rep.~40-VI, Nr.~3
Bild~102.''',
'church-alonzo':r'''अलॉन्ज़ो चर्च का चित्र, तिथि-रहित, छायाकार अज्ञात। Alonzo
Church Papers; 1924--1995, (C0948) Box~60,
Folder~3. \href{http://rbsc.princeton.edu/divisions/manuscripts-division}{Manuscripts
Division, Department of Rare Books and Special Collections, Princeton
University Library}. \copyright{} Princeton University. '''+PE+r''' किसी भी अन्य उपयोग के लिए
प्रिंसटन विश्वविद्यालय की अनुमति आवश्यक है।''',
'gentzen-gerhard':r'''पिंग-पोंग खेलते हुए गेरहार्ड गेंट्सेन का चित्र, Ekhart Mentzler-Trott
के सौजन्य से।''',
'goedel-kurt':r'''कुर्ट ग्योडेल का चित्र, लगभग 1925, छायाकार अज्ञात।
\href{https://library.ias.edu/archives}{Shelby White and Leon Levy
Archives Center, Institute for Advanced Study}, Princeton, NJ, USA से;
Princeton University Library में जमा:
\href{http://rbsc.princeton.edu/divisions/manuscripts-division}{Manuscript
Division, Department of Rare Books and Special Collections}, Kurt
G\"odel Papers, (C0282), Box 14b, \#110000. Open Logic Project को
संस्थान के अभिलेखागार से परियोजना से बनी गैर-व्यावसायिक सामग्री में यह
चित्र शामिल करने की अनुमति मिली है। किसी भी अन्य उपयोग के लिए अभिलेखागार
की अनुमति आवश्यक है।''',
'noether-emmy':r'''एमी नोएथर का चित्र, लगभग 1922;
\href{http://www.sub.uni-goettingen.de/en/contact/departments-a-z/departmental-and-unit-details/abteilunggruppe/handschriften-und-seltene-drucke/}{Abteilung
f\"ur Handschriften und Seltene Drucke, Nieders\"achsische Staats- und
Universit\"atsbibliothek G\"ottingen} के सौजन्य से, Cod.\ Ms.\ D.~Hilbert~754,
Bl.~14 Nr.~73. मूल स्कैन से Joel Fuller ने इसे पुनः सँवारा।''',
'peter-rozsa':r'''रोज़ा पीटर का चित्र, तिथि-रहित, छायाकार अज्ञात। B\'ela Andr\'asfai
के सौजन्य से।''',
'robinson-julia':r'''जूलिया रॉबिन्सन का चित्र, छायाकार अज्ञात, Neil D.~Reid के सौजन्य से।
'''+PE+r''' किसी भी अन्य
उपयोग के लिए अनुमति आवश्यक है।''',
'russell-bertrand':r'''बर्ट्रैंड रसेल का चित्र, लगभग 1907; William Ready
Division of Archives and Research Collections, McMaster University
Library के सौजन्य से। \href{http://www.mcmaster.ca/russdocs/russell.htm}{Bertrand Russell Archives}, Box 2, f.~4.''',
'tarski-alfred':r'''अल्फ्रेड टार्स्की का पासपोर्ट-चित्र, 1939। टार्स्की के पासपोर्ट के स्कैन से
Joel Fuller ने इसे काटा और सँवारा। मूल
\href{http://www.lib.berkeley.edu/libraries/bancroft-library}{Bancroft
  Library, University of California, Berkeley} के सौजन्य से। Alfred Tarski Papers,
Banc MSS~84/49. '''+PE+r''' किसी भी अन्य उपयोग के लिए
Bancroft Library की अनुमति आवश्यक है।''',
'turing-alan':r'''\href{http://www.npg.org.uk/collections/search/portrait/mw63680/Alan-Mathison-Turing?}{एलन
मैथिसन ट्यूरिंग} का चित्र, Elliott \& Fry द्वारा, 29 मार्च 1951, NPG
x82217, \copyright{} National Portrait Gallery, London.
\href{http://creativecommons.org/licenses/by-nc-nd/3.0/}{क्रिएटिव कॉमन्स
BY-NC-ND 3.0 लाइसेंस} के अधीन प्रयुक्त।''',
'zermelo-ernst':r'''अर्न्स्ट ज़र्मेलो का चित्र, लगभग 1922;
\href{http://www.sub.uni-goettingen.de/en/contact/departments-a-z/departmental-and-unit-details/abteilunggruppe/handschriften-und-seltene-drucke/}{Abteilung
f\"ur Handschriften und Seltene Drucke, Nieders\"achsische Staats- und
Universit\"atsbibliothek G\"ottingen} के सौजन्य से, Cod.\ Ms.\ D.~Hilbert~754,
Bl.~6 Nr.~25.''',
}

# CREDIT_20261221: the pass of 21 Dec 2026 that took our corrections out of the translation (Gemini), named in the
# credits of the README
_r=files['README.md']; _k=_r.index('अनुवाद, पुनरीक्षण और अक्षर-संयोजन कृत्रिम बुद्धिमत्ता ने किया है'); _e=_r.index('\n\n',_k)
files['README.md']=_r[:_e]+' '+'21 दिसंबर 2026 को Gemini 4 Neon (Google, effort extra high) ने अनुवाद की अंग्रेज़ी पाठ (संशोधन `0c87d6b9`) से तुलना की और अंग्रेज़ी पाठ के लिए हमारे प्रस्तावित सुधार अनुवाद से हटा दिए, जिससे अनुवाद फिर से अंग्रेज़ी पाठ का अनुसरण करता है; Claude Opus 5.5 (Anthropic, effort max) ने इसकी जाँच की और इसे मिलाया।'+_r[_e:]

# Since the second passes of 20-21 Dec 2026 the text carries none of our proposals: the README sentences that said so are dropped
from lang.carried import drop
files['README.md']=drop(files['README.md'])

# The label of the start arrow in the state diagrams, in this edition's word (21 Dec 2026)
START_LABEL='% मशीन-आरेखों में आरंभिक अवस्था के तीर पर लिखा शब्द\n\\AtBeginDocument{\\tikzset{initial text/.try=आरंभ}}'
_config_before_start=config
def config(t): return _config_before_start(t).rstrip('\n')+'\n\n'+START_LABEL+'\n'

# Accented Latin letters: the accent commands give letter + combining accent (22 Dec 2026)
ACCENTS='% Accented Latin letters (G\\"odel, \\"uber): with Script=Devanagari the shaper takes a ready-made letter such as o with\n% diaeresis apart and the font has no place for the accent in that script, so the accent commands give the letter followed\n% by the combining accent, which the font places (22 Dec 2026). Letters typed directly are not covered: write them as commands.\n\\makeatletter\n\\def\\olp@accent#1{\\@tfor\\olp@letter:=ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz\\do{%\n    \\expandafter\\let\\csname\\expandafter\\string\\csname TU\\endcsname\\string#1-\\olp@letter\\endcsname\\relax}%\n  \\expandafter\\def\\csname\\expandafter\\string\\csname TU\\endcsname\\string#1-\\string\\i\\endcsname{#1i}}\n\\@tfor\\olp@letters:=\\`\\\'\\^\\~\\"\\=\\.\\u\\v\\H\\r\\c\\d\\k\\do{\\expandafter\\olp@accent\\olp@letters}\n\\makeatother'
files['open-logic-fonts.tex']=files['open-logic-fonts.tex'].rstrip('\n')+'\n\n'+ACCENTS+'\n'
