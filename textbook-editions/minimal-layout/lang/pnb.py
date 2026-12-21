import re
from lang.common import *
from lang.carried import EN
babel='urdu'; REPO='OpenLogic-pnb-Arab-PK'
fonts_main='\\usepackage{mathpazo}\n'+RTLIN; fonts_short=RTLIN
title_complete='پورا متن'; title_debug='ڈیبگ نسخہ'
title_lang=r'\quad (پنجابی~/ \ollangid)'; title_rev='مصنوعی ذہانت دا ترجمہ (KokunoYumeto مجموعہ)\\\\\n'+r'نظرثانی\gitRel: \babelsublr{\gitAbbrevHash{} (\gitBranch)}\\'
FONT='''[Path=\\olfontpath,
  BoldFont=NotoNastaliqUrdu-Regular.ttf,BoldFeatures={FakeBold=1.5},
  ItalicFont=NotoNastaliqUrdu-Regular.ttf,
  BoldItalicFont=NotoNastaliqUrdu-Regular.ttf,BoldItalicFeatures={FakeBold=1.5},
  Renderer=HarfBuzz]{NotoNastaliqUrdu-Regular.ttf}'''
def keep_fonts(p): return p in ('fonts/NotoNastaliqUrdu-Regular.ttf','fonts/NotoNaskhArabic-Regular.ttf','fonts/NotoNaskhArabic-Bold.ttf','fonts/OFL.txt')
# the Naskh version (R2, script versions; fork 1, 21 Dec 2026): the same text in Noto Naskh Arabic, chosen by \OLPunjabiNaskh, which the
# drivers *-naskh.tex define before they read the main driver (as OpenLogic-ar does with \OLNotationProfile); tb7/gen/pnb_naskh.py
# writes those drivers and the INDEX and README lines
FONT_NASKH='''[Path=\\olfontpath,
  BoldFont=NotoNaskhArabic-Bold.ttf,
  ItalicFont=NotoNaskhArabic-Regular.ttf,
  BoldItalicFont=NotoNaskhArabic-Bold.ttf,
  Renderer=HarfBuzz]{NotoNaskhArabic-Regular.ttf}'''
def naskh_switch(r):
    a=''.join('  \\babelfont[urdu]{%s}%s\n'%(k,FONT) for k in ('rm','sf','tt'))
    b=''.join('  \\babelfont[urdu]{%s}%s\n'%(k,FONT_NASKH) for k in ('rm','sf','tt'))
    assert r.count(a)==1
    return r.replace(a,'  \\ifdefined\\OLPunjabiNaskh\n'+b+'  \\else\n'+a+'  \\fi\n')

B=r'((?:[^{}]|\{(?:[^{}]|\{[^{}]*\})*\})*)'
def conv(t):
    t=re.sub(r'\\addfontfeatures\{[^{}]*\}','',t)
    t=re.sub(r'\\OLPLatinParen\{'+B+r'\}',r'(\1)',t); t=re.sub(r'\\(?:OLPLatinPhrase|LR|pnbLatin|OLPCitationScope)\{'+B+r'\}',r'\1',t)
    t=re.sub(r'\\foreignlanguage\{urdu\}\{'+B+r'\}',r'\1',t)
    t=re.sub(r'\\latinfont\s*','',t); t=re.sub(r'\\OLP(?:InLTR|Compact)Tabulartrue\s*','',t)
    t=t.replace(r'>{\beginL}l<{\endL}',r'>{\begin{otherlanguage*}{english}}l<{\end{otherlanguage*}}')
    return t
def text(p,t): return conv(t)
def group(t,i,o,c):
    """the group that opens at t[i] (o) and closes at its matching c; returns the end"""
    d=0
    for j in range(i,len(t)):
        if t[j]=='\\': continue
        if t[j]==o and (j==0 or t[j-1]!='\\'): d+=1
        elif t[j]==c and t[j-1]!='\\':
            d-=1
            if d==0: return j+1
    raise ValueError(t[i:i+80])
def commands(t):
    """every \\settexttoken and \\definetoken{p} command, whole, also over several lines"""
    out=[]
    for m in re.finditer(r'^[ \t]*\\(settexttoken|definetoken)(?=\{)',t,re.M):
        i=m.end(); n=3 if m.group(1)=='settexttoken' else 3
        if m.group(1)=='definetoken' and not t.startswith('{p}',i): continue
        for k in range(n):
            while t[i] in ' \t\n': i+=1
            i=group(t,i,'{','}')
        if m.group(1)=='settexttoken':
            for k in range(2):
                j=i
                while j<len(t) and t[j] in ' \t\n': j+=1
                if j<len(t) and t[j]=='[': i=group(t,j,'[',']')
                else: break
        out.append(re.sub(r'\s*\n\s*',' ',t[m.start():i].strip()))
    return out
def config(t):
    T=[conv(x) for x in commands(t)]
    return r'''% پنجابی ترجمے دیاں اصطلاحاں۔ ایہ فائل پراجیکٹ دی open-logic-config.sty توں بعد
% پڑھی جاندی اے، تے ایہدے وچ صرف اوہ کجھ اے جیہڑا وکھرا اے۔
'''+'\n'.join(T)+r'''

% اصطلاحاں دی جمع دی ہور شکل: \pnboblique{!!{element}s}
\newcommand{\pnboblique}[1]{\begingroup
  \definetoken{p}{element}{عنصراں}%
  #1\endgroup}

% پنجابی وچ a/an ورگا حرف تے وڈے حرف نہیں: !!a{element}، !!A{element} تے
% !!^{element} سارے !!{element} نیں۔
'''+NOART+r'''
% نستعلیق وچ ترچھے حرف نہیں: زور موٹے حرفاں نال
\DeclareTextFontCommand{\pnbemphasis}{\upshape\bfseries}
\let\emph\pnbemphasis

% قاعدیاں تے صورتاں والے ثبوتاں وچ آؤن والے لفظ
\RenewDocumentCommand{\TAss}{}{مفروضہ}
\RenewDocumentCommand \indcase { s t{!} m m +m }{%
  \DeclareDocumentMacro \indfrm {#3}%
  \DeclareDocumentMacro \indfrmp {#3}%
  \DeclareDocumentMacro \indcomplex {#4}%
  \IfBooleanTF{#1}{$#3$ جوہری اے۔ }{$#3 \ident #4$۔ }%
  \IfBooleanTF{#2}{مشق۔}{#5}}

% سیٹاں دی درجہ بندی دے پڑاواں دے اصول
'''+stages(helpers('pnb'))+r'''
% منطقاں دے ناں صفحے دے سرے اُتے نہیں بدلدے (G2i، G2I نہیں)
'''+NOCASE+r'''
% نستعلیق لئی سطراں وچ ودھ تھاں، تے سطراں وچ تھوڑی لچک؛ نسخ والے نسخے (\OLPunjabiNaskh) وچ گھٹ
\ifdefined\OLPunjabiNaskh\linespread{1.25}\else\linespread{1.65}\fi
% Nastaliq letters stand taller than the space for the running head
% (up to 44.5pt against 12pt): that space grows upwards, so the head and
% the text keep their places
\AtBeginDocument{\addtolength{\topmargin}{-33pt}\addtolength{\headheight}{33pt}}
\setlength{\emergencystretch}{3em}
'''
# the texts of the textbooks' title and copyright pages (added to min/pnb on 21 Dec 2026 for the seven textbooks; kept in
# lang/pnb_locale_tail.sty so that mkloc.py reproduces the committed file; fork 1, 21 Dec 2026 ~22:0x UTC)
TAIL=open('F:/olp_lang_20261220/lang/pnb_locale_tail.sty',encoding='utf-8').read()
def locale(t,names):
    return _locale(t,names)+TAIL
def _locale(t,names):
    c=old('pnb','open-logic-config.sty').decode('utf-8-sig').replace('\r\n','\n')
    cap='\n'.join(x for x in c.split('\n') if x.startswith(r'\setlocalecaption'))+'\n'
    return '% پنجابی ترجمے دے پکے متن\n\n'+cap+ensure(babel)+'\n'+names+r'''
% سرنامے والے صفحے اُتے لائسنس والی سطر
\renewcommand*{\ollicensetext}[3]
  {\textit{#1} --- #2۔ لائسنس: #3۔}
% صفحے دے تھلے لائسنس والی سطر انگریزی اے تے کھبے توں سجے لکھی جاندی اے
\renewcommand*{\olshortlicensetext}[1]
  {\babelsublr{\textit{\href{\OLTlinkname}{\jobname}}
  \ifgitinfo\ by #1 /
  \href{http://creativecommons.org/licenses/by/4.0/}{CC--BY}.}}
'''
latexmkrc=latexmkrc(4,'pnb','پورے متن، درسی کتاباں تے حصیاں لئی latexmk دیاں ترتیباں','زبان دا کوڈ PDF دے ناں وچ جوڑیا جاندا اے: open-logic-complete-pnb.pdf','درسی کتاباں دیاں اصطلاحاں دی لسٹ')
makefile=makefile('pnb','Punjabi',4,'حصے، باب تے ذیلی حصے','Git نظرثانی')
L='https://github.com/KokunoYumeto/OpenLogic-pnb-Arab-PK/blob/archive/edition-2026-12/PROPOSED_CORRECTIONS_CARRIED.tsv'
README='''# اوپن لاجک متن پنجابی وچ

ایہ ریپوزٹری [Open Logic Text](https://openlogicproject.org/) دا پنجابی (شاہ مکھی) ترجمہ اے۔ Open Logic Text منطق دی اک کھلی درسی کتاب اے جیہڑی وکھرے وکھرے حصیاں توں بنی اے۔ ایہدے موضوع: سیٹ، تعلق، فنکشن؛ قضیاتی منطق تے پہلے درجے دی منطق؛ نمونیاں دا نظریہ؛ قابلِ حسابیت؛ ٹیورنگ مشیناں؛ نامکملیت؛ دوجے درجے دی منطق؛ لامبڈا کیلکولس؛ کئی قدراں والی منطق، نارمل امکانی منطقاں، وجدانیت پسند منطق تے خلافِ واقعہ شرطیے؛ ثبوت دا نظریہ؛ سیٹ نظریہ؛ طریقے؛ تاریخ۔

**[پورا متن (PDF)](%s)**

## تیاری

ایہ ریپوزٹری OpenLogic دے ترجمیاں دی بنتر اُتے چلدی اے ([LOCALIZATION.md](https://github.com/OpenLogicProject/OpenLogic/blob/master/locale/LOCALIZATION.md)): ایس ریپوزٹری نوں OpenLogic دے اندر `locale/pnb` دے ناں نال کلون کرو۔ LuaLaTeX تے latexmk لوڑیندے نیں۔ `latexmkrc` LuaLaTeX ورتدی اے تے PDF دے ناں وچ `-pnb` جوڑدی اے۔ نستعلیق فونٹ (Noto Nastaliq Urdu) `fonts/` وچ اے، تے فونٹاں تے سجے توں کھبے لکھن دیاں ترتیباں `open-logic-rtl.tex` وچ نیں۔

```sh
%s
```

آخری دو سطراں اک باب تیار کردیاں نیں۔ ہر حصہ ایسے طرح تیار ہو سکدا اے۔

%s

## درستگیاں

`content/` دیاں فائلاں دی درستگی لئی پل ریکویسٹ (*pull request*) بھیجو۔ اصطلاحاں لئی [TERMS.tsv](TERMS.tsv) ویکھو تے اک *issue* درج کرو: «اصطلاح X دا ترجمہ Y ہونا چاہیدا اے»۔

ایس ترجمے وچ ہالے وی بہت ساریاں اوہ درستگیاں شامل نیں جیہڑیاں اسیں انگریزی متن لئی تجویز کیتیاں سن تے جیہڑیاں ہالے اوہدے وچ نہیں آئیاں۔ ایہ درستگیاں متن وچوں کڈھیاں جا رہیاں نیں؛ [ایہناں دی لسٹ](%s) آرکائیو برانچ وچ اے۔

## شکریہ تے لائسنس

انگریزی متن [Open Logic Project](https://openlogicproject.org/) تے اوہدے حصے داراں دا لکھیا ہویا اے۔ ہر حصے دا ماخذ `content/` دیاں فائلاں وچ دتا گیا اے۔

ترجمہ، نظرثانی تے ٹائپ سیٹنگ مصنوعی ذہانت دا کم اے (KokunoYumeto مجموعہ)؛ کسے انسان نے ایہدی نظرثانی نہیں کیتی۔ ترجمہ GPT-5.6 Sol، GPT-6 Sol تے GPT-6.1 Sol نے OpenAI Codex وچ (reasoning effort ultra) کیتا۔ نومبر 2026 دیاں انگریزی تبدیلیاں GPT-6 Astra (ChatGPT Pro mode) نے شامل کیتیاں۔ انگریزی متن دے `a699128f` نسخے نال ہم آہنگی تے ٹائپ سیٹنگ دیاں درستگیاں Gemini 4 Neon (Google, effort extra high) نے کیتیاں۔ ٹائپ سیٹنگ دیاں ہور درستگیاں تے پچھلی ریلیز Claude Opus 5.5 (Anthropic, effort high) نے تیار کیتی، تے رابطہ تے نظرثانی Claude Opus 5.5 (Anthropic, effort max) نے کیتی۔ OpenLogic دے ترجمیاں دی بنتر وچ موجودہ شکل: Claude Opus 5.5 (Anthropic, effort max)۔ پچھلے نسخے، اپنے نوٹاں تے فائلاں سمیت، [archive/edition-2026-12](https://github.com/KokunoYumeto/OpenLogic-pnb-Arab-PK/tree/archive/edition-2026-12) برانچ تے [ریلیزاں](https://github.com/KokunoYumeto/OpenLogic-pnb-Arab-PK/releases) وچ نیں۔

ایہ متن [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/) لائسنس ہیٹھ چھپدا اے۔ [تصویراں](https://github.com/OpenLogicProject/photos) دیاں اپنیاں شرطاں نیں، جیہڑیاں کتاب دے اخیر وچ تصویراں دے حوالیاں وچ دتیاں گئیاں نیں۔ Noto Nastaliq Urdu فونٹ SIL Open Font License ہیٹھ اے (`fonts/OFL.txt`)۔

[ہور ترجمے](https://kokunoyumeto.github.io/OpenLogic-translations/)
'''%(pdf(REPO,'pnb'),CLONE%(REPO,'pnb','pnb'),ENGLISH%('pnb','LuaLaTeX')+EN%('[list](%s)'%L),L)
INDEX='''# اوپن لاجک پراجیکٹ پنجابی وچ

ایس صفحے اُتے اوہ PDF فائلاں نیں جیہڑیاں [Open Logic Text](https://openlogicproject.org/) دے پنجابی ترجمے دے [LaTeX ماخذاں](https://github.com/KokunoYumeto/OpenLogic-pnb-Arab-PK) توں تیار کیتیاں گئیاں نیں۔

Open Logic Text [کئی زباناں](https://builds.openlogicproject.org/locale/) وچ ملدا اے۔

## پورا متن

پورے متن وچ سارا مواد اک مناسب ترتیب نال، لکھاریاں دے نوٹاں سمیت، موجود اے۔ ایہ آپ درسی کتاب نہیں، پر ایہ وکھاندا اے کہ پراجیکٹ وچ کیہ کجھ اے۔

- [Open Logic Text، پورا متن](open-logic-complete-pnb.pdf): سارے مواد والی اک وڈی PDF فائل، بغیر ودھو نشاناں دے۔
- [Open Logic Text، ڈیبگ نسخہ](open-logic-debug-pnb.pdf): اک وڈی PDF فائل، اوہناں نشاناں سمیت جیہڑے ماخذ فائلاں تے Open Logic Text دیاں خاص کمانڈاں وکھاندے نیں۔

ترجمہ مصنوعی ذہانت دا کم اے (KokunoYumeto مجموعہ)۔

---
title: 'اوپن لاجک پراجیکٹ پنجابی وچ'
lang: pnb
dir: rtl
author:
- Open Logic Project
description: |
  Open Logic Text دے پنجابی ترجمے دے LaTeX ماخذاں توں تیار کیتیاں PDF فائلاں
---
'''
files={'README.md':README,'INDEX.md':INDEX,'CITATION.cff':cff('اوپن لاجک متن پنجابی وچ','Open Logic Text دا پنجابی (شاہ مکھی) ترجمہ، OpenLogic دے ترجمیاں دی بنتر وچ۔ ترجمہ، نظرثانی تے ٹائپ سیٹنگ مصنوعی ذہانت دا کم اے؛ کسے انسان نے ایہدی نظرثانی نہیں کیتی۔',REPO,'ایس ترجمے دا حوالہ دین لئی Open Logic Project نوں لکھاری دے طور تے، تے ورتیا گیا نسخہ لکھو۔',['OpenAI Codex, GPT-5.6 Sol, GPT-6 Sol and GPT-6.1 Sol (Ultra)']),'.gitignore':GITIGNORE,'open-logic-rtl.tex':naskh_switch(rtl_lua('urdu','ur','% پنجابی متن دے فونٹ تے لکھن دا رخ (LuaLaTeX)۔ متن سجے توں کھبے اے؛ فارمولے،\n% ثبوت دے رکھ، جدول تے تصویراں کھبے توں سجے نیں۔\n',FONT))}
PE='اوپن لاجک پروجیکٹ نوں ایہ تصویر پروجیکٹ توں بنن والے غیر تجارتی مواد وچ ورتن\nدی اجازت ملی اے۔'
GOE=r'\href{http://www.sub.uni-goettingen.de/en/contact/departments-a-z/departmental-and-unit-details/abteilunggruppe/handschriften-und-seltene-drucke/}{Abteilung f\"ur Handschriften und Seltene Drucke, Nieders\"achsische Staats- und Universit\"atsbibliothek G\"ottingen}'
photocredits={
'cantor-georg':r"""گیورگ کانتور دی تصویر، Otto Zeth دی بنائی ہوئی،
\href{http://www.archiv.uni-halle.de/}{Universit\"atsarchiv,
Martin-Luther Universit\"at Halle--Wittenberg} دی مہربانی نال۔ UAHW Rep.~40-VI, Nr.~3
Bild~102۔""",
'church-alonzo':r"""الونزو چرچ، پرنسٹن یونیورسٹی لائبریری دی تصویر؛ تاریخ تے فوٹوگرافر نامعلوم۔
Alonzo Church Papers; 1924--1995, (C0948) Box~60, Folder~3.
\href{http://rbsc.princeton.edu/divisions/manuscripts-division}{Manuscripts
Division, Department of Rare Books and Special Collections, Princeton
University Library}. \copyright{} Princeton University. """+PE+r""" کسے
ہور ورتن لئی پرنسٹن یونیورسٹی دی اجازت لوڑیندی اے۔""",
'gentzen-gerhard':r"""گیرہارٹ گینٹسن ٹیبل ٹینس کھیڈدے ہوئے، Ekhart Mentzler-Trott دی مہربانی نال۔""",
'goedel-kurt':r"""کرٹ گوڈل، لگ بھگ 1925، فوٹوگرافر نامعلوم۔
\href{https://library.ias.edu/archives}{Shelby White and Leon Levy
Archives Center, Institute for Advanced Study}، Princeton, NJ, USA توں، جیہڑی
پرنسٹن یونیورسٹی لائبریری کول امانت اے:
\href{http://rbsc.princeton.edu/divisions/manuscripts-division}{Manuscript
Division, Department of Rare Books and Special Collections}, Kurt
G\"odel Papers, (C0282), Box 14b, \#110000. اوپن لاجک پروجیکٹ نوں آرکائیو
سینٹر ولوں ایہ تصویر پروجیکٹ توں بنن والے غیر تجارتی مواد وچ ورتن دی اجازت
ملی اے۔ کسے ہور ورتن لئی آرکائیو سینٹر دی اجازت لوڑیندی اے۔""",
'noether-emmy':"""ایمی نوئتر، لگ بھگ 1922، """+GOE+r""" دی مہربانی نال، Cod.\ Ms.\ D.~Hilbert~754,
Bl.~14 Nr.~73۔ اصل سکین توں Joel Fuller نے بحال کیتی۔""",
'peter-rozsa':r"""روژا پیتر؛ تاریخ تے فوٹوگرافر نامعلوم۔ B\'ela Andr\'asfai دی مہربانی نال۔""",
'robinson-julia':r"""جولیا رابنسن، فوٹوگرافر نامعلوم، Neil D.~Reid دی مہربانی نال۔ """+PE+r""" کسے
ہور ورتن لئی اجازت لوڑیندی اے۔""",
'russell-bertrand':r"""برٹرینڈ رسل، لگ بھگ 1907، William Ready Division of
Archives and Research Collections, McMaster University Library دی مہربانی نال۔
\href{http://www.mcmaster.ca/russdocs/russell.htm}{Bertrand Russell Archives}, Box 2, f.~4۔""",
'tarski-alfred':r"""الفریڈ تارسکی دے پاسپورٹ دی تصویر، 1939؛ تارسکی دے پاسپورٹ دے سکین توں
Joel Fuller نے کٹی تے بحال کیتی۔ اصل
\href{http://www.lib.berkeley.edu/libraries/bancroft-library}{Bancroft
Library, University of California, Berkeley} دی مہربانی نال۔ Alfred Tarski Papers,
Banc MSS~84/49۔ """+PE+r""" کسے ہور ورتن لئی Bancroft Library دی اجازت لوڑیندی اے۔""",
'turing-alan':r"""\href{http://www.npg.org.uk/collections/search/portrait/mw63680/Alan-Mathison-Turing?}{ایلن
میتھیسن ٹیورنگ}، Elliott \& Fry، 29 مارچ 1951، NPG x82217،
\copyright{} National Portrait Gallery, London۔
\href{http://creativecommons.org/licenses/by-nc-nd/3.0/}{کریئیٹو کامنز
BY-NC-ND 3.0 لائسنس} ہیٹھ ورتی گئی۔""",
'zermelo-ernst':"""ایرنسٹ زرمَیلو، لگ بھگ 1922، """+GOE+r""" دی مہربانی نال، Cod.\ Ms.\ D.~Hilbert~754,
Bl.~6 Nr.~25۔""",
}

# CREDIT_20261221: the pass of 21 Dec 2026 that took our corrections out of the translation (and, where Gemini wrote them,
# the textbook's own texts), named in the credits of the README
_r=files['README.md']; _k=_r.index('ترجمہ، نظرثانی تے ٹائپ سیٹنگ مصنوعی ذہانت دا کم اے'); _e=_r.index('\n\n',_k)
files['README.md']=_r[:_e]+' '+'20 تے 21 دسمبر 2026 نوں Gemini 4 Neon (Google, effort extra high) نے ترجمے نوں انگریزی متن (نظرثانی `0c87d6b9`) نال ملایا تے اوہ درستگیاں ترجمے وچوں کڈھ دتیاں جیہڑیاں اسیں انگریزی متن لئی تجویز کیتیاں سن، ایس لئی ترجمہ مڑ انگریزی متن دے مطابق اے؛ Claude Opus 5.5 (Anthropic, effort max) نے ایہ جانچیا تے شامل کیتا۔ درسی کتاب دا دیباچہ، بابواں دے خلاصے تے اصطلاحاں دی فرہنگ Gemini 4 Neon (Google, effort extra high) نے ترجمہ کیتے۔'+_r[_e:]

# the complete text: a display of several lines may break across pages (in Nastaliq the proof of Loeb's theorem,
# twelve lines of align, is taller than the page; 21 Dec 2026)
DISPLAYBREAKS = True
files['fonts/OFL.txt']=old('pnb','fonts/OFL.txt').decode('utf-8').replace(
    'Copyright 2022 The Noto Project Authors (https://github.com/notofonts/nastaliq)\n',
    'Copyright 2022 The Noto Project Authors (https://github.com/notofonts/nastaliq)\n'
    'Copyright 2022 The Noto Project Authors (https://github.com/notofonts/arabic)\n',1)
assert 'notofonts/arabic' in files['fonts/OFL.txt']

# Since the second passes of 20-21 Dec 2026 the text carries none of our proposals: the README sentences that said so are dropped
from lang.carried import drop
files['README.md']=drop(files['README.md'])

# The label of the start arrow in the state diagrams, in this edition's word (21 Dec 2026)
START_LABEL='% مشین دیاں تصویراں وچ شروع والی حالت دے تیر اُتے لکھیا لفظ\n\\AtBeginDocument{\\tikzset{initial text/.try=شروع}}'
_config_before_start=config
def config(t): return _config_before_start(t).rstrip('\n')+'\n\n'+START_LABEL+'\n'
