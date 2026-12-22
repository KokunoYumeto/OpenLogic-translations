# Bengali (bn), edition made by OpenAI Codex: what is particular to the language, for fork2/mkloc4.py
import re
from lang.common4 import *
babel='bengali'; REPO='OpenLogic-bn-Beng-IN'
fonts_main='\\usepackage{mathpazo}\n'+FONTIN; fonts_short=FONTIN
title_complete='সম্পূর্ণ পাঠ'; title_debug='উৎসের চিহ্নসহ পাঠ'
title_lang=r'\quad (বাংলা~/ \ollangid)'; title_rev='কৃত্রিম বুদ্ধিমত্তার অনুবাদ (KokunoYumeto সংগ্রহ)\\\\\n'+r'সংস্করণ\gitRel: \gitAbbrevHash{} (\gitBranch)\\'
keep_fonts=lambda p: p.split('/')[-1] in('OLPBengaliSerif-Regular.ttf','OLPBengaliSerif-Bold.ttf','FONT_DERIVATION.md','NOTO-LICENSE.txt')
def config(t):
    s,d=terms(t); s=used(s); d=used(d)
    return r'''% বাংলা অনুবাদের পরিভাষা। এই ফাইলটি প্রকল্পের open-logic-config.sty-র পরে পড়া হয়
% এবং এতে কেবল যা বদলায় তা-ই আছে।
'''+'\n'.join(s)+r'''

% বাংলায় অনির্দিষ্ট নির্দেশক (a, an) নেই।
'''+'\n'.join(d)+'\n'+NOARTICLE+r'''
% নিয়মে এবং ক্ষেত্রভেদে প্রমাণে ব্যবহৃত শব্দ
\RenewDocumentCommand{\TAss}{}{অনুমিতি}
'''+indcase('পরমাণু','অনুশীলন।')+r'''
% সেট-স্তরক্রমের পর্যায় সম্পর্কিত নীতিগুলির নাম
'''+stages(ed('bn','open-logic-native-helpers.sty'))+r'''
% দশাচিত্রে আরম্ভিক দশার তিরের পাশের লেখা
'''+start('শুরু')+r'''
% শিরোনামে যুক্তিব্যবস্থার নাম বদলাবে না (G2i, G2I নয়)
'''+NOCASE+r'''
% অক্ষরবিন্যাস: পংক্তিতে কিছুটা নমনীয়তা
\setlength{\emergencystretch}{3em}
'''
def locale():
    return '% বাংলা অনুবাদের স্থায়ী পাঠ\n\n'+captions(babel,{
 'photocredits':'ছবির স্বীকৃতি','history':'ঐতিহাসিক টীকা','reading':'অতিরিক্ত পাঠ','appendix':'পরিশিষ্ট','appendices':'পরিশিষ্ট',
 'theorem':'উপপাদ্য','example':'উদাহরণ','definition':'সংজ্ঞা','lemma':'সহায়ক উপপাদ্য','proposition':'প্রস্তাব','corollary':'অনুসিদ্ধান্ত',
 'problem':'অনুশীলন','problems':'অনুশীলন','remark':'মন্তব্য','axiom':'স্বতঃসিদ্ধ','note':'টীকা','case':'ক্ষেত্র','convention':'রীতি',
 'OLP':'ওপেন লজিক প্রকল্প','OLT':'ওপেন লজিক পাঠ','license':'ক্রিয়েটিভ কমন্স অ্যাট্রিবিউশন 4.0 আন্তর্জাতিক লাইসেন্স',
 'instigator':'উদ্যোক্তা','editorialboard':'সম্পাদনা পর্ষদ','contributors':'অবদানকারীরা'},
 [('contents','সূচিপত্র'),('chapter','অধ্যায়'),('part','ভাগ'),('figure','চিত্র'),('table','সারণি'),('listfigure','চিত্রসূচি'),('listtable','সারণিসূচি'),
  ('proof','প্রমাণ'),('abstract','সারাংশ'),('bib','গ্রন্থপঞ্জি'),('ref','গ্রন্থপঞ্জি'),('index','নির্ঘণ্ট'),('glossary','পরিভাষাকোষ')])+ensure(babel)+'\n'+names('bn',{'part':('ভাগ','ভাগ')})+r'''
% লাইসেন্স, প্রচ্ছদ ও প্রারম্ভিক পৃষ্ঠার পাঠ
\renewcommand*{\ollicensetext}[3]
  {#2-এর রচনা \textit{#1} #3-এর অধীনে প্রকাশিত।}
\renewcommand*{\olshortlicensetext}[1]
  {\textit{\href{\OLTlinkname}{\jobname}}
  \ifgitinfo\ 
  রচনা: #1 /
  \href{http://creativecommons.org/licenses/by/4.0/}{CC--BY}.}
\renewcommand*{\oluselicensetext}
  {এটি \href{http://openlogicproject.org/}{\OLPname}-এর
  \textit{\href{\OLTlinkname}{\OLTname}} অবলম্বনে রচিত, যা
  \href{http://creativecommons.org/licenses/by/4.0/}{\licensename}-এর
  শর্তে ব্যবহৃত।}
\renewcommand*{\olshortuselicensetext}[2]
  {\textit{#1}, রচনা: #2,
  \href{http://openlogicproject.org/}{OLP} অবলম্বনে /
  \href{http://creativecommons.org/licenses/by/4.0/}{CC--BY}.}

\renewcommand*{\olremixedby}
  {পুনঃসংকলন করেছেন \OLPauthor}
\renewcommand*{\olacknowledgements}
  {ওপেন লজিক প্রকল্প ইউনিভার্সিটি অব ক্যালগারির
  \href{https://taylorinstitute.ucalgary.ca/}{টেলর ইনস্টিটিউট অব টিচিং
  অ্যান্ড লার্নিং} এবং আলবার্টা ওপেন এডুকেশনাল রিসোর্সেস (ABOER) উদ্যোগের
  উদার সহায়তার জন্য কৃতজ্ঞ। আলবার্টা সরকারের অর্থায়নে এই উদ্যোগ সম্ভব হয়েছে।}
\renewcommand*{\olillustrations}
  {প্রচ্ছদের অলংকরণ \href{http://mattleadbeater.com}{ম্যাথিউ লেডবিটারের}
  (Matthew Leadbeater)। চিত্রগুলি
  \href{https://creativecommons.org/licenses/by-nc/4.0/}{ক্রিয়েটিভ কমন্স
  অ্যাট্রিবিউশন-ননকমার্শিয়াল 4.0 আন্তর্জাতিক লাইসেন্স}-এর শর্তে ব্যবহৃত।}
\renewcommand*{\olcolophon}
  {অক্ষরবিন্যাস Xe\LaTeX{} দিয়ে OLP Bengali Serif ও TeX Gyre Pagella-তে
  করা হয়েছে।}
\renewcommand*{\olbookrevision}
  {\emph{\OLPbooktitle} বইটির এই সংস্করণ বাংলা অনুবাদের \gitAbbrevHash{}
  (\gitAuthorDate) সংশোধন থেকে তৈরি। বিনামূল্যে ডাউনলোড:\\[.5ex]
  \url{\OLPsourcelink}}
% শব্দকোষের প্রতিটি ভুক্তির শেষে দাঁড়ি (glossaries প্যাকেজ নিজে ইংরেজি পূর্ণচ্ছেদ বসায়)
\AtBeginDocument{\ifdefined\glspostdescription\renewcommand*{\glspostdescription}{।}\fi}
'''
latexmkrc=latexmkrc(5,'bn','সম্পূর্ণ পাঠ, পাঠ্যবই ও খণ্ডাংশের জন্য latexmk-এর বিন্যাস','PDF-এর নামে ভাষা যোগ করুন: open-logic-complete-bn.pdf','পাঠ্যবইয়ের পরিভাষাকোষ')
makefile=makefile('bn','Bengali',5,'ভাগ, অধ্যায়, অনুচ্ছেদ','Git সংশোধন',BOOKS7)
TITLE='সেট, যুক্তি, গণনা'
files={'.gitignore':GITIGNORE,'open-logic-fonts.tex':accents(indic_fonts(babel,'Bengali','OLPBengaliSerif-Regular.ttf','OLPBengaliSerif-Bold.ttf','','% বাংলা পাঠের ফন্ট (XeLaTeX)। fonts/FONT_DERIVATION.md দেখুন।\n'),'% ö, ü, é প্রভৃতি: তৈরি অক্ষর হিসেবে দিলে বাংলা লিপির বিন্যাসে চিহ্নটি অক্ষরের পাশে সরে যায়;\n% অক্ষর ও চিহ্ন আলাদা দিলে ঠিক জায়গায় বসে।\n'),
'README.md':'''# Open Logic Text: বাংলা অনুবাদ

এটি [Open Logic Text](https://openlogicproject.org/)-এর বাংলা অনুবাদ। মূল বইটি যুক্তিবিদ্যার একটি মুক্ত ও মডিউলভিত্তিক পাঠ; আকারগত যুক্তিবিদ্যার প্রাথমিক পাঠ যাঁরা শেষ করেছেন, এটি তাঁদের জন্য। বিষয়: সেট, সম্পর্ক ও অপেক্ষক; বচনমূলক যুক্তিবিদ্যা ও প্রথম-ক্রমের যুক্তিবিদ্যা; মডেল তত্ত্ব; গণনাযোগ্যতা; টুরিং যন্ত্র; অসম্পূর্ণতা; দ্বিতীয়-ক্রমের যুক্তিবিদ্যা; ল্যাম্বডা ক্যালকুলাস; বহুমানী, মোডাল ও স্বজ্ঞাবাদী যুক্তিবিদ্যা এবং প্রতিবাস্তব শর্তবচন; প্রমাণতত্ত্ব; সেটতত্ত্ব; প্রমাণের পদ্ধতি এবং যুক্তিবিদ্যার ইতিহাস।

**[সম্পূর্ণ পাঠ ডাউনলোড করুন (PDF)](%s)**

%s

## সংকলন

এই রিপোজিটরির বিন্যাস OpenLogic-এর স্থানীয়করণগুলির মতো ([LOCALIZATION.md](https://github.com/OpenLogicProject/OpenLogic/blob/master/locale/LOCALIZATION.md)): OpenLogic রিপোজিটরির মধ্যে এটি `locale/bn` নামে ক্লোন করুন। XeLaTeX ও latexmk-সহ সাম্প্রতিক একটি TeX বিতরণ লাগবে। `latexmkrc` ফাইলটি XeLaTeX বেছে নেয় এবং PDF-এর নামে `-bn` যোগ করে। বাংলা ফন্টগুলি `fonts/` ফোল্ডারে আছে।

```sh
%s
```

শেষ দুটি লাইন একটি অধ্যায় সংকলন করে। কোনো অনুচ্ছেদ বা ভাগও একইভাবে সংকলন করা যায়।

%s

## সংশোধন

পাঠের সংশোধন `content/` ফোল্ডারের ফাইলগুলিতে পুল রিকোয়েস্ট (*pull request*) হিসেবে পাঠান। কোনো শব্দের অন্য অনুবাদ হওয়া উচিত মনে হলে একটি *issue* খুলুন: “X শব্দটির অনুবাদ Y হওয়া উচিত”। পরিভাষা আছে `open-logic-config.sty` ও [TERMS.tsv](TERMS.tsv) ফাইলে।

## কৃতজ্ঞতা ও লাইসেন্স

মূল পাঠ [Open Logic Project](https://openlogicproject.org/) ও তার অবদানকারীদের রচনা। প্রতিটি অংশের উৎস `content/` ফোল্ডারের ফাইলগুলিতে দেওয়া আছে।

অনুবাদ, সম্পাদনা ও অক্ষরবিন্যাস কৃত্রিম বুদ্ধিমত্তা করেছে (KokunoYumeto সংগ্রহ); কোনো মানুষ এটি পর্যালোচনা করেননি।

- আগের অনুবাদ ও সম্পাদনা: OpenAI Codex (GPT-5.6 Sol, GPT-6 Sol ও GPT-6.1 Sol, reasoning effort ultra)
- বানান সম্পাদনা ও পৃষ্ঠাবিন্যাস: OpenAI Codex (GPT-6 Astra, reasoning effort ultra) এবং GPT-6 Astra (ChatGPT Pro)
- ইংরেজি পাঠের `0c87d6b9` সংস্করণ অনুযায়ী অনুবাদ, সম্পাদনা ও অক্ষরবিন্যাস: OpenAI Codex (GPT-6.3 Astra, reasoning effort max)
- ইংরেজি পাঠের সঙ্গে মিলিয়ে দেখা এবং আমাদের নিজস্ব সংশোধন ও সংযোজন বাদ দেওয়া, যাতে অনুবাদ কেবল ইংরেজি পাঠকে অনুসরণ করে: Claude Opus 5.6 (Anthropic, effort high)
- *Sets, Logic, Computation*-এর নিজস্ব পাঠ: OpenAI Codex (GPT-6.1 Sol ও GPT-6 Astra, reasoning effort ultra; GPT-6.3 Astra, reasoning effort max), বর্তমান ইংরেজি পাঠের সঙ্গে মিলিয়ে দেখেছে Claude Opus 5.6 (Anthropic, effort high); অন্য ছয়টি পাঠ্যবইয়ের নিজস্ব পাঠ: Claude Opus 5.6 (Anthropic, effort max), আংশিকভাবে Gemini 4 Neon-এর (Google, effort extra high) খসড়া থেকে
- বর্তমান বিন্যাস, সংকলন ও পরীক্ষা: Claude Opus 5.6 (Anthropic, effort max)
- 2026 সালের 21 ডিসেম্বরের আগের প্রকাশনা: Gemini 4 Neon (Google, effort extra high)
- সমন্বয়: Floris Alderliefste

আগের সংস্করণ, তার টীকা ও নথি আছে [archive/codex-layout-2026-12-21](https://github.com/KokunoYumeto/OpenLogic-bn-Beng-IN/tree/archive/codex-layout-2026-12-21) ও [archive/edition-2026-12](https://github.com/KokunoYumeto/OpenLogic-bn-Beng-IN/tree/archive/edition-2026-12) শাখায় এবং [প্রকাশনাগুলিতে](https://github.com/KokunoYumeto/OpenLogic-bn-Beng-IN/releases)।

এই পাঠ [ক্রিয়েটিভ কমন্স অ্যাট্রিবিউশন 4.0 আন্তর্জাতিক লাইসেন্স](https://creativecommons.org/licenses/by/4.0/deed.bn)-এর অধীন। [আলোকচিত্রগুলির](https://github.com/OpenLogicProject/photos) নিজস্ব শর্ত আছে; বইয়ের শেষে ছবির স্বীকৃতিতে সেগুলি দেওয়া আছে। ফন্টগুলি SIL Open Font License-এর অধীন (`fonts/NOTO-LICENSE.txt`)।

[অন্যান্য অনুবাদ](https://kokunoyumeto.github.io/OpenLogic-translations/)
'''%(pdf(REPO,'bn'),bookline('পাঠ্যবই:',TITLE,REPO,'bn','Richard Zach-এর _Sets, Logic, Computation_ বইয়ের অনুবাদ','পর্দায় পড়ার জন্য (PDF)','ছাপার জন্য (PDF)','ছাপার প্রচ্ছদ (PDF)','।'),CLONE%(REPO,'bn','bn'),ENGLISH4%('bn','XeLaTeX')),
'INDEX.md':index('bn',REPO,'bn',dict(h1='বাংলায় Open Logic Project',
 site='এই সাইটে আছে [Open Logic Text](https://openlogicproject.org/)-এর বাংলা অনুবাদের [LaTeX উৎস](https://github.com/KokunoYumeto/OpenLogic-bn-Beng-IN) থেকে তৈরি PDF।',
 others='Open Logic Text [একাধিক ভাষায়](https://builds.openlogicproject.org/locale/) পাওয়া যায়।',
 complete='সম্পূর্ণ পাঠ',completetext='সম্পূর্ণ পাঠে সমস্ত উপাদান মোটামুটি যুক্তিসঙ্গত ক্রমে, সম্পাদকীয় মন্তব্যসহ সাজানো আছে। এটি পাঠ্যবই হিসেবে তৈরি নয়, তবে প্রকল্পে কী কী আছে তা এতে দেখা যায়।',
 c='সম্পূর্ণ পাঠ',cd='সমস্ত উপাদানের একটি বড় PDF, অতিরিক্ত চিহ্ন ছাড়া।',g='উৎসের চিহ্নসহ পাঠ',gd='একটি বড় PDF, যেখানে অতিরিক্ত চিহ্ন দিয়ে উৎস ফাইল ও Open Logic Text-এর নিজস্ব কমান্ড দেখানো হয়েছে।',
 books='পাঠ্যবই',title=TITLE,intro=slc_intro('bn','এই বইয়ে সেটতত্ত্ব, প্রথম-ক্রমের যুক্তিবিদ্যা, পূর্ণতা উপপাদ্য, টুরিং যন্ত্রের সাহায্যে গণনা ও অনির্ণেয়তা নিয়ে আলোচনা করা হয়েছে।'),
 screen='পর্দায় পড়ার জন্য (PDF)',print='ছাপার জন্য (PDF)',ai='অনুবাদ করেছে কৃত্রিম বুদ্ধিমত্তা (KokunoYumeto সংগ্রহ)।',desc='Open Logic Text-এর বাংলা অনুবাদের LaTeX উৎস থেকে তৈরি PDF')),
'CITATION.cff':cff('Open Logic Text: বাংলা অনুবাদ','Open Logic Text-এর বাংলা অনুবাদ, OpenLogic-এর স্থানীয়করণের বিন্যাসে। অনুবাদ, সম্পাদনা ও অক্ষরবিন্যাস কৃত্রিম বুদ্ধিমত্তা করেছে; কোনো মানুষ এটি পর্যালোচনা করেননি।',REPO,'এই অনুবাদ উদ্ধৃত করলে লেখক হিসেবে Open Logic Project এবং ব্যবহৃত সংস্করণটি উল্লেখ করুন।',['OpenAI Codex, GPT-5.6 Sol (reasoning effort ultra)','OpenAI Codex, GPT-6 Sol (reasoning effort ultra)','OpenAI Codex, GPT-6.1 Sol (reasoning effort ultra)','OpenAI Codex, GPT-6.3 Astra (reasoning effort max)'])}
photocredits=credits('bn')
