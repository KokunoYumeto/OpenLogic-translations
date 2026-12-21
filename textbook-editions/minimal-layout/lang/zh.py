import re
from lang.common import *
from lang.carried import EN
babel='english'; REPO='open-logic-zh-hans-cn'
fonts_main='\\usepackage{mathpazo}\n'+FONTIN; fonts_short=FONTIN
title_complete='完整版'; title_debug='调试版'
title_lang=r'\quad （简体中文~/ \ollangid）'; title_rev='人工智能翻译（KokunoYumeto 译丛）\\\\\n'+r'修订号\gitRel：\gitAbbrevHash{} (\gitBranch)\\'
keep_fonts=False
# a chapter typeset on its own used to have a second layout of the same text (\ifdefined\OLFocused...); the ordinary one stays
def focused(t):
    while True:
        m=re.search(r'\\ifdefined\\OLFocused\w*\b',t)
        if not m: return t
        d=0; e=None
        for k in re.finditer(r'\\(if[a-zA-Z@]*|else|fi)\b',t[m.start():]):
            w=k.group(1)
            if w=='iftag' or w=='ifstrequal' or w.startswith('ifthen'): continue
            if w=='else':
                if d==1: e=m.start()+k.start()
            elif w=='fi':
                d-=1
                if d==0: f=m.start()+k.start(); break
            else: d+=1
        else: raise AssertionError('no end')
        b=t[e+5:f] if e else ''
        t=t[:m.start()]+b.lstrip('%').strip('\n')+t[f+3:]
def text(p,t):
    t=re.sub(r'(?m)^\\def\\OLFocused\w+\{1\}\n','',t); t=focused(t)
    return t.replace('\\olchapter[zh]','\\olchapter').replace('\\olpart[zh]','\\olpart')
def config(t):
    T=re.findall(r'(?m)^\\settexttoken\{.*$',t)
    return r'''% 简体中文译本的术语。本文件在本项目的 open-logic-config.sty
% 之后读入，只列出有变动的部分。
'''+'\n'.join(T)+r'''

% 中文没有冠词，词与词之间也不加空格
\makeatletter
\renewcommand{\article}[1]{\@ifnextchar~{\@gobble}{}}
\renewcommand{\Article}[1]{\@ifnextchar~{\@gobble}{}}
\makeatother

% 推导规则与分情况证明中的用语
\RenewDocumentCommand \Intro { m o } {\ensuremath{{#1}\text{引入}\IfNoValueTF{#2}{}{_{#2}}}}
\RenewDocumentCommand \Elim { m o } {\ensuremath{{#1}\text{消去}\IfNoValueTF{#2}{}{_{#2}}}}
\RenewDocumentCommand \TAss {} {假设}
\RenewDocumentCommand \Cut {} {\ensuremath{\text{切割}}}
\RenewDocumentCommand \indcase { s t{!} m m +m }{%
  \DeclareDocumentMacro \indfrm {#3}%
  \DeclareDocumentMacro \indfrmp {#3}%
  \DeclareDocumentMacro \indcomplex {#4}%
  \IfBooleanTF{#1}{$#3$ 是原子公式：}{$#3 \ident #4$：}%
  \IfBooleanTF{#2}{练习。}{#5}}

% 集合的累积层级中关于阶段的原理
'''+stages(helpers('zh'))+r'''
% 页眉中逻辑系统的名称保持原样（G2i，而非 G2I）
'''+NOCASE+r'''
% 版式：允许行宽稍有伸缩
\setlength{\emergencystretch}{3em}
'''
def locale(t,names):
    cap='\n'.join(x for x in t.split('\n') if x.startswith(r'\setlocalecaption'))+'\n'
    return r'''% 简体中文译本的固定文字
% babel 的语言是 english，为西文单词断字；中文由 xeCJK 排印。

'''+cap+r'''
\addto\captionsenglish{%
  \renewcommand*{\chaptername}{章}%
  \renewcommand*{\partname}{部分}%
  \renewcommand*{\contentsname}{目录}%
  \renewcommand*{\bibname}{参考文献}%
  \renewcommand*{\figurename}{图}%
  \renewcommand*{\tablename}{表}%
  \renewcommand*{\proofname}{证明}}

% 标题：第 1 部分、第 1 章
\renewcommand*{\printpartname}{}
\renewcommand*{\printpartnum}{\partnumfont 第~\thepart~部分}
\renewcommand*{\printchaptername}{}
\renewcommand*{\printchapternum}{\chapnumfont 第~\thechapter~章}
\renewcommand*{\chaptermark}[1]{\markboth{第~\thechapter~章\quad #1}{}}

'''+names+r'''
% 许可、封面与前页的文字
\renewcommand*{\ollicensetext}[3]
  {\textit{#1}由 #2 创作，依 #3 许可。}
\renewcommand*{\olshortlicensetext}[1]
  {\textit{\href{\OLTlinkname}{\jobname}}，#1 /
  \href{http://creativecommons.org/licenses/by/4.0/}{CC--BY}。}
\renewcommand*{\oluselicensetext}
  {本书改编自\href{http://openlogicproject.org/}{\OLPname}的
  \textit{\href{\OLTlinkname}{\OLTname}}，原作依
  \href{http://creativecommons.org/licenses/by/4.0/}{\licensename}许可。}
\renewcommand*{\olshortuselicensetext}[2]
  {\textit{#1}，#2；改编自
  \href{http://openlogicproject.org/}{OLP} /
  \href{http://creativecommons.org/licenses/by/4.0/}{CC--BY}。}
\renewcommand*{\olremixedby}{改编者：\OLPauthor}
\renewcommand*{\olacknowledgements}
  {开放逻辑项目感谢卡尔加里大学
  \href{https://taylorinstitute.ucalgary.ca/}{Taylor 教学与学习研究所}
  以及由艾伯塔省政府投资支持的艾伯塔开放教育资源计划（ABOER）。}
\renewcommand*{\olillustrations}
  {封面插图由 \href{http://mattleadbeater.com}{Matthew Leadbeater} 创作，
  依\href{https://creativecommons.org/licenses/by-nc/4.0/}{知识共享署名—非商业性使用 4.0 国际许可协议}使用。}
\renewcommand*{\olcolophon}{使用 \LaTeX 排版。}
\renewcommand*{\olbookrevision}
  {本版\emph{\OLPbooktitle}由中文译本的修订号
  \gitAbbrevHash{}（\gitAuthorDate）生成。免费下载地址：\\[.5ex]
  \url{\OLPsourcelink}}
'''
latexmkrc=latexmkrc(5,'zh','latexmk 的设置，用于完整版、教材以及各部分、章、节','在 PDF 文件名中加上语言代码：open-logic-complete-zh.pdf','教材的术语表')
makefile=makefile('zh','Simplified Chinese',5,'部分、章与节','Git 修订号')
FONTS=r'''% 中文字体（XeLaTeX 与 xeCJK）。没有 Noto 字体时使用 TeX 发行版自带的 Fandol 字体。
\usepackage[no-math]{fontspec}
\setmainfont{TeX Gyre Pagella}
\setsansfont{TeX Gyre Heros}
\setmonofont{TeX Gyre Cursor}
\usepackage{xeCJK}
\IfFontExistsTF{Noto Serif CJK SC}{%
  \setCJKmainfont{Noto Serif CJK SC}[ItalicFont={Noto Serif CJK SC}]
  \setCJKsansfont{Noto Sans CJK SC}[ItalicFont={Noto Sans CJK SC}]
  \setCJKmonofont{Noto Sans CJK SC}[ItalicFont={Noto Sans CJK SC}]
}{%
  \setCJKmainfont{FandolSong-Regular.otf}[BoldFont=FandolSong-Bold.otf,ItalicFont=FandolKai-Regular.otf]
  \setCJKsansfont{FandolHei-Regular.otf}[BoldFont=FandolHei-Bold.otf]
  \setCJKmonofont{FandolHei-Regular.otf}
}
'''
LISTE='https://github.com/KokunoYumeto/open-logic-zh-hans-cn/blob/archive/edition-2026-12/PROPOSED_CORRECTIONS_CARRIED.tsv'
files={'.gitignore':GITIGNORE,'open-logic-fonts.tex':FONTS,'README.md':'''# 《开放逻辑文本》简体中文版

本仓库是 [Open Logic Text](https://openlogicproject.org/) 的简体中文译本。原书是一部可自由使用的模块化逻辑学教材，面向已修过形式逻辑入门课程的学生。内容包括：集合、关系与函数；命题逻辑与一阶逻辑；模型论；可计算性；图灵机；不完备性；二阶逻辑；Lambda 演算；多值逻辑、模态逻辑、直觉主义逻辑与反事实条件句；证明论；集合论；证明方法；以及逻辑学史。

**[下载完整版（PDF）](%s)**

## 编译

本仓库采用 OpenLogic 本地化版本的目录结构（[LOCALIZATION.md](https://github.com/OpenLogicProject/OpenLogic/blob/master/locale/LOCALIZATION.md)）：把它克隆为 OpenLogic 仓库中的 `locale/zh`。需要较新的 TeX 发行版，包括 XeLaTeX、xeCJK 与 latexmk。`latexmkrc` 选定 XeLaTeX，并在 PDF 文件名中加上 `-zh`。中文字体使用 Noto Serif CJK SC 与 Noto Sans CJK SC；若未安装，则使用 TeX 发行版自带的 Fandol 字体。

```sh
%s
```

最后两行单独编译一章。节与部分的编译方法相同。

%s

## 更正

正文的更正请以 *pull request* 的形式提交，修改 `content/` 中的文件。若认为某个术语应另作翻译，请提交 *issue*，说明“X 应译为 Y”。术语见 `open-logic-config.sty` 与 [TERMS.tsv](TERMS.tsv)。

译文目前仍含有我们向英文原文提出、而原文尚未采纳的更正（*pull request* 470–484 等）。这些更正正在从译文中移出；[清单](%s)保存在存档分支中。

## 致谢与许可

原书由 [Open Logic Project](https://openlogicproject.org/) 及其贡献者撰写。各部分的来源见 `content/` 中的文件。

翻译、修订与排版均由人工智能完成（KokunoYumeto 译丛），未经人工审校。翻译：OpenAI Codex，GPT-5.6 Sol（Ultra）。依 2026 年 11 月与 12 月的英文原文更新：GPT-6.0 Astra 与 GPT-6 Astra（ChatGPT Pro 模式）。目前的目录结构：Claude Opus 5.5（Anthropic，effort max）。此前的各版本及其说明和记录保存在 [archive/edition-2026-12](https://github.com/KokunoYumeto/open-logic-zh-hans-cn/tree/archive/edition-2026-12) 分支和[发布页](https://github.com/KokunoYumeto/open-logic-zh-hans-cn/releases)。

本书依[知识共享署名 4.0 国际许可协议](https://creativecommons.org/licenses/by/4.0/deed.zh-hans)发布。[照片](https://github.com/OpenLogicProject/photos)另有各自的使用条件，见书末的图片来源。

[其他语言的译本](https://kokunoyumeto.github.io/OpenLogic-translations/)
'''%(pdf(REPO,'zh'),CLONE%(REPO,'zh','zh'),ENGLISH%('zh','XeLaTeX')+EN%('[list](%s)'%LISTE),LISTE),
'INDEX.md':'''# 开放逻辑项目简体中文版

本站提供由[《开放逻辑文本》](https://openlogicproject.org/)简体中文译本的 [LaTeX 源文件](https://github.com/KokunoYumeto/open-logic-zh-hans-cn)生成的 PDF。

《开放逻辑文本》有[多种语言的版本](https://builds.openlogicproject.org/locale/)。

## 完整版

完整版按合理的顺序收录全部内容，并附作者的编辑说明。它本身不是教科书，但可以展示本项目包含的材料。

- [《开放逻辑文本》完整版](open-logic-complete-zh.pdf)：收录全部内容的大型 PDF，不含额外标记。
- [《开放逻辑文本》调试版](open-logic-debug-zh.pdf)：大型 PDF，带有标记，显示源文件以及《开放逻辑文本》自有的命令。

译文由人工智能完成（KokunoYumeto 译丛）。

---
title: '开放逻辑项目简体中文版'
lang: zh-Hans
author:
- Open Logic Project
description: |
  由《开放逻辑文本》简体中文译本的 LaTeX 源文件生成的 PDF
---
''','CITATION.cff':cff('《开放逻辑文本》简体中文版','Open Logic Text 的简体中文译本，采用 OpenLogic 本地化版本的目录结构。翻译、修订与排版均由人工智能完成，未经人工审校。',REPO,'引用本译本时，请注明作者为 Open Logic Project，并说明所用版本。',['OpenAI Codex, GPT-5.6 Sol (Ultra)'])}
PE='开放逻辑项目获准在由本项目衍生的非商业材料中使用此图。'
photocredits={
'cantor-georg':r'''格奥尔格·康托尔肖像，Otto Zeth 作，承
\href{http://www.archiv.uni-halle.de/}{Universit\"atsarchiv,
Martin-Luther Universit\"at Halle--Wittenberg} 惠允使用。UAHW Rep.~40-VI, Nr.~3
Bild~102。''',
'church-alonzo':r'''阿隆佐·邱奇肖像，日期不详，摄影者不详。Alonzo
Church Papers; 1924--1995, (C0948) Box~60,
Folder~3。\href{http://rbsc.princeton.edu/divisions/manuscripts-division}{Manuscripts
Division, Department of Rare Books and Special Collections, Princeton
University Library}。\copyright{} Princeton University。'''+PE+r'''其他用途须经 Princeton
University 许可。''',
'gentzen-gerhard':r'''格哈德·根岑打乒乓球的照片，承 Ekhart
Mentzler-Trott 惠允使用。''',
'goedel-kurt':r'''库尔特·哥德尔肖像，约 1925 年，摄影者不详。来自
\href{https://library.ias.edu/archives}{Shelby White and Leon Levy
Archives Center, Institute for Advanced Study}（美国新泽西州普林斯顿），寄存于
Princeton University Library,
\href{http://rbsc.princeton.edu/divisions/manuscripts-division}{Manuscript
Division, Department of Rare Books and Special Collections}, Kurt
G\"odel Papers, (C0282), Box 14b, \#110000。开放逻辑项目获高等研究院档案中心许可，
在由本项目衍生的非商业材料中使用此图。其他用途须经该档案中心许可。''',
'noether-emmy':r'''埃米·诺特肖像，约 1922 年，承
\href{http://www.sub.uni-goettingen.de/en/contact/departments-a-z/departmental-and-unit-details/abteilunggruppe/handschriften-und-seltene-drucke/}{Abteilung
f\"ur Handschriften und Seltene Drucke, Nieders\"achsische Staats- und
Universit\"atsbibliothek G\"ottingen} 惠允使用，Cod.\ Ms.\ D.~Hilbert~754,
Bl.~14 Nr.~73。由 Joel Fuller 据原始扫描件修复。''',
'peter-rozsa':r'''罗莎·彼得肖像，日期不详，摄影者不详。承 B\'ela
Andr\'asfai 惠允使用。''',
'robinson-julia':r'''朱莉娅·罗宾逊肖像，摄影者不详，承 Neil D.~Reid
惠允使用。'''+PE+r'''其他用途须经许可。''',
'russell-bertrand':r'''伯特兰·罗素肖像，约 1907 年，承 William Ready
Division of Archives and Research Collections, McMaster University
Library 惠允使用。\href{http://www.mcmaster.ca/russdocs/russell.htm}{Bertrand Russell Archives}, Box 2, f.~4。''',
'tarski-alfred':r'''阿尔弗雷德·塔斯基护照照片，1939 年。由 Joel Fuller 据塔斯基护照的扫描件裁剪并修复。原件承
\href{http://www.lib.berkeley.edu/libraries/bancroft-library}{Bancroft
  Library, University of California, Berkeley} 惠允使用。Alfred Tarski Papers,
Banc MSS~84/49。'''+PE+r'''其他用途须经 Bancroft
Library 许可。''',
'turing-alan':r'''\href{http://www.npg.org.uk/collections/search/portrait/mw63680/Alan-Mathison-Turing?}{艾伦·马蒂森·图灵}肖像，Elliott
\& Fry 摄，1951 年 3 月 29 日，NPG
x82217，\copyright{} National Portrait Gallery, London。依
\href{http://creativecommons.org/licenses/by-nc-nd/3.0/}{知识共享 BY-NC-ND 3.0
许可协议}使用。''',
'zermelo-ernst':r'''恩斯特·策梅洛肖像，约 1922 年，承
\href{http://www.sub.uni-goettingen.de/en/contact/departments-a-z/departmental-and-unit-details/abteilunggruppe/handschriften-und-seltene-drucke/}{Abteilung
f\"ur Handschriften und Seltene Drucke, Nieders\"achsische Staats- und
Universit\"atsbibliothek G\"ottingen} 惠允使用，Cod.\ Ms.\ D.~Hilbert~754,
Bl.~6 Nr.~25。''',
}

# CREDIT_20261221: the pass of 21 Dec 2026 that took our corrections out of the translation (and, where Gemini wrote them,
# the textbook's own texts), named in the credits of the README
_r=files['README.md']; _k=_r.index('翻译、修订与排版均由人工智能完成'); _e=_r.index('\n\n',_k)
files['README.md']=_r[:_e]+' '+'2026 年 12 月 21 日，Gemini 4 Neon（Google，effort extra high）将译文与英文原文（修订号 `0c87d6b9`）对照，移除了我们为英文原文提出的修正，使译文重新依照英文原文；Claude Opus 5.5（Anthropic，effort max）核查并合并了这些修改。教科书的前言、各章小结与术语表由 Gemini 4 Neon（Google，effort extra high）翻译。'+_r[_e:]

# Since the second passes of 20-21 Dec 2026 the text carries none of our proposals: the README sentences that said so are dropped
from lang.carried import drop
files['README.md']=drop(files['README.md'])

# The label of the start arrow in the state diagrams, in this edition's word (21 Dec 2026)
START_LABEL='% 机器状态图中初始状态箭头的标签\n\\AtBeginDocument{\\tikzset{initial text/.try=开始}}'
_config_before_start=config
def config(t): return _config_before_start(t).rstrip('\n')+'\n\n'+START_LABEL+'\n'
