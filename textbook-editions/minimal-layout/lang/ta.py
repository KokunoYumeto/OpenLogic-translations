import re
from lang.common import *
babel='tamil'; REPO='OpenLogic-ta-Taml-IN'
fonts_main='\\usepackage{mathpazo}\n'+FONTIN; fonts_short=FONTIN
title_complete='முழு உரை'; title_debug='பிழைத்திருத்தப் பதிப்பு'
title_lang=r'\quad (தமிழ்~/ \ollangid)'; title_rev='செயற்கை நுண்ணறிவின் மொழிபெயர்ப்பு (KokunoYumeto தொகுப்பு)\\\\\n'+r'திருத்தம்\gitRel: \gitAbbrevHash{} (\gitBranch)\\'
def keep_fonts(p): return p in ('fonts/OLPTamilSerif-Regular.ttf','fonts/OLPTamilSerif-Bold.ttf','fonts/NOTO-LICENSE.txt','fonts/FONT_DERIVATION.md')
from lang.ta_fix import fix as _fix
def text(p,t): return _fix(p,t)
def config(t):
    T=[x for x in t.split('\n') if re.match(r'\\(definetoken|settexttoken)\b',x)]
    return r'''% தமிழ் மொழிபெயர்ப்பின் கலைச்சொற்கள். இக்கோப்பு திட்டத்தின்
% open-logic-config.sty கோப்புக்குப் பிறகு படிக்கப்படுகிறது; மாறுபவை மட்டுமே
% இதில் உள்ளன.
'''+'\n'.join(T)+r'''
\settexttoken{hp}{உயரம்-பேணும்}{உயரம்-பேணும்}[உயரம்-பேணும்][உயரம்-பேணும்]
\settexttoken{colorC}{சிவப்பு}{சிவப்பு}[சிவப்பு][சிவப்பு]
\settexttoken{colorD}{நீலம்}{நீலம்}[நீலம்][நீலம்]
\settexttoken{colorE}{பச்சை}{பச்சை}[பச்சை][பச்சை]

% வேற்றுமை வடிவங்கள்: !!{element}[acc], !!{element}s[gen]. வடிவங்கள் மேலே
% \definetoken{s-acc}{element}{...} என வரையறுக்கப்பட்டுள்ளன.
\makeatletter
\RenewDocumentCommand \@printtoken { t^ ta m !ts !O{} }{%
  \begingroup
  \IfBooleanTF{#4}{\def\olTAform{p}}{\def\olTAform{s}}%
  \ifstrempty{#5}{}{\edef\olTAform{\olTAform-#5}}%
  \IfBooleanT{#2}{\ifcsstring{TOK@a@#3}{}{}{\article{#3}~}}%
  \printtoken{\olTAform}{#3}%
  \endgroup}
\makeatother

% விதிகளிலும், நேர்வுவாரியான நிறுவல்களிலும் வரும் சொற்கள்
\RenewDocumentCommand \Intro { m !o } {\ensuremath{{#1}\mathrm{Intro}\IfNoValueTF{#2}{}{_{#2}}}}
\RenewDocumentCommand \Elim { m !o } {\ensuremath{{#1}\mathrm{Elim}\IfNoValueTF{#2}{}{_{#2}}}}
\RenewDocumentCommand{\TAss}{}{எடுகோள்}
'''+indcase('அணு வாய்பாடு','பயிற்சி.')+r'''
% கணங்களின் படிநிலை அடுக்கு பற்றிய கோட்பாடுகள்
'''+stages(helpers('ta'))+r'''
% பக்கத் தலைப்புகளில் தருக்கங்களின் பெயர்கள் மாறுவதில்லை (G2i, G2I அல்ல)
'''+NOCASE+r'''
% அச்சுக்கோப்பு: வரிகளில் சிறிது நெகிழ்வு
\setlength{\emergencystretch}{3em}
'''
def locale(t,names):
    cap='\n'.join(x for x in t.split('\n') if x.startswith(r'\setlocalecaption'))+'\n'
    return '% தமிழ் மொழிபெயர்ப்பின் நிலையான சொற்றொடர்கள்\n\n'+cap+ensure(babel)+'\n'+names+r'''
% உரிமம், அட்டை, முன்பக்கங்கள் ஆகியவற்றின் சொற்றொடர்கள்
\renewcommand*{\ollicensetext}[3]
  {#2 வழங்கும் \textit{#1}; உரிமம்: #3.}
\renewcommand*{\olshortlicensetext}[1]
  {\textit{\href{\OLTlinkname}{\jobname}}, #1 /
  \href{http://creativecommons.org/licenses/by/4.0/}{CC--BY}.}
\renewcommand*{\oluselicensetext}
  {இந்நூல் \href{http://openlogicproject.org/}{\OLPname} உருவாக்கிய
  \textit{\href{\OLTlinkname}{\OLTname}} நூலை அடிப்படையாகக் கொண்டது; அது
  \href{http://creativecommons.org/licenses/by/4.0/}{\licensename} கீழ்ப்
  பயன்படுத்தப்படுகிறது.}
\renewcommand*{\olshortuselicensetext}[2]
  {\textit{#1}, #2; அடிப்படை:
  \href{http://openlogicproject.org/}{OLP} /
  \href{http://creativecommons.org/licenses/by/4.0/}{CC--BY}.}
\renewcommand*{\olremixedby}{மறுதொகுப்பு: \OLPauthor}
\renewcommand*{\olcolophon}{\LaTeX{} கொண்டு அச்சுக்கோக்கப்பட்டது.}
\renewcommand*{\olbookrevision}
  {\emph{\OLPbooktitle} நூலின் இப்பதிப்பு, தமிழ் மொழிபெயர்ப்பின்
  \gitAbbrevHash{} (\gitAuthorDate) திருத்தத்திலிருந்து உருவானது. இலவசப்
  பதிவிறக்கம்:\\[.5ex]
  \url{\OLPsourcelink}}
\renewcommand*{\olacknowledgements}
  {திறந்த தர்க்கத் திட்டம், கால்கரி பல்கலைக்கழகத்தின்
  \href{https://taylorinstitute.ucalgary.ca/}{டெய்லர் கற்பித்தல், கற்றல்
  நிறுவனம்} மற்றும் ஆல்பர்ட்டா அரசின் முதலீட்டால் சாத்தியமான ஆல்பர்ட்டா
  திறந்த கல்வி வளங்கள் (ABOER) முன்னெடுப்பு ஆகியவை வழங்கிய தாராளமான
  ஆதரவுக்கு நன்றி தெரிவிக்க விரும்புகிறது.}
\renewcommand*{\olillustrations}
  {அட்டை ஓவியங்களை வரைந்தவர்
  \href{http://mattleadbeater.com}{மேத்யூ லீட்பீட்டர்}; அவை
  \href{https://creativecommons.org/licenses/by-nc/4.0/}{கிரியேட்டிவ் காமன்ஸ்
  பெயர்சுட்டுதல்-வணிகநோக்கற்ற 4.0 பன்னாட்டு உரிமம்} கீழ்ப்
  பயன்படுத்தப்படுகின்றன.}
'''
latexmkrc=latexmkrc(5,'ta','முழு உரை, பாடநூல்கள், பகுதிகள் ஆகியவற்றுக்கான latexmk அமைப்புகள்','PDF பெயரில் மொழியைச் சேர்க்கவும்: open-logic-complete-ta.pdf','பாடநூல்களின் கலைச்சொல் அகராதி')
makefile=makefile('ta','Tamil',5,'பகுதிகள், அத்தியாயங்கள், பிரிவுகள்','Git திருத்தம்')
files={'.gitignore':GITIGNORE,'open-logic-fonts.tex':indic_fonts(babel,'Tamil','OLPTamilSerif-Regular.ttf','OLPTamilSerif-Bold.ttf','','% தமிழ் உரைக்கான எழுத்துருக்கள் (XeLaTeX). fonts/FONT_DERIVATION.md காண்க.\n'),'README.md':'''# Open Logic Text: தமிழ் மொழிபெயர்ப்பு

இது [Open Logic Text](https://openlogicproject.org/) நூலின் தமிழ் மொழிபெயர்ப்பு. மூலநூல், முறைசார்ந்த தருக்கத்தின் அறிமுகப் பாடத்தை முடித்த மாணவர்களுக்காக எழுதப்பட்ட, கட்டணமின்றிப் பயன்படுத்தக்கூடிய, பகுதிகளாக அமைந்த தருக்கவியல் பாடநூல். உள்ளடக்கம்: கணங்கள், தொடர்புகள், சார்புகள்; கூற்றுத் தருக்கவியல், முதல்தர தருக்கம்; மாதிரிக் கோட்பாடு; கணிப்புத்தன்மை; டியூரிங் பொறிகள்; முழுமையின்மை; இரண்டாம்தரத் தருக்கம்; லாம்டா கலனம்; பல்மதிப்பு, வாய்ப்புநிலை, உள்ளுணர்வுவாதத் தருக்கங்கள், உண்மைக்கு மாறான நிபந்தனைக் கூற்றுகள்; நிறுவல் கோட்பாடு; கணக் கோட்பாடு; நிறுவல் முறைகள்; தருக்கவியலின் வரலாறு.

**[முழு உரையைப் பதிவிறக்குக (PDF)](%s)**

## தொகுத்தல்

இக்களஞ்சியம் OpenLogic மொழிப்பதிப்புகளின் அமைப்பைப் பின்பற்றுகிறது ([LOCALIZATION.md](https://github.com/OpenLogicProject/OpenLogic/blob/master/locale/LOCALIZATION.md)): இதை OpenLogic களஞ்சியத்திற்குள் `locale/ta` எனக் குளோன் செய்யுங்கள். XeLaTeX, latexmk ஆகியவை அடங்கிய அண்மைய TeX தொகுப்பு தேவை. `latexmkrc` கோப்பு XeLaTeX ஐத் தேர்ந்தெடுத்து, PDF பெயர்களில் `-ta` சேர்க்கிறது. தமிழ் எழுத்துருக்கள் `fonts/` இல் உள்ளன.

```sh
%s
```

கடைசி இரண்டு வரிகள் ஓர் அத்தியாயத்தைத் தொகுக்கின்றன. ஒரு பிரிவையோ பகுதியையோ இதே முறையில் தொகுக்கலாம்.

%s

## திருத்தங்கள்

உரைத் திருத்தங்களை `content/` கோப்புகளுக்கான *pull request* ஆக அனுப்புங்கள். ஒரு கலைச்சொல்லை வேறுவிதமாக மொழிபெயர்க்க வேண்டும் எனக் கருதினால், “X ஐ Y என மொழிபெயர்க்க வேண்டும்” என்று ஓர் *issue* திறவுங்கள். கலைச்சொற்கள் `open-logic-config.sty`, [TERMS.tsv](TERMS.tsv) ஆகிய கோப்புகளில் உள்ளன.

## நன்றியும் உரிமமும்

மூலநூல் [Open Logic Project](https://openlogicproject.org/) மற்றும் அதன் பங்களிப்பாளர்களின் படைப்பு. ஒவ்வொரு பகுதியின் மூலமும் `content/` கோப்புகளில் குறிப்பிடப்பட்டுள்ளது.

மொழிபெயர்ப்பு, மறுபார்வை, அச்சுக்கோப்பு ஆகியவை செயற்கை நுண்ணறிவால் செய்யப்பட்டவை (KokunoYumeto தொகுப்பு); எந்த மனிதரும் சரிபார்க்கவில்லை. மொழிபெயர்ப்பு: OpenAI Codex இல் GPT-5.6 Sol, GPT-6 Sol (Ultra). டிசம்பர் 2026 ஆங்கில உரைக்கு ஏற்ப: GPT-6 Astra (ChatGPT Pro முறை), Gemini 4 Neon (Google, effort extra high). தற்போதைய அமைப்பு: Claude Opus 5.5 (Anthropic, effort max). முந்தைய பதிப்புகளும் அவற்றின் குறிப்புகளும் பதிவுகளும் [archive/edition-2026-12](https://github.com/KokunoYumeto/OpenLogic-ta-Taml-IN/tree/archive/edition-2026-12) கிளையிலும் [வெளியீடுகளிலும்](https://github.com/KokunoYumeto/OpenLogic-ta-Taml-IN/releases) உள்ளன.

இந்த உரை [கிரியேட்டிவ் காமன்ஸ் பெயர்சுட்டுதல் 4.0 பன்னாட்டு உரிமத்தின்](https://creativecommons.org/licenses/by/4.0/deed.ta) கீழ் வழங்கப்படுகிறது. [நிழற்படங்களுக்குத்](https://github.com/OpenLogicProject/photos) தனி விதிமுறைகள் உள்ளன; அவை நூலின் இறுதியில் உள்ள படங்களுக்கான நன்றியுரையில் தரப்பட்டுள்ளன. எழுத்துருக்கள் SIL Open Font License இன் கீழ் உள்ளன (`fonts/NOTO-LICENSE.txt`).

[மற்ற மொழிபெயர்ப்புகள்](https://kokunoyumeto.github.io/OpenLogic-translations/)
'''%(pdf(REPO,'ta'),CLONE%(REPO,'ta','ta'),ENGLISH%('ta','XeLaTeX')),
'INDEX.md':'''# தமிழில் Open Logic Project

[Open Logic Text](https://openlogicproject.org/) நூலின் தமிழ் மொழிபெயர்ப்பின் [LaTeX மூலங்களிலிருந்து](https://github.com/KokunoYumeto/OpenLogic-ta-Taml-IN) உருவான PDF கோப்புகள் இத்தளத்தில் உள்ளன.

Open Logic Text [பல மொழிகளில்](https://builds.openlogicproject.org/locale/) கிடைக்கிறது.

## முழு உரை

முழு உரை அனைத்துப் பொருளையும் பொருத்தமான வரிசையில், ஆசிரியர்களின் குறிப்புகளுடன் தருகிறது. இது தானே ஒரு பாடநூல் அல்ல; ஆனால் திட்டத்தில் என்னென்ன உள்ளன என்பதைக் காட்டுகிறது.

- [Open Logic Text, முழு உரை](open-logic-complete-ta.pdf): கூடுதல் குறிகள் இல்லாமல் அனைத்துப் பொருளும் அடங்கிய பெரிய PDF.
- [Open Logic Text, பிழைத்திருத்தப் பதிப்பு](open-logic-debug-ta.pdf): மூலக் கோப்புகளையும் Open Logic Text இன் சொந்தக் கட்டளைகளையும் காட்டும் குறிகளுடன் கூடிய பெரிய PDF.

மொழிபெயர்ப்பு செயற்கை நுண்ணறிவால் செய்யப்பட்டது (KokunoYumeto தொகுப்பு).

---
title: 'தமிழில் Open Logic Project'
lang: ta
author:
- Open Logic Project
description: |
  Open Logic Text நூலின் தமிழ் மொழிபெயர்ப்பின் LaTeX மூலங்களிலிருந்து உருவான PDF கோப்புகள்
---
''','CITATION.cff':cff('Open Logic Text: தமிழ் மொழிபெயர்ப்பு','Open Logic Text நூலின் தமிழ் மொழிபெயர்ப்பு, OpenLogic மொழிப்பதிப்புகளின் அமைப்பில். மொழிபெயர்ப்பு, மறுபார்வை, அச்சுக்கோப்பு ஆகியவை செயற்கை நுண்ணறிவால் செய்யப்பட்டவை; எந்த மனிதரும் சரிபார்க்கவில்லை.',REPO,'இம்மொழிபெயர்ப்பை மேற்கோள் காட்டும்போது, ஆசிரியராக Open Logic Project ஐயும் பயன்படுத்திய பதிப்பையும் குறிப்பிடுக.',['OpenAI Codex, GPT-5.6 Sol and GPT-6 Sol (Ultra)'])}
PE='இத்திட்டத்திலிருந்து உருவாகும் வணிகநோக்கற்ற பொருட்களில்\nஇப்படத்தைச் சேர்க்க Open Logic Project அனுமதி பெற்றுள்ளது.'
photocredits={
'cantor-georg':r'''ஜியோர்க் காண்டோரின் உருவப்படம், வரைந்தவர் Otto Zeth;
\href{http://www.archiv.uni-halle.de/}{Universit\"atsarchiv,
Martin-Luther Universit\"at Halle--Wittenberg} வழங்கியது. UAHW Rep.~40-VI, Nr.~3
Bild~102.''',
'church-alonzo':r'''அலோன்சோ சர்ச்சின் உருவப்படம், நாள் குறிப்பிடப்படவில்லை, படமெடுத்தவர் தெரியவில்லை. Alonzo
Church Papers; 1924--1995, (C0948) Box~60,
Folder~3. \href{http://rbsc.princeton.edu/divisions/manuscripts-division}{Manuscripts
Division, Department of Rare Books and Special Collections, Princeton
University Library}. \copyright{} Princeton University. '''+PE+r''' பிற
பயன்பாடுகளுக்கு Princeton University இன் அனுமதி தேவை.''',
'gentzen-gerhard':r'''கெர்ஹார்ட் கென்ட்சன் மேசைப்பந்து விளையாடும் நிழற்படம், Ekhart
Mentzler-Trott வழங்கியது.''',
'goedel-kurt':r'''கர்ட் கோடலின் உருவப்படம், சுமார் 1925, படமெடுத்தவர் தெரியவில்லை.
\href{https://library.ias.edu/archives}{Shelby White and Leon Levy
Archives Center, Institute for Advanced Study}, Princeton, NJ, USA;
Princeton University Library இல் வைக்கப்பட்டுள்ளது:
\href{http://rbsc.princeton.edu/divisions/manuscripts-division}{Manuscript
Division, Department of Rare Books and Special Collections}, Kurt
G\"odel Papers, (C0282), Box 14b, \#110000. இத்திட்டத்திலிருந்து உருவாகும்
வணிகநோக்கற்ற பொருட்களில் இப்படத்தைச் சேர்க்க, Institute for Advanced Study
ஆவணக் காப்பகத்திடமிருந்து Open Logic Project அனுமதி பெற்றுள்ளது. பிற
பயன்பாடுகளுக்கு அக்காப்பகத்தின் அனுமதி தேவை.''',
'noether-emmy':r'''எம்மி நேதரின் உருவப்படம், சுமார் 1922;
\href{http://www.sub.uni-goettingen.de/en/contact/departments-a-z/departmental-and-unit-details/abteilunggruppe/handschriften-und-seltene-drucke/}{Abteilung
f\"ur Handschriften und Seltene Drucke, Nieders\"achsische Staats- und
Universit\"atsbibliothek G\"ottingen} வழங்கியது, Cod.\ Ms.\ D.~Hilbert~754,
Bl.~14 Nr.~73. மூல வருடலிலிருந்து மீட்டமைத்தவர் Joel Fuller.''',
'peter-rozsa':r'''ரோசா பீட்டரின் உருவப்படம், நாள் குறிப்பிடப்படவில்லை, படமெடுத்தவர் தெரியவில்லை. B\'ela
Andr\'asfai வழங்கியது.''',
'robinson-julia':r'''ஜூலியா ராபின்சனின் உருவப்படம், படமெடுத்தவர் தெரியவில்லை, Neil D.~Reid
வழங்கியது. '''+PE+r''' பிற பயன்பாடுகளுக்கு அனுமதி தேவை.''',
'russell-bertrand':r'''பெர்ட்ரண்டு ரஸ்ஸலின் உருவப்படம், சுமார் 1907; William Ready
Division of Archives and Research Collections, McMaster University
Library வழங்கியது. \href{http://www.mcmaster.ca/russdocs/russell.htm}{Bertrand Russell Archives}, Box 2, f.~4.''',
'tarski-alfred':r'''ஆல்ஃபிரட் தார்ஸ்கியின் கடவுச்சீட்டுப் படம், 1939. தார்ஸ்கியின் கடவுச்சீட்டின் வருடலிலிருந்து
வெட்டி மீட்டமைத்தவர் Joel Fuller. மூலத்தை வழங்கியது
\href{http://www.lib.berkeley.edu/libraries/bancroft-library}{Bancroft
  Library, University of California, Berkeley}. Alfred Tarski Papers,
Banc MSS~84/49. '''+PE+r''' பிற பயன்பாடுகளுக்கு Bancroft
Library இன் அனுமதி தேவை.''',
'turing-alan':r'''\href{http://www.npg.org.uk/collections/search/portrait/mw63680/Alan-Mathison-Turing?}{ஆலன்
மாத்திசன் டியூரிங்கின்} உருவப்படம், Elliott \& Fry, 29 மார்ச் 1951, NPG
x82217, \copyright{} National Portrait Gallery, London.
\href{http://creativecommons.org/licenses/by-nc-nd/3.0/}{கிரியேட்டிவ் காமன்ஸ்
BY-NC-ND 3.0 உரிமத்தின்} கீழ்ப் பயன்படுத்தப்படுகிறது.''',
'zermelo-ernst':r'''எர்ன்ஸ்ட் செர்மெலோவின் உருவப்படம், சுமார் 1922;
\href{http://www.sub.uni-goettingen.de/en/contact/departments-a-z/departmental-and-unit-details/abteilunggruppe/handschriften-und-seltene-drucke/}{Abteilung
f\"ur Handschriften und Seltene Drucke, Nieders\"achsische Staats- und
Universit\"atsbibliothek G\"ottingen} வழங்கியது, Cod.\ Ms.\ D.~Hilbert~754,
Bl.~6 Nr.~25.''',
}

# CREDIT_20261221: the pass of 21 Dec 2026 that took our corrections out of the translation (Gemini), named in the
# credits of the README
_r=files['README.md']; _k=_r.index('மொழிபெயர்ப்பு, மறுபார்வை, அச்சுக்கோப்பு ஆகியவை செயற்கை நுண்ணறிவால் செய்யப்பட்டவை'); _e=_r.index('\n\n',_k)
files['README.md']=_r[:_e]+' '+'21 டிசம்பர் 2026 அன்று Gemini 4 Neon (Google, effort extra high) மொழிபெயர்ப்பை ஆங்கில உரையுடன் (திருத்தம் `0c87d6b9`) ஒப்பிட்டு, ஆங்கில உரைக்கு நாங்கள் முன்மொழிந்த திருத்தங்களை மொழிபெயர்ப்பிலிருந்து நீக்கியது; இதனால் மொழிபெயர்ப்பு மீண்டும் ஆங்கில உரையைப் பின்பற்றுகிறது. Claude Opus 5.5 (Anthropic, effort max) அதைச் சரிபார்த்து இணைத்தது.'+_r[_e:]

# The label of the start arrow in the state diagrams, in this edition's word (21 Dec 2026)
START_LABEL='% இயந்திர வரைபடங்களில் தொடக்க நிலையின் அம்பில் எழுதப்படும் சொல்\n\\AtBeginDocument{\\tikzset{initial text/.try=தொடக்கம்}}'
_config_before_start=config
def config(t): return _config_before_start(t).rstrip('\n')+'\n\n'+START_LABEL+'\n'

# Accented Latin letters: the accent commands give letter + combining accent (22 Dec 2026)
ACCENTS='% Accented Latin letters (G\\"odel, \\"uber): with Script=Tamil the shaper takes a ready-made letter such as o with\n% diaeresis apart and the font has no place for the accent in that script, so the accent commands give the letter followed\n% by the combining accent, which the font places (22 Dec 2026). Letters typed directly are not covered: write them as commands.\n\\makeatletter\n\\def\\olp@accent#1{\\@tfor\\olp@letter:=ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz\\do{%\n    \\expandafter\\let\\csname\\expandafter\\string\\csname TU\\endcsname\\string#1-\\olp@letter\\endcsname\\relax}%\n  \\expandafter\\def\\csname\\expandafter\\string\\csname TU\\endcsname\\string#1-\\string\\i\\endcsname{#1i}}\n\\@tfor\\olp@letters:=\\`\\\'\\^\\~\\"\\=\\.\\u\\v\\H\\r\\c\\d\\k\\do{\\expandafter\\olp@accent\\olp@letters}\n\\makeatother'
files['open-logic-fonts.tex']=files['open-logic-fonts.tex'].rstrip('\n')+'\n\n'+ACCENTS+'\n'
