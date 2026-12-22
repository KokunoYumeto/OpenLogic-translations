# Gujarati (gu), edition made by OpenAI Codex: what is particular to the language, for fork2/mkloc4.py
import re
from lang.common4 import *
babel='gujarati'; REPO='OpenLogic-gu-Gujr-IN'
fonts_main='\\usepackage{mathpazo}\n'+FONTIN; fonts_short=FONTIN
title_complete='સંપૂર્ણ પાઠ'; title_debug='સ્રોતની નિશાનીઓ સાથેનો પાઠ'
title_lang=r'\quad (ગુજરાતી~/ \ollangid)'; title_rev='કૃત્રિમ બુદ્ધિમત્તા દ્વારા અનુવાદ (KokunoYumeto સંગ્રહ)\\\\\n'+r'આવૃત્તિ\gitRel: \gitAbbrevHash{} (\gitBranch)\\'
keep_fonts=lambda p: p.split('/')[-1] in('OLPGujaratiSans-Regular.ttf','OLPGujaratiSans-Bold.ttf','FONT_DERIVATION.md','OFL.txt','NOTO-LICENSE.txt')
def config(t):
    s,d=terms(t); s=used(s); assert not d
    s=[x.replace('વ્યાપ્ત વિધેય','વ્યાપ્ત ફલન').replace('એક-એક વિધેય','એક-એક ફલન').replace('પ્રતિજ્ઞાપન ચલ','વિધાનાત્મક ચલ').replace('સંબંધી નિદર્શ','સંબંધાત્મક નિદર્શ') for x in s]      # one word for one meaning (fork2/terms_gu_rules.tsv, 22 Dec 2026)
    return r'''% ગુજરાતી અનુવાદની પરિભાષા. આ ફાઇલ પ્રકલ્પની open-logic-config.sty પછી વંચાય છે
% અને તેમાં માત્ર જે બદલાય છે તે જ છે.
'''+'\n'.join(s)+r'''

% ગુજરાતીમાં અનિશ્ચિત ઉપપદ (a, an) નથી.
'''+'\n'.join(art(key(x)) for x in s)+'\n'+NOARTICLE+r'''
% નિયમોમાં અને કિસ્સાવાર સાબિતીઓમાં વપરાતા શબ્દો
\RenewDocumentCommand{\TAss}{}{ધારણા}
'''+indcase('આણ્વિક છે','સ્વાધ્યાય.')+r'''
% ગણ-સોપાનના તબક્કાઓ વિશેના સિદ્ધાંતોનાં નામ
'''+stages(ed('gu','open-logic-native-helpers.sty'))+r'''
% અવસ્થા-આકૃતિમાં પ્રારંભિક અવસ્થાના તીર પાસેનું લખાણ
'''+start('પ્રારંભ')+r'''
% શીર્ષકોમાં તર્કતંત્રોનાં નામ ન બદલાય (G2i, G2I નહીં)
'''+NOCASE+r'''
% અક્ષરગોઠવણી: લીટીઓમાં થોડી છૂટ
\setlength{\emergencystretch}{3em}
'''
def locale():
    return '% ગુજરાતી અનુવાદનાં સ્થાયી લખાણો\n\n'+captions(babel,{
 'photocredits':'ફોટોગ્રાફનો શ્રેય','history':'ઐતિહાસિક નોંધો','reading':'વધુ વાંચન','appendix':'પરિશિષ્ટ','appendices':'પરિશિષ્ટો',
 'theorem':'પ્રમેય','example':'ઉદાહરણ','definition':'વ્યાખ્યા','lemma':'લેમા','proposition':'વિધાન','corollary':'ઉપસિદ્ધાંત',
 'problem':'સ્વાધ્યાય','problems':'સ્વાધ્યાયો','remark':'નોંધ','axiom':'સ્વયંસિદ્ધિ','note':'નોંધ','case':'કિસ્સો','convention':'સંકેત-પરંપરા',
 'OLP':'Open Logic Project','OLT':'ધ ઓપન લોજિક ટેક્સ્ટ','license':'ક્રિએટિવ કૉમન્સ એટ્રિબ્યુશન 4.0 આંતરરાષ્ટ્રીય પરવાનો',
 'instigator':'પ્રારંભકર્તા','editorialboard':'સંપાદકમંડળ','contributors':'યોગદાનકર્તાઓ'},
 [('preface','પ્રસ્તાવના'),('contents','વિષયસૂચિ'),('chapter','પ્રકરણ'),('part','ભાગ'),('figure','આકૃતિ'),('table','કોષ્ટક'),
  ('listfigure','આકૃતિઓની સૂચિ'),('listtable','કોષ્ટકોની સૂચિ'),('proof','સાબિતી'),('abstract','સારાંશ'),('bib','સંદર્ભગ્રંથો'),('ref','સંદર્ભગ્રંથો'),
  ('index','અનુક્રમણિકા'),('glossary','પરિભાષાકોશ'),('page','પૃષ્ઠ')])+ensure(babel)+'\n'+names('gu',{'section':('વિભાગ','વિભાગો')})+r'''
% પરવાના, મુખપૃષ્ઠ અને પુસ્તકનાં આરંભનાં પાનાંનાં લખાણો
\renewcommand*{\ollicensetext}[3]
  {#2ની કૃતિ \textit{#1} નીચેના પરવાના હેઠળ પ્રકાશિત છે: #3.}
\renewcommand*{\olshortlicensetext}[1]
  {\textit{\href{\OLTlinkname}{\jobname}}
  \ifgitinfo\ 
  રચના: #1 /
  \href{http://creativecommons.org/licenses/by/4.0/}{CC--BY}.}
\renewcommand*{\oluselicensetext}
  {આ પુસ્તક \href{http://openlogicproject.org/}{\OLPname}ના
  \textit{\href{\OLTlinkname}{\OLTname}} પર આધારિત છે, જે આ પરવાના હેઠળ
  વપરાયો છે: \href{http://creativecommons.org/licenses/by/4.0/}{\licensename}.}
\renewcommand*{\olshortuselicensetext}[2]
  {\textit{#1}, રચના: #2,
  \href{http://openlogicproject.org/}{OLP} પર આધારિત /
  \href{http://creativecommons.org/licenses/by/4.0/}{CC--BY}.}

\renewcommand*{\olremixedby}
  {પુનઃસંકલન: \OLPauthor}
\renewcommand*{\olacknowledgements}
  {Open Logic Project કૅલ્ગરી યુનિવર્સિટીની
  \href{https://taylorinstitute.ucalgary.ca/}{Taylor Institute of Teaching
  and Learning} અને આલ્બર્ટા સરકારના રોકાણથી શક્ય બનેલા Alberta Open
  Educational Resources (ABOER) Initiativeના ઉદાર સહયોગ બદલ આભાર માને છે.}
\renewcommand*{\olillustrations}
  {મુખપૃષ્ઠનાં ચિત્રો \href{http://mattleadbeater.com}{Matthew
  Leadbeater}નાં છે. તે
  \href{https://creativecommons.org/licenses/by-nc/4.0/}{ક્રિએટિવ કૉમન્સ
  એટ્રિબ્યુશન-નોનકમર્શિયલ 4.0 આંતરરાષ્ટ્રીય પરવાના} હેઠળ વપરાયાં છે.}
\renewcommand*{\olcolophon}
  {અક્ષરાંકન \LaTeX{} વડે Open Logic Gujarati Sans અને TeX Gyreમાં કર્યું
  છે.}
\renewcommand*{\olbookrevision}
  {\emph{\OLPbooktitle}નું આ સંસ્કરણ ગુજરાતી અનુવાદની આવૃત્તિ
  \gitAbbrevHash{} (\gitAuthorDate) પરથી તૈયાર થયું છે. મફત ડાઉનલોડ:\\[.5ex]
  \url{\OLPsourcelink}}
'''
latexmkrc=latexmkrc(5,'gu','સંપૂર્ણ પાઠ, પાઠ્યપુસ્તકો અને અંશો માટે latexmkની ગોઠવણી','PDFના નામમાં ભાષા ઉમેરો: open-logic-complete-gu.pdf','પાઠ્યપુસ્તકોનો પરિભાષાકોશ')
makefile=makefile('gu','Gujarati',5,'ભાગ, પ્રકરણ, વિભાગ','Git આવૃત્તિ',BOOKS7)
TITLE='ગણો, તર્ક, સંગણન'
files={'.gitignore':GITIGNORE,'open-logic-fonts.tex':accents(indic_fonts(babel,'Gujarati','OLPGujaratiSans-Regular.ttf','OLPGujaratiSans-Bold.ttf','','% ગુજરાતી પાઠના ફૉન્ટ (XeLaTeX). fonts/FONT_DERIVATION.md જુઓ.\n'),'% ö, ü, é વગેરે: તૈયાર અક્ષર તરીકે આપતાં ગુજરાતી લિપિની ગોઠવણીમાં ચિહ્ન અક્ષરની બાજુમાં ખસી જાય છે;\n% અક્ષર અને ચિહ્ન અલગ આપતાં યોગ્ય સ્થાને બેસે છે.\n'),
'README.md':'''# Open Logic Text: ગુજરાતી અનુવાદ

આ [Open Logic Text](https://openlogicproject.org/)નો ગુજરાતી અનુવાદ છે. મૂળ પુસ્તક તર્કશાસ્ત્રનો મુક્ત અને મૉડ્યૂલર પાઠ છે; જે વિદ્યાર્થીઓએ આકારિક તર્કશાસ્ત્રનો પ્રારંભિક અભ્યાસક્રમ પૂરો કર્યો હોય તેમના માટે તે છે. વિષયો: ગણો, સંબંધો અને ફલનો; વિધાનાત્મક તર્કશાસ્ત્ર અને પ્રથમ-ક્રમ તર્કશાસ્ત્ર; નિદર્શસિદ્ધાંત; સંગણનીયતા; ટ્યુરિંગ મશીનો; અપૂર્ણતા; દ્વિતીય-ક્રમ તર્કશાસ્ત્ર; લૅમ્બડા કલન; બહુમૂલ્ય, મોડલ અને સ્ફુરણાવાદી તર્કશાસ્ત્ર તથા પ્રતિતથ્યાત્મક શરતી વિધાનો; સાબિતી-સિદ્ધાંત; ગણસિદ્ધાંત; સાબિતીની પદ્ધતિઓ અને તર્કશાસ્ત્રનો ઇતિહાસ.

**[સંપૂર્ણ પાઠ ડાઉનલોડ કરો (PDF)](%s)**

%s

## સંકલન

આ રિપોઝિટરીની ગોઠવણી OpenLogicનાં સ્થાનિકીકરણો જેવી છે ([LOCALIZATION.md](https://github.com/OpenLogicProject/OpenLogic/blob/master/locale/LOCALIZATION.md)): તેને OpenLogicની રિપોઝિટરીની અંદર `locale/gu` તરીકે ક્લોન કરો. XeLaTeX અને latexmk સાથેનું તાજેતરનું TeX વિતરણ જોઈએ. `latexmkrc` ફાઇલ XeLaTeX પસંદ કરે છે અને PDFના નામમાં `-gu` ઉમેરે છે. ગુજરાતી ફૉન્ટ `fonts/`માં છે.

```sh
%s
```

છેલ્લી બે લીટીઓ એક પ્રકરણનું સંકલન કરે છે. વિભાગ કે ભાગનું સંકલન પણ એ જ રીતે થાય છે.

%s

## સુધારા

પાઠના સુધારા `content/`ની ફાઇલો પર પુલ વિનંતી (*pull request*) તરીકે મોકલો. કોઈ શબ્દનો બીજો અનુવાદ હોવો જોઈએ એમ લાગે તો *issue* ખોલો: “શબ્દ X નો અનુવાદ Y હોવો જોઈએ”. પરિભાષા `open-logic-config.sty` અને [TERMS.tsv](TERMS.tsv)માં છે.

## શ્રેય અને પરવાનો

મૂળ પાઠ [Open Logic Project](https://openlogicproject.org/) અને તેના યોગદાનકર્તાઓની કૃતિ છે. દરેક ભાગનો સ્રોત `content/`ની ફાઇલોમાં આપેલો છે.

અનુવાદ, સંપાદન અને અક્ષરગોઠવણી કૃત્રિમ બુદ્ધિમત્તાએ કરી છે (KokunoYumeto સંગ્રહ); કોઈ માણસે તેની સમીક્ષા કરી નથી.

- મૂળ ગુજરાતી અનુવાદ અને સંપાદન: OpenAI Codex (GPT-5.6 Sol, GPT-6 Sol અને GPT-6.1 Sol, reasoning effort ultra)
- અંગ્રેજી પાઠ સાથે મેળવણી અને અક્ષરાંકન: GPT-6.0 Astra અને GPT-6 Astra (ChatGPT Pro)
- પાઠનું એકત્રીકરણ અને સંપાદન: Claude Opus 5.5 (Anthropic, effort max)
- અંગ્રેજી પાઠની `0c87d6b9` આવૃત્તિ પ્રમાણે અનુવાદ, સંપાદન અને અક્ષરાંકન: OpenAI Codex (GPT-6.3 Astra, reasoning effort max)
- અંગ્રેજી પાઠ સાથે સરખામણી, અને અમારા પોતાના સુધારા તથા ઉમેરા કાઢી નાખવાનું કામ, જેથી અનુવાદ માત્ર અંગ્રેજી પાઠને અનુસરે: Claude Opus 5.6 (Anthropic, effort high)
- *Sets, Logic, Computation*નાં પોતાનાં લખાણો: OpenAI Codex (GPT-6.1 Sol અને GPT-6 Astra, reasoning effort ultra; GPT-6.3 Astra, reasoning effort max), હાલના અંગ્રેજી પાઠ સાથે સરખામણી: Claude Opus 5.6 (Anthropic, effort high); બીજાં છ પાઠ્યપુસ્તકોનાં પોતાનાં લખાણો: Claude Opus 5.6 (Anthropic, effort max), અંશતઃ Gemini 4 Neonના (Google, effort extra high) મુસદ્દા પરથી
- હાલની ગોઠવણી, સંકલન અને ચકાસણી: Claude Opus 5.6 (Anthropic, effort max)
- 21 ડિસેમ્બર 2026નું અગાઉનું પ્રકાશન: Gemini 4 Neon (Google, effort extra high)
- સંયોજન: Floris Alderliefste

અગાઉની આવૃત્તિઓ, તેમની નોંધો અને દસ્તાવેજો [archive/codex-layout-2026-12-21](https://github.com/KokunoYumeto/OpenLogic-gu-Gujr-IN/tree/archive/codex-layout-2026-12-21) અને [archive/edition-2026-12](https://github.com/KokunoYumeto/OpenLogic-gu-Gujr-IN/tree/archive/edition-2026-12) શાખાઓમાં અને [પ્રકાશનો](https://github.com/KokunoYumeto/OpenLogic-gu-Gujr-IN/releases)માં છે.

આ પાઠ [ક્રિએટિવ કૉમન્સ એટ્રિબ્યુશન 4.0 આંતરરાષ્ટ્રીય પરવાના](https://creativecommons.org/licenses/by/4.0/) હેઠળ છે. [ફોટોગ્રાફ](https://github.com/OpenLogicProject/photos)ની પોતાની શરતો છે, જે પુસ્તકના અંતે ફોટોગ્રાફના શ્રેયમાં આપેલી છે. ફૉન્ટ SIL Open Font License હેઠળ છે (`fonts/`).

[બીજા અનુવાદો](https://kokunoyumeto.github.io/OpenLogic-translations/)
'''%(pdf(REPO,'gu'),bookline('પાઠ્યપુસ્તકો:',TITLE,REPO,'gu','Richard Zachના _Sets, Logic, Computation_ પુસ્તકનો અનુવાદ','સ્ક્રીન પર વાંચવા માટે (PDF)','છાપવા માટે (PDF)','છાપવા માટેનું આવરણ (PDF)','.'),CLONE%(REPO,'gu','gu'),ENGLISH4%('gu','XeLaTeX')),
'INDEX.md':index('gu',REPO,'gu',dict(h1='ગુજરાતીમાં Open Logic Project',
 site='આ સાઇટ પર [Open Logic Text](https://openlogicproject.org/)ના ગુજરાતી અનુવાદના [LaTeX સ્રોતો](https://github.com/KokunoYumeto/OpenLogic-gu-Gujr-IN) પરથી બનેલી PDF ફાઇલો છે.',
 others='Open Logic Text [અનેક ભાષાઓમાં](https://builds.openlogicproject.org/locale/) ઉપલબ્ધ છે.',
 complete='સંપૂર્ણ પાઠ',completetext='સંપૂર્ણ પાઠમાં બધી સામગ્રી યોગ્ય ક્રમમાં, સંપાદકીય ટિપ્પણીઓ સાથે ગોઠવેલી છે. તે પાઠ્યપુસ્તક તરીકે નથી, પણ પ્રકલ્પમાં શું શું છે તે બતાવે છે.',
 c='સંપૂર્ણ પાઠ',cd='બધી સામગ્રીની એક મોટી PDF, વધારાની નિશાનીઓ વિના.',g='સ્રોતની નિશાનીઓ સાથેનો પાઠ',gd='એક મોટી PDF, જેમાં વધારાની નિશાનીઓ સ્રોત ફાઇલો અને Open Logic Textના પોતાના આદેશો બતાવે છે.',
 books='પાઠ્યપુસ્તકો',title=TITLE,intro=slc_intro('gu','અધિતર્કશાસ્ત્રનું પ્રારંભિક પાઠ્યપુસ્તક: સહજ ગણસિદ્ધાંત, પ્રથમ-ક્રમ તર્કશાસ્ત્ર, પૂર્ણતાનું પ્રમેય, ટ્યુરિંગ મશીનો અને અનિર્ણેયતા.'),
 screen='સ્ક્રીન પર વાંચવા માટે (PDF)',print='છાપવા માટે (PDF)',ai='અનુવાદ કૃત્રિમ બુદ્ધિમત્તાએ કર્યો છે (KokunoYumeto સંગ્રહ).',desc='Open Logic Textના ગુજરાતી અનુવાદના LaTeX સ્રોતો પરથી બનેલી PDF ફાઇલો')),
'CITATION.cff':cff('Open Logic Text: ગુજરાતી અનુવાદ','Open Logic Textનો ગુજરાતી અનુવાદ, OpenLogicનાં સ્થાનિકીકરણોની ગોઠવણીમાં. અનુવાદ, સંપાદન અને અક્ષરગોઠવણી કૃત્રિમ બુદ્ધિમત્તાએ કરી છે; કોઈ માણસે તેની સમીક્ષા કરી નથી.',REPO,'આ અનુવાદ ટાંકો ત્યારે લેખક તરીકે Open Logic Project અને વાપરેલી આવૃત્તિ જણાવો.',['OpenAI Codex, GPT-5.6 Sol (reasoning effort ultra)','OpenAI Codex, GPT-6 Sol (reasoning effort ultra)','OpenAI Codex, GPT-6.1 Sol (reasoning effort ultra)','GPT-6.0 Astra and GPT-6 Astra (ChatGPT Pro)','OpenAI Codex, GPT-6.3 Astra (reasoning effort max)'])}
photocredits=credits('gu')
