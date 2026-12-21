import re
from lang.common import *
from lang.carried import EN
babel='persian'; REPO='OpenLogic-fa-ir'
fonts_main='\\usepackage{mathpazo}\n'+RTLIN; fonts_short=RTLIN
title_complete='متن کامل'; title_debug='نسخهٔ اشکال‌زدایی'
title_lang=r'\quad (فارسی~/ \ollangid)'; title_rev='ترجمهٔ هوش مصنوعی (مجموعهٔ KokunoYumeto)\\\\\n'+r'بازبینی\gitRel: \babelsublr{\gitAbbrevHash{} (\gitBranch)}\\'
FONT='''[Path=\\olfontpath,
  BoldFont=Scheherazade-Bold.ttf,
  ItalicFont=Scheherazade-Regular.ttf,ItalicFeatures={FakeSlant=.15},
  BoldItalicFont=Scheherazade-Bold.ttf,BoldItalicFeatures={FakeSlant=.15},
  Renderer=Node,Scale=1.08]{Scheherazade-Regular.ttf}'''
def keep_fonts(p): return False
binary={'fonts/'+f:old('fa','fonts/scheherazade-2.100/'+f) for f in('Scheherazade-Regular.ttf','Scheherazade-Bold.ttf','OFL.txt')}
def text(p,t):
    if p.endswith('normalization/permutations.tex'):
        a='\\caption{چند تبدیل جایگشتی برای \\Log{N1i}.}\\ollabel{tab:permutation-conversions}\\\\\n\\endfirsthead\n\\caption[]{چند تبدیل جایگشتی برای \\Log{N1i} (ادامه).}\\\\\n\\endhead\n'
        assert t.count(a)==1; t=t.replace(a,'').replace('\\DisplayProof\n\\\\\n\\end{longtable}','\\DisplayProof\n\\\\\n\\caption{چند تبدیل جایگشتی برای \\Log{N1i}.}\n\\ollabel{tab:permutation-conversions}\n\\end{longtable}')
    t=re.sub(r'\\OLPLatinParen\{((?:[^{}]|\{[^{}]*\})*)\}',r'(\1)',t); t=re.sub(r'\\(?:OLPLatinPhrase|lr)\{((?:[^{}]|\{[^{}]*\})*)\}',r'\1',t)
    t=re.sub(r'\\foreignlanguage\{persian\}\{((?:[^{}]|\{[^{}]*\})*)\}',r'\1',t); t=re.sub(r'\\linebreak\n','\n',t)
    return t
def config(t):
    T=[x for x in t.split('\n') if re.match(r'\\settexttoken\b',x)]
    return r'''% اصطلاحات ترجمهٔ فارسی. این پرونده پس از open-logic-config.sty خودِ پروژه
% خوانده می‌شود و تنها آنچه را که تفاوت دارد در بر دارد.
'''+'\n'.join(T)+'''

% فارسی حرف تعریف نامعین ندارد: !!a{element} همان !!{element} است.
'''+NOARTICLE+r'''
% واژه‌هایی که در قاعده‌ها و برهان‌های موردی می‌آیند
\RenewDocumentCommand{\TAss}{}{فرض}
'''+indcase('اتمی است','مسئله.')+r'''
% اصل‌های مربوط به مرحله‌های سلسله‌مراتب مجموعه‌ها
'''+stages(helpers('fa'))+r'''
% نام منطق‌ها در سرصفحه تغییر نمی‌کند (G2i، نه G2I)
'''+NOCASE+r'''
% حروف‌چینی: اندکی انعطاف در سطرها
\setlength{\emergencystretch}{3em}
'''
def locale(t,names):
    # the archive's text has a bare \OLPrevision before a space, which TeX swallows (21 Dec 2026)
    t=re.sub(r'\\OLPrevision(?![{A-Za-z@])',r'\\OLPrevision{}',t)
    cap='\n'.join(x for x in t.split('\n') if x.startswith(r'\setlocalecaption'))+'\n'
    lic=t[t.index(r'\renewcommand*{\ollicensetext}'):t.index('% Keep the repository URL')]
    lic=re.sub(r'\\olFaLTR\{((?:[^{}]|\{[^{}]*\})*)\}',r'\1',lic)
    lic=re.sub(r'Baskervald X و\s*Nimbus Sans','Scheherazade و\n  TeX Gyre Pagella',lic)
    i=lic.index(r'\renewcommand*{\olshortlicensetext}'); j=lic.index(r'\renewcommand*{\oluselicensetext}')
    lic=lic[:i]+r'''\renewcommand*{\olshortlicensetext}[1]
  {\babelsublr{\textit{\href{\OLTlinkname}{\jobname}} \ifgitinfo}، اثر
  \babelsublr{#1 / \href{http://creativecommons.org/licenses/by/4.0/}{CC--BY}}.}
'''+lic[j:]
    return '% متن‌های ثابت ترجمهٔ فارسی\n\n'+cap+ensure(babel)+'\n'+names+'\n% متن‌های مجوز، جلد و صفحه‌های آغازین\n'+lic.strip('\n')+'\n'
latexmkrc=latexmkrc(4,'fa','تنظیمات latexmk برای متن کامل، کتاب‌های درسی و بخش‌ها','نام زبان به نام PDF افزوده می‌شود: open-logic-complete-fa.pdf','واژه‌نامهٔ کتاب‌های درسی')
makefile=makefile('fa','Persian',4,'بخش‌ها، فصل‌ها و زیربخش‌ها','بازبینی Git')
files={'README.md':'''# متن منطق باز به فارسی

این مخزن ترجمهٔ فارسی [Open Logic Text](https://openlogicproject.org/) است، کتاب درسی آزاد و بخش‌بخشِ منطق برای دانشجویانی که یک درس مقدماتی منطق صوری را گذرانده‌اند. موضوع‌ها: مجموعه‌ها، رابطه‌ها و تابع‌ها؛ منطق گزاره‌ای و منطق مرتبهٔ اول؛ نظریهٔ مدل؛ محاسبه‌پذیری؛ ماشین‌های تورینگ؛ ناتمامیت؛ منطق مرتبهٔ دوم؛ حساب لامبدا؛ منطق‌های چندارزشی، موجهات و شهودگرایانه و شرطی‌های خلاف واقع؛ نظریهٔ برهان؛ نظریهٔ مجموعه‌ها؛ روش‌های اثبات؛ تاریخ منطق.

**[دریافت متن کامل (PDF)](%s)**

## ساخت

این مخزن ساختار ترجمه‌های OpenLogic را دنبال می‌کند ([LOCALIZATION.md](https://github.com/OpenLogicProject/OpenLogic/blob/master/locale/LOCALIZATION.md)): آن را به نام `locale/fa` درون مخزن OpenLogic بگیرید. به یک توزیع تازهٔ TeX با LuaLaTeX و latexmk نیاز است. پروندهٔ `latexmkrc` موتور LuaLaTeX را برمی‌گزیند و `-fa` را به نام PDFها می‌افزاید. قلم فارسی در `fonts/` است و قلم‌ها و تنظیمات راست‌به‌چپ در `open-logic-rtl.tex`.

```sh
%s
```

دو سطر آخر یک فصل را می‌سازند. هر بخش یا قسمت را نیز می‌توان به همین شکل ساخت.

%s

## اصلاح‌ها

اصلاح‌های متن را به صورت *pull request* برای پرونده‌های `content/` بفرستید. اگر به نظرتان اصطلاحی باید جور دیگری ترجمه شود، یک *issue* باز کنید: «X باید Y ترجمه شود». اصطلاحات در [TERMS.tsv](TERMS.tsv) آمده‌اند. در متن فارسی اصطلاحات مستقیم نوشته شده‌اند، نه با فرمان‌های `!!{…}`.

این ترجمه هنوز اصلاح‌هایی را در بر دارد که ما برای متن انگلیسی پیشنهاد کرده‌ایم و هنوز در آن نیامده‌اند (*pull request*های ۴۷۰ تا ۴۸۴ و موارد دیگر). این اصلاح‌ها در حال بیرون آمدن از متن‌اند؛ [فهرست آن‌ها](%s) در شاخهٔ بایگانی است.

## سپاس و مجوز

متن اصلی اثر [Open Logic Project](https://openlogicproject.org/) و همکاران آن است. منبع هر بخش در پرونده‌های `content/` آمده است.

ترجمه، بازبینی و حروف‌چینی کار هوش مصنوعی است (مجموعهٔ KokunoYumeto) و هیچ انسانی آن را بازبینی نکرده است. نسخه‌های پیشین را GPT-5.6 Sol و GPT-6 Astra در OpenAI Codex (reasoning effort ultra) ترجمه، تصحیح و حروف‌چینی کردند و GPT-6 Sol در OpenAI Codex (reasoning effort ultra) در بازبینی‌های بعدی کار کرد. Claude Opus 5.5 (Anthropic, effort max) تغییرهای املایی اکتبر ۲۰۲۶ را اعمال کرد و ویرایش نوامبر را ساخت و وارسی کرد. GPT-6 Astra (ChatGPT Pro mode) هر ۷۲۲ بخش را با متن انگلیسی نوامبر ۲۰۲۶ سنجید و بازبینی کرد. Gemini 4 Neon (Google, effort extra high) به‌روزرسانی به متن انگلیسی دسامبر ۲۰۲۶ را آماده کرد. ساختار کنونی: Claude Opus 5.5 (Anthropic, effort max). نسخه‌های پیشین با یادداشت‌ها و پرونده‌هایشان در شاخهٔ [archive/edition-2026-12](https://github.com/KokunoYumeto/OpenLogic-fa-ir/tree/archive/edition-2026-12) و در [انتشارها](https://github.com/KokunoYumeto/OpenLogic-fa-ir/releases) هستند.

این متن با [مجوز کریتیو کامنز ـ ارجاع ۴٫۰ بین‌المللی](https://creativecommons.org/licenses/by/4.0/deed.fa) منتشر می‌شود. [عکس‌ها](https://github.com/OpenLogicProject/photos) شرایط خود را دارند که در بخش اعتبار عکس‌ها در پایان کتاب آمده است. قلم Scheherazade با SIL Open Font License منتشر شده است (`fonts/OFL.txt`).

[ترجمه‌های دیگر](https://kokunoyumeto.github.io/OpenLogic-translations/)
'''%(pdf(REPO,'fa'),CLONE%(REPO,'fa','fa'),ENGLISH%('fa','LuaLaTeX')+EN%'[list](https://github.com/KokunoYumeto/OpenLogic-fa-ir/blob/archive/edition-2026-12/PROPOSED_CORRECTIONS_CARRIED.tsv)','https://github.com/KokunoYumeto/OpenLogic-fa-ir/blob/archive/edition-2026-12/PROPOSED_CORRECTIONS_CARRIED.tsv'),'INDEX.md':'''# پروژهٔ منطق باز به فارسی

این صفحه پرونده‌های PDF ساخته‌شده از [منبع‌های LaTeX](https://github.com/KokunoYumeto/OpenLogic-fa-ir) ترجمهٔ فارسی [Open Logic Text](https://openlogicproject.org/) را در بر دارد.

Open Logic Text به [زبان‌های بسیاری](https://builds.openlogicproject.org/locale/) در دسترس است.

## متن کامل

متن کامل همهٔ مطالب را به ترتیبی معقول و با یادداشت‌های نویسندگان در بر دارد. خودش کتاب درسی نیست، اما نشان می‌دهد پروژه چه چیزهایی دارد.

- [Open Logic Text، متن کامل](open-logic-complete-fa.pdf): پروندهٔ PDF بزرگ با همهٔ مطالب، بی‌نشانه‌های اضافه.
- [Open Logic Text، نسخهٔ اشکال‌زدایی](open-logic-debug-fa.pdf): پروندهٔ PDF بزرگ با نشانه‌هایی که پرونده‌های منبع و فرمان‌های ویژهٔ Open Logic Text را نشان می‌دهند.

ترجمه کار هوش مصنوعی است (مجموعهٔ KokunoYumeto).

---
title: 'پروژهٔ منطق باز به فارسی'
lang: fa
dir: rtl
author:
- Open Logic Project
description: |
  پرونده‌های PDF ساخته‌شده از منبع‌های LaTeX ترجمهٔ فارسی Open Logic Text
---
''','CITATION.cff':cff('متن منطق باز به فارسی','ترجمهٔ فارسی Open Logic Text، در ساختار ترجمه‌های OpenLogic. ترجمه، بازبینی و حروف‌چینی کار هوش مصنوعی است و هیچ انسانی آن را بازبینی نکرده است.',REPO,'برای استناد به این ترجمه، Open Logic Project را به عنوان نویسنده و نسخهٔ به‌کاررفته را ذکر کنید.',['OpenAI Codex, GPT-5.6 Sol and GPT-6 Astra (Ultra)']),'.gitignore':GITIGNORE,'open-logic-rtl.tex':rtl_lua('persian','fa','% قلم‌ها و جهت نوشتار متن فارسی (LuaLaTeX). متن از راست به چپ است؛ فرمول‌ها،\n% درخت‌های برهان، تابلوها، اشتقاق‌ها و نمودارها از چپ به راست‌اند.\n',FONT)}
PE='پروژهٔ منطق باز اجازهٔ استفاده از این تصویر را در مواد غیرتجاریِ\nبرگرفته از این پروژه گرفته است.'
GOE=r'\href{http://www.sub.uni-goettingen.de/en/contact/departments-a-z/departmental-and-unit-details/abteilunggruppe/handschriften-und-seltene-drucke/}{Abteilung f\"ur Handschriften und Seltene Drucke, Nieders\"achsische Staats- und Universit\"atsbibliothek G\"ottingen}'
photocredits={
'cantor-georg':r"""چهرهٔ گئورگ کانتور، اثر Otto Zeth، با اجازهٔ
\href{http://www.archiv.uni-halle.de/}{Universit\"atsarchiv,
Martin-Luther Universit\"at Halle--Wittenberg}. UAHW Rep.~40-VI, Nr.~3
Bild~102.""",
'church-alonzo':r"""آلونزو چرچ، عکس کتابخانهٔ دانشگاه پرینستون، بی‌تاریخ، عکاس ناشناس.
Alonzo Church Papers; 1924--1995, (C0948) Box~60, Folder~3.
\href{http://rbsc.princeton.edu/divisions/manuscripts-division}{Manuscripts
Division, Department of Rare Books and Special Collections, Princeton
University Library}. \copyright{} Princeton University. """+PE+r""" هر
استفادهٔ دیگری به اجازهٔ دانشگاه پرینستون نیاز دارد.""",
'gentzen-gerhard':r"""گرهارت گنتسن در حال بازی پینگ‌پنگ، با اجازهٔ Ekhart Mentzler-Trott.""",
'goedel-kurt':r"""کورت گودل، حدود ۱۹۲۵، عکاس ناشناس. از
\href{https://library.ias.edu/archives}{Shelby White and Leon Levy
Archives Center, Institute for Advanced Study}، Princeton, NJ, USA، به
امانت در کتابخانهٔ دانشگاه پرینستون:
\href{http://rbsc.princeton.edu/divisions/manuscripts-division}{Manuscript
Division, Department of Rare Books and Special Collections}, Kurt
G\"odel Papers, (C0282), Box 14b, \#110000. پروژهٔ منطق باز از مرکز
آرشیو این مؤسسه اجازهٔ استفاده از این تصویر را در مواد غیرتجاریِ
برگرفته از این پروژه گرفته است. هر استفادهٔ دیگری به اجازهٔ مرکز آرشیو
نیاز دارد.""",
'noether-emmy':"""امی نوتر، حدود ۱۹۲۲، با اجازهٔ """+GOE+r"""، Cod.\ Ms.\ D.~Hilbert~754,
Bl.~14 Nr.~73. بازسازی‌شده از اسکن اصلی به‌دست Joel Fuller.""",
'peter-rozsa':r"""روژا پتر، بی‌تاریخ، عکاس ناشناس. با اجازهٔ B\'ela Andr\'asfai.""",
'robinson-julia':r"""جولیا رابینسون، عکاس ناشناس، با اجازهٔ Neil D.~Reid. """+PE+r""" هر
استفادهٔ دیگری به اجازه نیاز دارد.""",
'russell-bertrand':r"""برتراند راسل، حدود ۱۹۰۷، با اجازهٔ William Ready Division of
Archives and Research Collections, McMaster University Library.
\href{http://www.mcmaster.ca/russdocs/russell.htm}{Bertrand Russell Archives}, Box 2, f.~4.""",
'tarski-alfred':r"""عکس گذرنامهٔ آلفرد تارسکی، ۱۹۳۹؛ بریده و بازسازی‌شده از اسکن گذرنامهٔ
تارسکی به‌دست Joel Fuller. اصل با اجازهٔ
\href{http://www.lib.berkeley.edu/libraries/bancroft-library}{Bancroft
Library, University of California, Berkeley}. Alfred Tarski Papers,
Banc MSS~84/49. """+PE+r""" هر استفادهٔ دیگری به اجازهٔ Bancroft Library
نیاز دارد.""",
'turing-alan':r"""\href{http://www.npg.org.uk/collections/search/portrait/mw63680/Alan-Mathison-Turing?}{آلن
متیسون تورینگ}، اثر Elliott \& Fry، ۲۹ مارس ۱۹۵۱، NPG x82217،
\copyright{} National Portrait Gallery, London. استفاده‌شده با
\href{http://creativecommons.org/licenses/by-nc-nd/3.0/}{مجوز کریتیو کامنز
BY-NC-ND 3.0}.""",
'zermelo-ernst':"""ارنست زرملو، حدود ۱۹۲۲، با اجازهٔ """+GOE+r"""، Cod.\ Ms.\ D.~Hilbert~754,
Bl.~6 Nr.~25.""",
}

# CREDIT_20261221: the pass of 21 Dec 2026 that took our corrections out of the translation, and the textbook's own
# texts by Gemini, named in the credits of the README
_r=files['README.md']; _k=_r.index('ترجمه، بازبینی و حروف'); _e=_r.index('\n\n',_k)
files['README.md']=_r[:_e]+' '+'در ۲۱ دسامبر ۲۰۲۶، Gemini 4 Neon (Google, effort extra high) ترجمه را با متن انگلیسی (بازبینی `0c87d6b9`) سنجید و اصلاح\u200cهایی را که ما برای متن انگلیسی پیشنهاد کرده بودیم از ترجمه بیرون آورد، تا ترجمه دوباره از متن انگلیسی پیروی کند؛ Claude Opus 5.5 (Anthropic, effort max) آن را وارسی و ادغام کرد. پیش\u200cگفتار، خلاصه\u200cهای فصل\u200cها و واژه\u200cنامهٔ کتاب درسی را Gemini 4 Neon (Google, effort extra high) ترجمه کرد.'+_r[_e:]
