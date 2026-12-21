import re
from lang.common import *
from lang.carried import EN
babel='arabic'; REPO='OpenLogic-ar'
fonts_main='\\usepackage{mathpazo}\n'+RTLIN; fonts_short=RTLIN
title_complete='النص الكامل'; title_debug='نسخة التنقيح'
title_lang=r'\quad (العربية~/ \ollangid)'; title_rev='ترجمة بالذكاء الاصطناعي (مجموعة KokunoYumeto)\\\\\n'+r'المراجعة\gitRel: \babelsublr{\gitAbbrevHash{} (\gitBranch)}\\'
FONT='''[Path=\\olfontpath,
  BoldFont=Scheherazade-Bold.ttf,
  ItalicFont=Scheherazade-Regular.ttf,ItalicFeatures={FakeSlant=.15},
  BoldItalicFont=Scheherazade-Bold.ttf,BoldItalicFeatures={FakeSlant=.15},
  Renderer=Node,Scale=1.08]{Scheherazade-Regular.ttf}'''
def keep_fonts(p): return False
binary={'fonts/'+f:old('ar','fonts/scheherazade-2.100/'+f) for f in('Scheherazade-Regular.ttf','Scheherazade-Bold.ttf','OFL.txt')}
B=r'((?:[^{}]|\{(?:[^{}]|\{[^{}]*\})*\})*)'
def text(p,t):
    t=re.sub(r'\\OLPLatinParen\{'+B+r'\}',r'(\1)',t); t=re.sub(r'\\OLPLatinPhrase\{'+B+r'\}',r'\1',t)
    t=re.sub(r'\\foreignlanguage\{arabic\}\{'+B+r'\}',r'\1',t)
    return t
def config(t):
    T=[x for x in t.split('\n') if re.match(r'\\settexttoken\b',x)]
    return r'''% مصطلحات الترجمة العربية. يُقرأ هذا الملف بعد open-logic-config.sty الخاص
% بالمشروع، ولا يحتوي إلا على ما يختلف عنه.
'''+'\n'.join(T)+r'''

% لا تستعمل العربية أداة تنكير تقابل a/an، ولا حروفًا كبيرة: !!a{element}
% و!!A{element} و!!^{element} كلها هي !!{element}.
\makeatletter
\RenewDocumentCommand \@printtoken { t^ ta m !ts } {%
  \IfBooleanTF {#4}{\printtoken{p}{#3}}{\printtoken{s}{#3}}}
\makeatother

% كلمات ترد في القواعد وفي البراهين بالحالات
\RenewDocumentCommand{\TAss}{}{افتراض}
'''+indcase('ذرية','مسألة.')+r'''
% مبادئ مراحل تراتب المجموعات
'''+stages(helpers('ar'))+r'''
% لا تتغير أسماء المنطقات في رؤوس الصفحات (G2i لا G2I)
'''+NOCASE+r'''
% التنضيد: قدر يسير من المرونة في الأسطر
\setlength{\emergencystretch}{3em}
'''
def locale(t,names):
    cap='\n'.join(x for x in t.split('\n') if x.startswith(r'\setlocalecaption'))+'\n'
    lic=t[t.index(r'\renewcommand*{\ollicensetext}'):t.index('% Keep the repository URL')]
    lic=lic.replace('بخطي Baskervald X وNimbus Sans','بخطي Scheherazade وTeX Gyre Pagella')
    i=lic.index(r'\renewcommand*{\olshortlicensetext}'); j=lic.index(r'\renewcommand*{\oluselicensetext}')
    lic=lic[:i]+r'''\renewcommand*{\olshortlicensetext}[1]
  {\babelsublr{\textit{\href{\OLTlinkname}{\jobname}} \ifgitinfo}، من إعداد
  \babelsublr{#1 / \href{http://creativecommons.org/licenses/by/4.0/}{CC--BY}}.}
'''+lic[j:]
    return '% النصوص الثابتة للترجمة العربية\n\n'+cap+ensure(babel)+'\n'+names+'\n% نصوص الترخيص والغلاف والصفحات الأولى\n'+lic.strip('\n')+'\n'
latexmkrc=latexmkrc(4,'ar','إعدادات latexmk للنص الكامل والكتب الدراسية والأقسام','يُضاف رمز اللغة إلى اسم ملف PDF: open-logic-complete-ar.pdf','مسرد الكتب الدراسية')
makefile=makefile('ar','Arabic',4,'الأقسام والفصول والأقسام الفرعية','مراجعة Git')
L='https://github.com/KokunoYumeto/OpenLogic-ar/blob/archive/edition-2026-12/PROPOSED_CORRECTIONS_CARRIED.tsv'
README='''# نص المنطق المفتوح بالعربية

هذا المستودع ترجمة عربية (العربية الفصحى المعاصرة) لـ[Open Logic Text](https://openlogicproject.org/)، وهو كتاب جامعي مفتوح في المنطق، مقسَّم إلى وحدات، موجَّه إلى الطلاب الذين درسوا مقررًا تمهيديًّا في المنطق الصوري. موضوعاته: المجموعات والعلاقات والدوال؛ منطق القضايا ومنطق الرتبة الأولى؛ نظرية النماذج؛ قابلية الحساب؛ آلات تورنغ؛ عدم الاكتمال؛ منطق الرتبة الثانية؛ حساب لامبدا؛ المنطق المتعدد القيم والمنطقات الجهية والمنطق الحدسي والشرطيات المخالفة للواقع؛ نظرية البرهان؛ نظرية المجموعات؛ المناهج؛ التاريخ.

**[تنزيل النص الكامل (PDF)](%s)**

وللعربية الكلاسيكية فرع خاص في هذا المستودع: [`ar-classical`](https://github.com/KokunoYumeto/OpenLogic-ar/tree/ar-classical).

## البناء

يتبع هذا المستودع بنية ترجمات OpenLogic ([LOCALIZATION.md](https://github.com/OpenLogicProject/OpenLogic/blob/master/locale/LOCALIZATION.md)): انسخه باسم `locale/ar` داخل مستودع OpenLogic. يلزم توزيع حديث من TeX فيه LuaLaTeX وlatexmk. يختار ملف `latexmkrc` محرّك LuaLaTeX ويضيف `-ar` إلى أسماء ملفات PDF. الخط العربي في `fonts/`، والخطوط وإعدادات الكتابة من اليمين إلى اليسار في `open-logic-rtl.tex`.

```sh
%s
```

يبني السطران الأخيران فصلًا واحدًا. ويمكن بناء أي قسم أو جزء بالطريقة نفسها.

%s

## التصحيحات

أرسل تصحيحات النص طلبات دمج (*pull request*) لملفات `content/`. وإن رأيت أن مصطلحًا ينبغي أن يُترجم على نحو آخر فافتح مسألة (*issue*): «ينبغي أن يُترجم X بـY». المصطلحات في [TERMS.tsv](TERMS.tsv). وفي النص العربي تُكتب المصطلحات مباشرة، لا بأوامر `!!{…}`.

ما زالت هذه الترجمة تحتوي على بعض التصحيحات التي اقترحناها للنص الإنجليزي ولم تدخل فيه بعد (طلبات الدمج 470 إلى 484 وغيرها). ونحن نُخرجها من النص؛ و[قائمتها](%s) في فرع الأرشيف.

## الشكر والترخيص

النص الأصلي من تأليف [Open Logic Project](https://openlogicproject.org/) والمساهمين فيه. ويُذكر مصدر كل قسم في ملفات `content/`.

الترجمة والمراجعة والتنضيد من عمل الذكاء الاصطناعي (مجموعة KokunoYumeto)، ولم يراجعها أي إنسان. ترجم النصَّ GPT-5.6 Sol في OpenAI Codex (reasoning effort ultra). ووثّق GPT-6 Sol في OpenAI Codex (reasoning effort ultra) اختيارات الترجمة. وقابل GPT-6.1 Sol في OpenAI Codex (reasoning effort ultra) الترجمة بالنص الإنجليزي وصحّح موضعين في قواعد المكمّمات. وترجم GPT-6 Astra (ChatGPT Pro mode) تغييرات النص الإنجليزي في نوفمبر 2026، ثم قابل الترجمة بالنص الإنجليزي وأعاد المواضع التي خالفته إلى ما يوافقه. ودمج Claude Opus 5.5 (Anthropic, effort max) تحديث نوفمبر 2026 وتحقّق منه. وأعدّ Gemini 4 Neon (Google, effort extra high) التحديث إلى المراجعة `a699128f` من النص الإنجليزي. البنية الحالية: Claude Opus 5.5 (Anthropic, effort max). والنسخ السابقة بملاحظاتها وملفاتها في الفرع [archive/edition-2026-12](https://github.com/KokunoYumeto/OpenLogic-ar/tree/archive/edition-2026-12) وفي [الإصدارات](https://github.com/KokunoYumeto/OpenLogic-ar/releases).

يُنشر هذا النص بموجب [رخصة المشاع الإبداعي: نَسْبُ المُصنَّف 4.0 الدولية](https://creativecommons.org/licenses/by/4.0/deed.ar). و[للصور](https://github.com/OpenLogicProject/photos) شروطها الخاصة، وهي مذكورة في قسم مصادر الصور في آخر الكتاب. وخط Scheherazade منشور بموجب SIL Open Font License (`fonts/OFL.txt`).

[ترجمات أخرى](https://kokunoyumeto.github.io/OpenLogic-translations/)
'''%(pdf(REPO,'ar'),CLONE%(REPO,'ar','ar'),ENGLISH%('ar','LuaLaTeX')+EN%('[list](%s)'%L),L)
INDEX='''# مشروع المنطق المفتوح بالعربية

تجمع هذه الصفحة ملفات PDF المبنية من [مصادر LaTeX](https://github.com/KokunoYumeto/OpenLogic-ar) للترجمة العربية لـ[Open Logic Text](https://openlogicproject.org/).

يتوفر Open Logic Text [بلغات كثيرة](https://builds.openlogicproject.org/locale/).

## النص الكامل

يضم النص الكامل كل المواد بترتيب معقول، مع ملاحظات المؤلفين. وهو ليس كتابًا دراسيًّا في ذاته، لكنه يبيّن ما يحتويه المشروع.

- [Open Logic Text، النص الكامل](open-logic-complete-ar.pdf): ملف PDF كبير فيه كل المواد، بلا علامات إضافية.
- [Open Logic Text، نسخة التنقيح](open-logic-debug-ar.pdf): ملف PDF كبير فيه علامات تبيّن ملفات المصدر وأوامر Open Logic Text الخاصة.

الترجمة من عمل الذكاء الاصطناعي (مجموعة KokunoYumeto).

---
title: 'مشروع المنطق المفتوح بالعربية'
lang: ar
dir: rtl
author:
- Open Logic Project
description: |
  ملفات PDF المبنية من مصادر LaTeX للترجمة العربية لـOpen Logic Text
---
'''
files={'README.md':README,'INDEX.md':INDEX,'CITATION.cff':cff('نص المنطق المفتوح بالعربية','ترجمة عربية لـOpen Logic Text، في بنية ترجمات OpenLogic. الترجمة والمراجعة والتنضيد من عمل الذكاء الاصطناعي، ولم يراجعها أي إنسان.',REPO,'للاستشهاد بهذه الترجمة اذكر Open Logic Project مؤلفًا، واذكر النسخة المستعملة.',['OpenAI Codex, GPT-5.6 Sol (Ultra)']),'.gitignore':GITIGNORE,'open-logic-rtl.tex':rtl_lua('arabic','ar','% خطوط النص العربي واتجاه الكتابة (LuaLaTeX). النص من اليمين إلى اليسار؛ والصيغ\n% وأشجار البرهان والجداول والاشتقاقات والرسوم من اليسار إلى اليمين.\n',FONT)}
PE='حصل مشروع المنطق المفتوح على إذن باستعمال هذه الصورة في المواد غير التجارية\nالمشتقة من المشروع.'
GOE=r'\href{http://www.sub.uni-goettingen.de/en/contact/departments-a-z/departmental-and-unit-details/abteilunggruppe/handschriften-und-seltene-drucke/}{Abteilung f\"ur Handschriften und Seltene Drucke, Nieders\"achsische Staats- und Universit\"atsbibliothek G\"ottingen}'
photocredits={
'cantor-georg':r"""صورة غيورغ كانتور بريشة Otto Zeth، بإذن من
\href{http://www.archiv.uni-halle.de/}{Universit\"atsarchiv,
Martin-Luther Universit\"at Halle--Wittenberg}. UAHW Rep.~40-VI, Nr.~3
Bild~102.""",
'church-alonzo':r"""ألونزو تشرش، صورة من مكتبة جامعة برنستون، غير مؤرخة، والمصوّر مجهول.
Alonzo Church Papers; 1924--1995, (C0948) Box~60, Folder~3.
\href{http://rbsc.princeton.edu/divisions/manuscripts-division}{Manuscripts
Division, Department of Rare Books and Special Collections, Princeton
University Library}. \copyright{} Princeton University. """+PE+r""" وأي
استعمال آخر يحتاج إلى إذن من جامعة برنستون.""",
'gentzen-gerhard':r"""غيرهارد غنتسن يلعب كرة الطاولة، بإذن من Ekhart Mentzler-Trott.""",
'goedel-kurt':r"""كورت غودل، نحو 1925، والمصوّر مجهول. من
\href{https://library.ias.edu/archives}{Shelby White and Leon Levy
Archives Center, Institute for Advanced Study}، Princeton, NJ, USA، وهي
معارة إلى مكتبة جامعة برنستون:
\href{http://rbsc.princeton.edu/divisions/manuscripts-division}{Manuscript
Division, Department of Rare Books and Special Collections}, Kurt
G\"odel Papers, (C0282), Box 14b, \#110000. حصل مشروع المنطق المفتوح من
مركز الأرشيف على إذن باستعمال هذه الصورة في المواد غير التجارية المشتقة
من المشروع. وأي استعمال آخر يحتاج إلى إذن من مركز الأرشيف.""",
'noether-emmy':"""إيمي نويثر، نحو 1922، بإذن من """+GOE+r"""، Cod.\ Ms.\ D.~Hilbert~754,
Bl.~14 Nr.~73. رمّمها Joel Fuller عن المسح الأصلي.""",
'peter-rozsa':r"""روزا بيتر، غير مؤرخة، والمصوّر مجهول. بإذن من B\'ela Andr\'asfai.""",
'robinson-julia':r"""جوليا روبنسون، والمصوّر مجهول، بإذن من Neil D.~Reid. """+PE+r""" وأي
استعمال آخر يحتاج إلى إذن.""",
'russell-bertrand':r"""برتراند راسل، نحو 1907، بإذن من William Ready Division of
Archives and Research Collections, McMaster University Library.
\href{http://www.mcmaster.ca/russdocs/russell.htm}{Bertrand Russell Archives}, Box 2, f.~4.""",
'tarski-alfred':r"""صورة جواز سفر ألفرد تارسكي، 1939؛ اقتطعها Joel Fuller من مسح جواز
سفر تارسكي ورمّمها. والأصل بإذن من
\href{http://www.lib.berkeley.edu/libraries/bancroft-library}{Bancroft
Library, University of California, Berkeley}. Alfred Tarski Papers,
Banc MSS~84/49. """+PE+r""" وأي استعمال آخر يحتاج إلى إذن من Bancroft Library.""",
'turing-alan':r"""\href{http://www.npg.org.uk/collections/search/portrait/mw63680/Alan-Mathison-Turing?}{آلان
ماثيسون تورنغ}، بعدسة Elliott \& Fry، 29 مارس 1951، NPG x82217،
\copyright{} National Portrait Gallery, London. مستعملة بموجب
\href{http://creativecommons.org/licenses/by-nc-nd/3.0/}{رخصة المشاع الإبداعي
BY-NC-ND 3.0}.""",
'zermelo-ernst':"""إرنست زيرميلو، نحو 1922، بإذن من """+GOE+r"""، Cod.\ Ms.\ D.~Hilbert~754,
Bl.~6 Nr.~25.""",
}

# Eastern (Machrek) digits in formulas, a reader for those who write them (the user, 21 Dec 2026: the variants serve readers with
# different needs and are all kept). Ported on 21 Dec 2026 by fork 1 from the former main (archive/edition-2026-12, a13be679): the
# notation profile, its digit font (an OFL derivative of XITS Math 1.302, made there by build/make_machrek_digit_font.py; provenance in
# fonts/OpenLogicMachrekDigits-PROVENANCE.json) and the driver. The profile changes only how the digits of formulas look: the source keeps
# 0-9 and formulas stay left to right. Only the *-machrek drivers load it, so the international books are unchanged.
binary['fonts/OpenLogicMachrekDigits-Regular.otf']=old('ar','fonts/OpenLogicMachrekDigits-Regular.otf')
binary['fonts/OpenLogicMachrekDigits-OFL.txt']=old('ar','fonts/vendor/xits-1.302/OFL.txt')
files['fonts/OpenLogicMachrekDigits-PROVENANCE.json']=old('ar','evidence/notation/MACHREK_DIGIT_FONT_PROVENANCE.json').decode('utf-8').replace('\r\n','\n')
_profile=old('ar','open-logic-notation-profile-ar.tex').decode('utf-8').replace('\r\n','\n')
assert _profile.count('"[fonts/OpenLogicMachrekDigits-Regular.otf]')==3
files['open-logic-notation-profile-ar.tex']=_profile.replace('"[fonts/OpenLogicMachrekDigits-Regular.otf]',
    '"[\\olfontpath OpenLogicMachrekDigits-Regular.otf]')
# the digits font by the absolute path that open-logic-rtl.tex computes (\olfontpath): luaotfload does not find
# "[../../../../locale/ar/fonts/...]" from the textbook's folder, and the textbook then stops with "cannot find
# file ''" (21 Dec 2026)
files['open-logic-complete-machrek.tex']=r'''% النص الكامل بأرقام المشرق (٠–٩) في الصيغ: يختار هذا الملف ملف الترميز
% open-logic-notation-profile-ar.tex ثم يقرأ open-logic-complete.tex. يبقى المصدر بالأرقام 0–9.
\def\OLNotationProfile{machrek}
\input{open-logic-complete.tex}
'''
VARIANTS={'machrek':('الكتاب الدراسي بأرقام المشرق (٠–٩) في الصيغ', r'\def\OLNotationProfile{machrek}','بأرقام المشرق (٠–٩) في الصيغ')}
_DL='https://github.com/KokunoYumeto/OpenLogic-ar/releases/latest/download/'
_r=files['README.md']; _a='**[تنزيل النص الكامل (PDF)]('+_DL+'open-logic-complete-ar.pdf)**'; assert _r.count(_a)==1
files['README.md']=_r.replace(_a,_a+'\n\n[النص الكامل بأرقام المشرق (٠–٩) في الصيغ (PDF)]('+_DL+'open-logic-complete-machrek-ar.pdf)')
_i=files['INDEX.md']; _a='- [Open Logic Text، نسخة التنقيح](open-logic-debug-ar.pdf): ملف PDF كبير فيه علامات تبيّن ملفات المصدر وأوامر Open Logic Text الخاصة.\n'; assert _i.count(_a)==1
files['INDEX.md']=_i.replace(_a,_a+'- [Open Logic Text، النص الكامل بأرقام المشرق (٠–٩) في الصيغ]('+_DL+'open-logic-complete-machrek-ar.pdf): النص الكامل نفسه، والأرقام في صيغه بأرقام المشرق.\n')
_config_international=config
def config(t):
    return _config_international(t)+r'''
% أرقام المشرق في الصيغ: ملفات التشغيل *-machrek تعرّف \OLNotationProfile، فيُقرأ ملف الترميز.
% وبدونه تبقى الأرقام الدولية 0–9 كما هي.
\ifdefined\OLNotationProfile
  \AddToHook{begindocument/before}{\input{\olpath/locale/\ollangid/open-logic-notation-profile-ar.tex}}
\fi
'''

# CREDIT_20261221: the pass of 21 Dec 2026 that took our corrections out of the translation (and, where Gemini wrote them,
# the textbook's own texts), named in the credits of the README
_r=files['README.md']; _k=_r.index('الترجمة والمراجعة والتنضيد من عمل الذكاء الاصطناعي'); _e=_r.index('\n\n',_k)
files['README.md']=_r[:_e]+' '+'وفي 21 ديسمبر 2026 قابل Gemini 4 Neon (Google, effort extra high) الترجمةَ بالنص الإنجليزي (المراجعة `0c87d6b9`) وأخرج منها التصحيحات التي اقترحناها للنص الإنجليزي، فعادت تتبعه؛ وتحقّق Claude Opus 5.5 (Anthropic, effort max) من ذلك ودمجه.'+_r[_e:]
