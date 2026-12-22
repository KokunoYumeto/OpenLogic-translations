import re
from lang.common import *
from lang.carried import EN
babel='pashto'; REPO='openlogic-ps-Arab-PK'
fonts_main='\\usepackage{mathpazo}\n'+RTLIN; fonts_short=RTLIN
title_complete='بشپړ متن'; title_debug='د تېروتنو د موندنې نسخه'
title_lang=r'\quad (پښتو~/ \ollangid)'; title_rev='د مصنوعي ځيرکتيا ژباړه (د KokunoYumeto ټولګه)\\\\\n'+r'بياکتنه\gitRel: \babelsublr{\gitAbbrevHash{} (\gitBranch)}\\'
FONT='''[Extension=.ttf,UprightFont=*-Regular,BoldFont=*-Bold,
  ItalicFont=*-Italic,BoldItalicFont=*-BoldItalic,Renderer=Node]{Amiri}'''
def keep_fonts(p): return False
B=r'((?:[^{}]|\{(?:[^{}]|\{[^{}]*\})*\})*)'
def conv(t):
    t=re.sub(r'\\addfontfeatures\{[^{}]*\}','',t)
    t=re.sub(r'\\OLPLatinParen\{'+B+r'\}',r'(\1)',t); t=re.sub(r'\\(?:OLPLatinPhrase|LR|OLPCitationScope)\{'+B+r'\}',r'\1',t)
    t=re.sub(r'\\latinfont\s*','',t); t=re.sub(r'\\OLP(?:InLTR|Compact)Tabulartrue\s*','',t)
    t=t.replace(r'>{\beginL}l<{\endL}',r'>{\begin{otherlanguage*}{english}}l<{\end{otherlanguage*}}')
    return t
def text(p,t): return conv(t).replace('!\\،','!،')
def config(t):
    L=t.split('\n')
    T=[x for x in L if re.match(r'\\settexttoken\b',x)]+[x for x in L if re.match(r'\\definetoken\{oblique',x)]
    T=[conv(x) for x in T]
    return r'''% د پښتو ژباړې اصطلاحات. دا فايل د پروژې له open-logic-config.sty وروسته لوستل
% کېږي او يوازې هغه څه لري چې توپير لري.
'''+'\n'.join(T)+r'''

% د اصطلاحاتو مفعولي بڼه: \psOblique{!!{formula}s}
\makeatletter
\NewDocumentCommand\OLPsObliquePrint{t^ ta m !ts !tx !td}{%
 \IfBooleanTF{#4}{\printtoken{oblique plural}{#3}}{%
  \IfBooleanTF{#5}{\printtoken{oblique plural}{#3}}{\printtoken{oblique}{#3}}}}
\NewDocumentCommand\psOblique{m}{\begingroup\let\@printtoken\OLPsObliquePrint #1\endgroup}
\makeatother

% پښتو د a/an ساری توری او لوی توري نۀ لري: !!a{element}، !!A{element} او
% !!^{element} ټول !!{element} دي.
'''+NOART+r'''
% هغه کلمې چې په قاعدو او د حالتونو په ثبوتونو کښې راځي
\RenewDocumentCommand{\TAss}{}{فرضيه}
'''+indcase('اټومي دے','تمرين۔')+r'''
% د سټونو د سلسلې د پړاوونو اصول
'''+stages(helpers('ps'))+r'''
% د منطقونو نومونه په سرپاڼو کښې نۀ بدلېږي (G2i، نۀ G2I)
'''+NOCASE+r'''
% ليکدود: په کرښو کښې لږ نرمښت
\setlength{\emergencystretch}{3em}
% The Arabic-script letters of the running head stand a little taller than
% its space (12.9pt against 12pt): that space grows upwards by 6pt, so the
% head and the text keep their places
\AtBeginDocument{\addtolength{\topmargin}{-6pt}\addtolength{\headheight}{6pt}}
'''
def locale(t,names):
    cap='\n'.join(x for x in t.split('\n') if x.startswith(r'\setlocalecaption'))+'\n'
    return '% د پښتو ژباړې ثابت متنونه\n\n'+cap+ensure(babel)+'\n'+names+r'''
% د سرليک پاڼې د جواز کرښه
\renewcommand*{\ollicensetext}[3]
  {\textit{#1} --- #2. جواز: #3.}
% د پاڼې په پښه کښې د جواز کرښه انګرېزي ده او له کيڼ نه ښي لوري ته ليکل کېږي
\renewcommand*{\olshortlicensetext}[1]
  {\babelsublr{\textit{\href{\OLTlinkname}{\jobname}}
  \ifgitinfo\ by #1 /
  \href{http://creativecommons.org/licenses/by/4.0/}{CC--BY}.}}
% په پښتو کښې ثابت متنونه چې په سرليک او د چاپ په پاڼه کښې راځي
\renewcommand*{\olremixedby}{د \OLPauthor{} له خوا بيا ترتيب شوے}
\renewcommand*{\olacknowledgements}
  {اوپن لاجک پروژه غواړي د کالګري پوهنتون د
  \href{https://taylorinstitute.ucalgary.ca/}{تدريس او زده کړې ټېلر
  انسټيټيوټ} او د البرټا د خلاصو ښوونيزو سرچينو (ABOER) د نوښت د
  سخاوتمندانه ملاتړ مننه وکړي۔ دا نوښت د البرټا د حکومت د پانګونې په
  برکت شونے شوے دے۔}
\renewcommand*{\olillustrations}
  {د پوښ انځورونه \href{http://mattleadbeater.com}{مېتيو ليډبيټر} جوړ
  کړي دي، او د
  \href{https://creativecommons.org/licenses/by-nc/4.0/}{کرييټيو کامنز
  نسبت ـ غيرسوداګريز ۴٫۰ نړيوال جواز} لاندې کارول شوي دي۔}
\renewcommand*{\olcolophon}
  {دا کتاب د Amiri او TeX Gyre Pagella په فونټونو د \LaTeX{} په مرسته
  ترتيب شوے دے۔}
\renewcommand*{\olbookrevision}
  {د \emph{\OLPbooktitle} دا نسخه د \gitAbbrevHash{} (\gitAuthorDate)
  بياکتنه ده، او منځپانګه يې \emph{\OLTname} ده، په \OLPrevision{}
  بياکتنه کښې۔ وړيا يې ښکته کړئ:\\[.5ex]
  \url{\OLPsourcelink}}
\renewcommand*{\oluselicensetext}
  {بنسټ: \textit{\href{\OLTlinkname}{\OLTname}}،
  \href{http://openlogicproject.org/}{\OLPname}؛ جواز:
  \href{http://creativecommons.org/licenses/by/4.0/}{\licensename}۔}
% د پاڼې په پښه کښې لنډه کرښه هم انګرېزي ده او له کيڼ نه ښي لوري ته ليکل کېږي
\renewcommand*{\olshortuselicensetext}[2]
  {\babelsublr{\textit{#1}
  by #2 based on
  \href{http://openlogicproject.org/}{OLP} /
  \href{http://creativecommons.org/licenses/by/4.0/}{CC--BY}.}}
'''
latexmkrc=latexmkrc(4,'ps','د بشپړ متن، درسي کتابونو او برخو دپاره د latexmk تنظيمات','د ژبې کوډ د PDF په نوم کښې ورزياتېږي: open-logic-complete-ps.pdf','د درسي کتابونو د اصطلاحاتو لست')
makefile=makefile('ps','Pashto',4,'برخې، څپرکي او فرعي برخې','د Git بياکتنه')
L='https://github.com/KokunoYumeto/openlogic-ps-Arab-PK/blob/archive/edition-2026-12/PROPOSED_CORRECTIONS_CARRIED.tsv'
README='''# اوپن لاجک متن په پښتو

دا زېرمتون د [Open Logic Text](https://openlogicproject.org/) پښتو ژباړه ده. Open Logic Text د منطق يو آزاد درسي کتاب دے چې له جلا جلا برخو جوړ دے. موضوعګانې ئې دا دي: سټونه، اړيکې او تابعې؛ بياني منطق او د لومړۍ درجې منطق؛ مدل تيوري؛ محاسبه کېدنه؛ ټيورينګ ماشينونه؛ ناتکميلي؛ د دويمې درجې منطق؛ د لامبډا حساب؛ څو ارزښته منطق، نورمال مودالي منطقونه، شهودي منطق او د واقعيت خلاف شرطونه؛ د ثبوتونو تيوري؛ سټ تيوري؛ لارې چارې؛ تاريخ.

**[بشپړ متن (PDF)](%s)**

## جوړول

دا زېرمتون د OpenLogic د ژباړو جوړښت تعقيبوي ([LOCALIZATION.md](https://github.com/OpenLogicProject/OpenLogic/blob/master/locale/LOCALIZATION.md)): دا زېرمتون د OpenLogic په `locale/ps` کښې کلون کړئ. LuaLaTeX او latexmk پکار دي. `latexmkrc` د LuaLaTeX انتخاب کوي او د PDF په نومونو کښې `-ps` ورزياتوي. د پښتو ليک دپاره د Amiri فونټ کارېږي چې په TeX Live او MiKTeX کښې شته (`amiri` بسته)؛ فونټونه او له ښي نه کيڼ لوري ته د ليکلو تنظيمات په `open-logic-rtl.tex` کښې دي.

```sh
%s
```

وروستۍ دوه کرښې يو څپرکے جوړوي. هره برخه په همدې ډول جوړېدے شي.

%s

## سمونونه

د `content/` د فايلونو د سمون دپاره د بدلون غوښتنه (*pull request*) واستوئ. د اصطلاحاتو دپاره [TERMS.tsv](TERMS.tsv) وګورئ او يوه *issue* پرانيزئ: «د X اصطلاح بايد Y وژباړل شي».

دا ژباړه لا هم ځينې هغه سمونونه لري چې موږ د انګرېزي متن دپاره وړانديز کړي دي او لا په هغه کښې نۀ دي راغلي. دا سمونونه له متن نه ايستل کېږي؛ [لست](%s) ئې د ارشيف په څانګه کښې دے.

## مننه او جواز

د انګرېزي متن ليکوالان د [Open Logic Project](https://openlogicproject.org/) ونډه‌وال دي. د هرې برخې سرچينه د `content/` په فايلونو کښې ښودل شوې ده.

ژباړه، بياکتنه او ليکدود د مصنوعي ځيرکتيا کار دے (د KokunoYumeto ټولګه)؛ هېڅ انسان ئې نۀ دي کتلي. د ۱–۳۱۱ واحدونو ژباړه GPT-5.6 Sol په OpenAI Codex کښې (reasoning effort ultra) کړې ده؛ د ۳۱۲–۶۰۸ واحدونو ژباړه GPT-6 Sol په OpenAI Codex کښې (reasoning effort ultra)؛ د ۶۰۹–۷۲۲ واحدونو ژباړه او د پخواني متن بياکتنه GPT-6.1 Sol په OpenAI Codex کښې (reasoning effort ultra). د ۲۰۲۶ کال د نومبر بدلونونه GPT-6 Astra (ChatGPT Pro mode) برابر کړي دي، او هماغه ماډل ژباړه له انګرېزي متن سره پرتله کړې او توپير لرونکې برخې ئې بېرته ورسره برابرې کړې دي. د انګرېزي متن `a699128f` بياکتنې ته لومړنے سمون Gemini 4 Neon (Google, effort extra high) چمتو کړے دے. د پخواني کار همغږي او کتنه Claude Opus 5.5 (Anthropic, effort max) کړې ده. د OpenLogic د ژباړو په جوړښت کښې اوسنۍ بڼه: Claude Opus 5.5 (Anthropic, effort max). پخوانۍ نسخې له يادښتونو او فايلونو سره د [archive/edition-2026-12](https://github.com/KokunoYumeto/openlogic-ps-Arab-PK/tree/archive/edition-2026-12) په څانګه او په [خپرونو](https://github.com/KokunoYumeto/openlogic-ps-Arab-PK/releases) کښې دي.

دا متن د [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/) جواز لاندې خپرېږي. [انځورونه](https://github.com/OpenLogicProject/photos) خپل شرطونه لري چې د کتاب په پاې کښې د انځورونو د سرچينو په برخه کښې راغلي دي.

[نورې ژباړې](https://kokunoyumeto.github.io/OpenLogic-translations/)
'''%(pdf(REPO,'ps'),CLONE%(REPO,'ps','ps'),ENGLISH%('ps','LuaLaTeX')+EN%('[list](%s)'%L),L)
INDEX='''# اوپن لاجک پروژه په پښتو

په دې پاڼه کښې هغه PDF فايلونه دي چې د [Open Logic Text](https://openlogicproject.org/) د پښتو ژباړې له [LaTeX سرچينو](https://github.com/KokunoYumeto/openlogic-ps-Arab-PK) جوړ شوي دي.

Open Logic Text په [ډېرو ژبو](https://builds.openlogicproject.org/locale/) کښې شته.

## بشپړ متن

بشپړ متن ټول مواد په يو معقول ترتيب او د ليکوالانو له يادښتونو سره لري. دا پخپله درسي کتاب نۀ دے، خو ښيي چې په پروژه کښې څۀ شته.

- [Open Logic Text، بشپړ متن](open-logic-complete-ps.pdf): يو لوے PDF فايل له ټولو موادو سره، بې له اضافي نښو.
- [Open Logic Text، د تېروتنو د موندنې نسخه](open-logic-debug-ps.pdf): يو لوے PDF فايل له هغو نښو سره چې د سرچينې فايلونه او د Open Logic Text ځانګړي امرونه ښيي.

ژباړه د مصنوعي ځيرکتيا کار دے (د KokunoYumeto ټولګه).

---
title: 'اوپن لاجک پروژه په پښتو'
lang: ps
dir: rtl
author:
- Open Logic Project
description: |
  د Open Logic Text د پښتو ژباړې له LaTeX سرچينو جوړ شوي PDF فايلونه
---
'''
files={'README.md':README,'INDEX.md':INDEX,'CITATION.cff':cff('اوپن لاجک متن په پښتو','د Open Logic Text پښتو ژباړه، د OpenLogic د ژباړو په جوړښت کښې. ژباړه، بياکتنه او ليکدود د مصنوعي ځيرکتيا کار دے؛ هېڅ انسان ئې نۀ دي کتلي.',REPO,'د دې ژباړې د حوالې دپاره Open Logic Project د ليکوال په توګه او کارول شوې نسخه وليکئ.',['OpenAI Codex, GPT-5.6 Sol, GPT-6 Sol and GPT-6.1 Sol (Ultra)']),'.gitignore':GITIGNORE,'open-logic-rtl.tex':rtl_lua('pashto','ps','% د پښتو متن فونټونه او د ليکلو لورے (LuaLaTeX). متن له ښي نه کيڼ لوري ته دے؛ فورمولونه،\n% د ثبوت ونې، جدولونه او انځورونه له کيڼ نه ښي لوري ته دي.\n',FONT)}
NAMES=('cantor-georg','church-alonzo','gentzen-gerhard','goedel-kurt','noether-emmy','peter-rozsa','robinson-julia','russell-bertrand','tarski-alfred','turing-alan','zermelo-ernst')
def _pc(n):
    t=conv(old('ps','photocredits/%s-credit.tex'%n).decode('utf-8-sig').replace('\r\n','\n'))
    return t.replace(' دلته د سرچينې ساتل شوې بڼه هماغسې ده؛ يوازې په مخ کښې يې د ښودلو اندازه ټاکل شوې۔','')
photocredits={n:_pc(n) for n in NAMES}

# CREDIT_20261221: the pass of 21 Dec 2026 that took our corrections out of the translation (and, where Gemini wrote them,
# the textbook's own texts), named in the credits of the README
_r=files['README.md']; _k=_r.index('ژباړه، بياکتنه او ليکدود د مصنوعي ځيرکتيا کار دے'); _e=_r.index('\n\n',_k)
files['README.md']=_r[:_e]+' '+'د ۲۰۲۶ کال د ډسمبر په ۲۱مه Gemini 4 Neon (Google, effort extra high) ژباړه له انګرېزي متن (بياکتنه `0c87d6b9`) سره پرتله کړه او هغه سمونونه يې ترې وايستل چې موږ د انګرېزي متن دپاره وړانديز کړي وو، نو ژباړه بيا د انګرېزي متن پسې ځي؛ Claude Opus 5.5 (Anthropic, effort max) دا وکتل او ورګډ يې کړل۔'+_r[_e:]

# Since the second passes of 20-21 Dec 2026 the text carries none of our proposals: the README sentences that said so are dropped
from lang.carried import drop
files['README.md']=drop(files['README.md'])

# The label of the start arrow in the state diagrams, in this edition's word (21 Dec 2026)
START_LABEL='% د ماشين په انځورونو کښې د پيل حالت په غشي ليکل شوې کلمه\n\\AtBeginDocument{\\tikzset{initial text/.try=پيل}}'
_config_before_start=config
def config(t): return _config_before_start(t).rstrip('\n')+'\n\n'+START_LABEL+'\n'
