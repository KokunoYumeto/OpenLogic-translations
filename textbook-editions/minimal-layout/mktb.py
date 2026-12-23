r"""mktb.py: the textbook Sets, Logic, Computation of a localization, in locale/<id>/textbooks/sets-logic-computation/,
as Richard Zach's locale/LOCALIZATION.md describes: his English book files (OpenLogic 0c87d6b9), with the paths and
language of the localization, its fonts, and the English text of the drivers, metadata and included files translated
(texts in tb/<lang>.py). add(l,L,N) is called by mkloc.build; `python mktb.py <lang>` lists what it would write."""
import os,re,importlib,sys,urllib.parse
R='F:/olp_lang_20261220/'; E=R+'z/OpenLogic/textbooks/sets-logic-computation/'
ILL=R+'fr/full2/textbooks/sets-logic-computation/illustrations/'
D='textbooks/sets-logic-computation/'
def rd(p): return open(p,encoding='utf-8').read().replace('\r\n','\n')
def sub(t,a,b,n=1):
    assert t.count(a)==n,(a[:80],t.count(a)); return t.replace(a,b)

# FIT: for a script with long words. A chapter or part title whose widest word is wider than the line is set
# smaller, so that the word fits; a running head wider than the room beside the page number is scaled down; a
# display (\[ \] or align*), proof tree or table wider than the line is scaled down to the line. What fits is set as
# before. On by default for the Unicode engines (their math font, Palatino, is wider); FIT = False in tb/<lang>.py turns it off.
FITAMS=r'''% align* and multline*: a display too wide is set as aligned or gathered and scaled down to the line. An
% align* with \intertext keeps its common alignment unless one of its parts is too wide; then each part is set on
% its own, with the text between them. (In right-to-left books babel ends every align* with an empty \tag*{};
% \tag@true below keeps that hook for the inner align* only.)
\newif\ifOLP@wide
\expandafter\let\expandafter\OLP@alignstar\csname align*\endcsname
\expandafter\let\expandafter\OLP@endalignstar\csname endalign*\endcsname
\renewenvironment{align*}{\collect@body\OLP@align}{\ignorespacesafterend}
\long\def\OLP@align#1{\OLP@in{\intertext}{#1}%
  \ifin@
    \global\OLP@widefalse
    \OLP@measure#1\intertext{}\OLP@end
    \ifOLP@wide\OLP@splitalign#1\intertext{}\OLP@end\else\OLP@origalign{#1}\fi
  \else\OLP@alignpart{#1}\fi
  \tag@true}
\long\def\OLP@measure#1\intertext#2#3\OLP@end{%
  \ifblank{#1}{}{\OLP@checkplain{#1}%
    \ifOLP@plain\sbox\OLP@fitbox{$\displaystyle\begin{aligned}#1\end{aligned}$}%
      \ifdim\wd\OLP@fitbox>\linewidth\global\OLP@widetrue\fi\fi}%
  \ifblank{#3}{}{\OLP@measure#3\OLP@end}}
\long\def\OLP@splitalign#1\intertext#2#3\OLP@end{%
  \OLP@alignpart{#1}#2%
  \ifblank{#3}{}{\OLP@splitalign#3\OLP@end}}
\long\def\OLP@alignpart#1{\ifblank{#1}{}{\OLP@alignpart@{#1}}}
\long\def\OLP@alignpart@#1{\OLP@checkplain{#1}%
  \ifOLP@plain\sbox\OLP@fitbox{$\displaystyle\begin{aligned}#1\end{aligned}$}\fi
  \ifOLP@plain\ifdim\wd\OLP@fitbox>\linewidth\else\OLP@plainfalse\fi\fi
  \ifOLP@plain\wlog{OLPfit: display scaled from \the\wd\OLP@fitbox\space to \the\linewidth}%
    \begin{equation*}\resizebox{\linewidth}{!}{\usebox\OLP@fitbox}\end{equation*}%
  \else\OLP@origalign{#1}\fi}
\long\def\OLP@origalign#1{\begingroup
    \expandafter\let\csname align*\endcsname\OLP@alignstar
    \expandafter\let\csname endalign*\endcsname\OLP@endalignstar
    \begin{align*}#1\end{align*}%
  \endgroup}
\expandafter\let\expandafter\OLP@multlinestar\csname multline*\endcsname
\expandafter\let\expandafter\OLP@endmultlinestar\csname endmultline*\endcsname
\renewenvironment{multline*}{\collect@body\OLP@multline}{\ignorespacesafterend}
\long\def\OLP@multline#1{\OLP@checkplain{#1}%
  \ifOLP@plain\sbox\OLP@fitbox{$\displaystyle\begin{gathered}#1\end{gathered}$}\fi
  \ifOLP@plain\ifdim\wd\OLP@fitbox>\linewidth\else\OLP@plainfalse
    % it fits the line, but multline* sets its first line \multlinegap from the left margin and its last line
    % \multlinegap from the right one: a smaller gap for this display, so that its widest line fits
    \ifdim\wd\OLP@fitbox>\dimexpr\linewidth-\multlinegap\relax
      \multlinegap=\dimexpr\linewidth-\wd\OLP@fitbox\relax
      \wlog{OLPfit: multline gap set to \the\multlinegap}%
    \fi\fi\fi
  \ifOLP@plain\wlog{OLPfit: display scaled from \the\wd\OLP@fitbox\space to \the\linewidth}%
    \begin{equation*}\resizebox{\linewidth}{!}{\usebox\OLP@fitbox}\end{equation*}%
  \else\begingroup
    \expandafter\let\csname multline*\endcsname\OLP@multlinestar
    \expandafter\let\csname endmultline*\endcsname\OLP@endmultlinestar
    \begin{multline*}#1\end{multline*}%
  \endgroup\fi}
'''
LINKLETTERS=r'''% the text of a link without spaces (a web address) may break between any two of its characters, at a
% cost (penalty 1000), after a dot at the cost of a hyphen; a text with spaces breaks only after its dots
\makeatletter
\ExplSyntaxOn
\cs_set_protected:Npn \OLP@breakdots@ #1
  {
    \tl_set:Nn \l__olpfit_tl {#1}
    \tl_if_in:NnTF \l__olpfit_tl { ~ }
      {
        \tl_replace_all:Nnn \l__olpfit_tl { . } { . \penalty \exhyphenpenalty }
        \tl_use:N \l__olpfit_tl
      }
      {
        \tl_map_inline:nn {#1}
          {
            ##1
            \str_if_eq:nnTF {##1} { . } { \penalty \exhyphenpenalty } { \penalty 1000 \scan_stop: }
          }
      }
  }
\ExplSyntaxOff
\makeatother
'''
# EMERGENCY: the class's \midsloppy (open-logic-book.cls, options screen and print) sets \emergencystretch to 1.5em
# when the document begins, after the preamble; the value is therefore set again then (21 Dec 2026: the 8em of Tamil
# had no effect, and a line of the textbook stayed 37.8pt too wide)
EMERGENCYSET=('\\setlength{\\emergencystretch}{%s}\n'
              '%% the class sets 1.5em (\\midsloppy) when the document begins: set the value again after that\n'
              '\\AddToHook{begindocument/end}{\\setlength{\\emergencystretch}{%s}}')
LINKWORDS=r'''% the name in a cross-reference link ("Definition 3.4") is not hyphenated, so that the link cannot run from one
% page to the next: such a link also covers the foot of the one page and the head of the next (Codex found two in the
% Turkish books, 21 Dec 2026). On LuaTeX the right-to-left builds close every link at the end of its line instead
% (open-logic-rtl.tex).
\makeatletter
\ifdefined\directlua\else
  \newlanguage\OLP@nohyphlang
  \zcsetup{namefont=\language\OLP@nohyphlang}
  % a web address broken over the lines of a bibliography entry or a photo credit would run onto the next page in
  % the same way: those entries are not broken across pages (the photo credits: a setting at the head of their list)
  \AddToHook{env/thebibliography/begin}{\interlinepenalty=10000\relax}
  \AtBeginDocument{\addtocontents{pcr}{\protect\interlinepenalty=10000\protect\relax}}
  % the commit of the translation (gitinfo2) is not hyphenated on the copyright page ("aa-cd531c9", 21 Dec 2026)
  \AtBeginDocument{\ifdefined\gitAbbrevHash\edef\gitAbbrevHash{\noexpand\mbox{\gitAbbrevHash}}\fi}
\fi
% a portrait of the biographies (wrapfig) whose text ends before the portrait does: the further reading, and the next
% portrait, start below it instead of across it (Codex found eight such pages, 21 Dec 2026)
\newcommand*{\OLP@wfclear}{\par
  \ifnum\c@WF@wrappedlines>\@ne
    \vspace{\dimexpr\numexpr\c@WF@wrappedlines-\@ne\relax\baselineskip\relax}%
  \fi
  \WFclear}
\AddToHook{env/reading/begin}{\OLP@wfclear}
\expandafter\pretocmd\csname\string\olphoto\endcsname{\OLP@wfclear}{}%
  {\PackageWarning{OpenLogic}{photos: the space below a portrait is left as it is}}
% headings left alone at the foot of a page (the textbooks of all translations, 21 Dec 2026): a label written after a
% heading, or a box that cannot be broken after it, lets the page break right after the heading. A heading needs the
% room of a few lines of what follows it, or it goes to the next page with them: a section seven lines (the problems
% at the end of a chapter included), a subsection six. A biography needs eight: when its portrait does not fit below the
% heading, wrapfig breaks the page right after the heading (Codex found two such headings); a portrait still beside the
% text above ends first.
\RequirePackage{needspace}
\def\OLP@bio{bio}
\AddToHook{cmd/section/before}{\edef\OLP@tmp{\theolchapter}%
  \ifx\OLP@tmp\OLP@bio\OLP@wfclear\Needspace{8\baselineskip}\else\if@nobreak\else\Needspace{7\baselineskip}\fi\fi}
\AddToHook{cmd/subsection/before}{\if@nobreak\else\Needspace{6\baselineskip}\fi}
% a heading directly after another one (a subsection after its section) asks for no room of its own, which would
% break the page between the two; and the label a section writes after its heading allows no page break there
\AddToHook{cmd/olsection/after}{\nobreak}
% a theorem or an example directly after a heading: keytheorems writes its entry for the list of theorems in vertical
% mode before the first line, and the page could break right after that write, leaving the heading alone at the foot
% of the page; when the page is short of material either way, TeX takes the later break (Hindi textbook p. 5, Example
% 1.12, 21 Dec 2026)
\ExplSyntaxOn
\cs_if_exist:NT \__keythms_thm_addcontentsdata:nnnn
  {
    \cs_new_eq:NN \__olp_keythms_addcontentsdata:nnnn \__keythms_thm_addcontentsdata:nnnn
    \cs_gset_protected:Npn \__keythms_thm_addcontentsdata:nnnn #1#2#3#4
      { \__olp_keythms_addcontentsdata:nnnn {#1} {#2} {#3} {#4} \mode_if_vertical:T { \nobreak } }
  }
\ExplSyntaxOff
% a rule box directly after a heading is not broken across pages: a breakable box that finds no room below the heading
% breaks the page itself, right after the heading; unbroken, it goes to the next page together with its heading (Tamil
% textbook p. 287, "Rules for \lfalse", 21 Dec 2026)
% (only where the box is a tcolorbox, as in the textbooks; the complete text frames it with framed)
\AddToHook{env/defish/begin}{\if@nobreak\ifdefined\tcbset\tcbset{defstyle/.append style={breakable=false}}\fi\fi}
% no negative stretch on a page: memoir puts \vskip-\parskip after a heading, and LaTeX after a figure placed in the
% text, to cancel the \parskip of the paragraph that follows; \parskip is 0pt plus 1pt, so this glue only takes away
% stretch, and where no paragraph follows (two figures in a row) the page's stretch could become negative: a page
% short of material then pulled its text up over its heading (Tamil complete text, section 53.9, 21 Dec 2026). Only
% the natural size of \parskip is taken away now.
\patchcmd{\@xsect}{\vskip-\parskip}{\vskip-\dimexpr\parskip\relax}{}{\PackageWarning{OLP}{\string\@xsect\space not patched}}
\patchcmd{\@addtocurcol}{\vskip-\parskip}{\vskip-\dimexpr\parskip\relax}{}{\PackageWarning{OLP}{\string\@addtocurcol\space not patched}}
% PDF bookmarks (Codex, 21 Dec 2026): a formula in a heading is written out instead of dropped ("β-reduction" and
% "βη-reduction" both read "-reduction", and "Q" vanished from the titles on representability in Q), and the term
% token in the title "Q has no complete, consistent, axiomatizable extensions" gives the translated term, not its key
% (also the λ of "λ-definable" and the K of "Rules for K", written with \lambd and \Ax)
\pdfstringdefDisableCommands{%
  \def\alpha{α}\def\beta{β}\def\gamma{γ}\def\delta{δ}\def\epsilon{ε}\def\varepsilon{ε}\def\eta{η}\def\theta{θ}%
  \def\lambda{λ}\def\mu{μ}\def\pi{π}\def\sigma{σ}\def\tau{τ}\def\phi{φ}\def\varphi{φ}\def\psi{ψ}\def\omega{ω}%
  \def\Gamma{Γ}\def\Delta{Δ}\def\Lambda{Λ}\def\Pi{Π}\def\Sigma{Σ}\def\Phi{Φ}\def\Psi{Ψ}\def\Omega{Ω}\def\aleph{ℵ}%
  \def\land{∧}\def\lor{∨}\def\lnot{¬}\def\lif{→}\def\liff{↔}\def\lfalse{⊥}\def\ltrue{⊤}\def\lforall{∀}\def\lexists{∃}%
  \def\forall{∀}\def\exists{∃}\def\neg{¬}\def\wedge{∧}\def\vee{∨}%
  \def\Nat{ℕ}\def\Int{ℤ}\def\Rat{ℚ}\def\Real{ℝ}\def\True{T}\def\False{F}\def\ZFminus{ZF⁻}%
  \def\lambd{λ}\def\Ax#1{#1}%
  \def\Th#1{#1}\def\Log#1{#1}\def\mathbf#1{#1}\def\mathrm#1{#1}\def\mathsf#1{#1}\def\mathbb#1{#1}%
  \let\@printtoken\OLP@pdftok}
% the !! token of a heading in a bookmark: !!{x}, !!^{x} (capitalized), !!a{x} and !!^a{x} (with the article); the
% flags are compared as whole arguments, so that a token that begins with "a" is not taken for the article (French
% complete text: "La théorie d'une structure" read "La théorie d'structure", 21 Dec 2026); a plural !!{x}s keeps a
% literal s in the bookmark (no heading uses it)
\ExplSyntaxOn
\cs_set:Npn \OLP@pdftok #1
  { \str_if_eq:nnTF {#1} {^} { \OLP@pdftok@cap } { \str_if_eq:nnTF {#1} {a} { \OLP@pdftok@art } { \usetoken {s} {#1} } } }
\cs_set:Npn \OLP@pdftok@cap #1
  { \str_if_eq:nnTF {#1} {a} { \OLP@pdftok@Art } { \usetoken {S} {#1} } }
\cs_set:Npn \OLP@pdftok@art #1 { \usetoken {a} {#1} ~ \usetoken {s} {#1} }
\cs_set:Npn \OLP@pdftok@Art #1 { \usetoken {A} {#1} ~ \usetoken {s} {#1} }
\ExplSyntaxOff
\makeatother
'''
FITBLOCK=r'''% Fitting (the words of this script are long): a chapter or part title whose widest word is wider than
% the line is set smaller, so that the word fits; a running head wider than the room beside the page
% number is scaled down; a display, proof tree or table wider than the line is scaled down to the line. What fits
% is set as before.
\usepackage{adjustbox}
% a web address (\url) may break between any two of its characters, so that an address alone on its line stays
% inside the margin (xurl; 21 Dec 2026)
\usepackage{xurl}
\setlength{\emergencystretch}{3em}
\makeatletter
\ExplSyntaxOn
\dim_new:N \g__olpfit_dim
\seq_new:N \l__olpfit_seq
\box_new:N \l__olpfit_box
\cs_new_protected:Npn \OLPfittitle #1#2
  {
    \dim_gzero:N \g__olpfit_dim
    \tl_if_in:nnF {#2} { $ }
      {
        \seq_set_split:Nnn \l__olpfit_seq { ~ } {#2}
        \seq_map_inline:Nn \l__olpfit_seq
          {
            \hbox_set:Nn \l__olpfit_box {##1}
            \dim_compare:nNnT { \box_wd:N \l__olpfit_box } > { \g__olpfit_dim }
              { \dim_gset:Nn \g__olpfit_dim { \box_wd:N \l__olpfit_box } }
          }
      }
    \dim_compare:nNnT { \g__olpfit_dim } > { \linewidth }
      {
        \iow_log:n { OLPfit:~title~set~smaller }
        \fontsize
          { \dim_eval:n { #1 * \dim_ratio:nn { \linewidth } { \g__olpfit_dim } * 97 / 100 } }
          { \dim_eval:n { #1 * \dim_ratio:nn { \linewidth } { \g__olpfit_dim } * 97 / 100 } }
        \selectfont
      }
  }
\ExplSyntaxOff
\renewcommand*{\printchaptertitle}[1]{%
  \chaptitlefont\OLPfittitle{\f@size pt}{#1}#1\\[-\baselineskip]%
  \hspace*{-20pt}%
  \smash{\color{OLPcolor}\rule{\barwidth}{350pt}}}
\renewcommand*{\printparttitle}[1]{\parttitlefont\OLPfittitle{\f@size pt}{#1}#1}
\newsavebox\OLP@fitbox
\newlength\OLP@fitwd
\newcommand*{\OLPfithead}[1]{%
  \setlength\OLP@fitwd{\dimexpr\linewidth-3em\relax}% inside memoir's head parbox
  \sbox\OLP@fitbox{#1}%
  \ifdim\wd\OLP@fitbox>\OLP@fitwd\wlog{OLPfit: running head scaled}%
    \resizebox{\OLP@fitwd}{!}{\usebox\OLP@fitbox}\else\usebox\OLP@fitbox\fi}
\AtBeginDocument{%
  \def\OLP@tmp{screen}%
  \ifx\OLPassetversion\OLP@tmp
    \makeoddhead{OLPpage}{\small\sffamily\color{OLPcolor}\OLPfithead{\leftmark}}{}{\color{OLPcolor}\sffamily\bfseries\thepage}%
    \makeevenhead{OLPpage}{\small\sffamily\color{OLPcolor}\OLPfithead{\leftmark}}{}{\color{OLPcolor}\sffamily\bfseries\thepage}%
  \else
    \makeoddhead{OLPpage}{\small\sffamily\color{OLPcolor}\OLPfithead{\rightmark}}{}{\color{OLPcolor}\sffamily\bfseries\thepage}%
    \makeevenhead{OLPpage}{\color{OLPcolor}\sffamily\bfseries\thepage}{}{\small\sffamily\color{OLPcolor}\OLPfithead{\leftmark}}%
  \fi}
% displays: measured first; one with \intertext, a tag or a label is left as it is
\newif\ifOLP@plain
% \in@ of the kernel, for an argument that may contain a blank line
\long\def\OLP@in#1#2{\long\def\OLP@in@##1#1##2##3\OLP@in@{\ifx\OLP@mark##2\in@false\else\in@true\fi}%
  \OLP@in@#2#1\OLP@mark\OLP@in@}
\long\def\OLP@checkplain#1{\OLP@plaintrue
  \OLP@in{\intertext}{#1}\ifin@\OLP@plainfalse\fi
  \OLP@in{\shortintertext}{#1}\ifin@\OLP@plainfalse\fi
  \OLP@in{\tag}{#1}\ifin@\OLP@plainfalse\fi
  \OLP@in{\notag}{#1}\ifin@\OLP@plainfalse\fi
  \OLP@in{\nonumber}{#1}\ifin@\OLP@plainfalse\fi
  \OLP@in{\label}{#1}\ifin@\OLP@plainfalse\fi}
\long\def\[#1\]{\OLP@checkplain{#1}%
  \ifOLP@plain\sbox\OLP@fitbox{$\displaystyle#1$}\fi
  \ifOLP@plain\ifdim\wd\OLP@fitbox>\linewidth\else\OLP@plainfalse\fi\fi
  \ifOLP@plain\wlog{OLPfit: display scaled from \the\wd\OLP@fitbox\space to \the\linewidth}%
    \begin{equation*}\resizebox{\linewidth}{!}{\usebox\OLP@fitbox}\end{equation*}%
  \else\begin{equation*}#1\end{equation*}\fi}
% proof trees (bussproofs, as open-logic.sty defines prooftree)
% (the finished proof is in the box register \thecur{myBox}; it is scaled there, and \DisplayProof places it)
\renewenvironment{prooftree}
  {\begin{center}\bottomAlignProof}
  {\edef\OLP@cur{\thecur{myBox}}%
   \ifdim\wd\OLP@cur>\linewidth
     \wlog{OLPfit: proof tree scaled from \the\wd\OLP@cur\space to \the\linewidth}%
     \setbox\OLP@cur=\hbox{\resizebox{\linewidth}{!}{\box\OLP@cur}}%
   \fi
   \DisplayProof\end{center}}
% tables in a table float
\newif\ifOLP@intable
\AtBeginEnvironment{table}{\OLP@intabletrue}
\BeforeBeginEnvironment{tabular}{\ifOLP@intable\begin{adjustbox}{max width=\linewidth}\fi}
\AfterEndEnvironment{tabular}{\ifOLP@intable\end{adjustbox}\fi}
% a web address (\url) may also break after a hyphen
\g@addto@macro\UrlBreaks{\do\-}
% a comma in an inline formula may end a line, with the penalty of a binary operator
\mathchardef\OLP@comma=\mathcode`\,
\mathcode`\,=32768
\begingroup\lccode`\~=`\,\lowercase{\endgroup\def~}{\OLP@comma\ifinner\penalty\binoppenalty\fi}
% the text of a link (\href) may break after a dot, as a web address does: only a text of plain characters
% (no command, no formula), and only where hyperref's \href@split is the one this was written for
\protected\long\def\OLP@breakdots#1{%
  \edef\OLP@tmpa{\detokenize{#1}}%
  \edef\OLP@tmpb{\noexpand\in@{\@backslashchar}{\OLP@tmpa}}\OLP@tmpb
  \ifin@\else\edef\OLP@tmpb{\noexpand\in@{\string$}{\OLP@tmpa}}\OLP@tmpb\fi
  \ifin@\expandafter\@firstoftwo\else\expandafter\@secondoftwo\fi
    {#1}{\OLP@breakdots@{#1}}}
\ExplSyntaxOn
\tl_new:N \l__olpfit_tl
\cs_new_protected:Npn \OLP@breakdots@ #1
  {
    \tl_set:Nn \l__olpfit_tl {#1}
    \tl_replace_all:Nnn \l__olpfit_tl { . } { . \penalty \exhyphenpenalty }
    \tl_use:N \l__olpfit_tl
  }
\ExplSyntaxOff
\begingroup
  \catcode`\$=6 \catcode`\#=12
  \gdef\OLP@hrefsplit@old$1#$2#$3\\$4{\hyper@@link{$1}{$2}{$4}\endgroup}%
  \gdef\OLP@hrefsplit@new$1#$2#$3\\$4{\hyper@@link{$1}{$2}{\OLP@breakdots{$4}}\endgroup}%
\endgroup
\AtBeginDocument{\ifx\href@split\OLP@hrefsplit@old\let\href@split\OLP@hrefsplit@new
  \else\PackageWarning{OpenLogic}{fitting: link texts are left as they are (hyperref's \string\href@split\space differs)}\fi}
\makeatother
'''

def fitcomplete(l,L,mode):
    """the fitting block for the complete text and the debug version (memoir with the styles of open-logic.sty, not the
    book class): the rules of the textbooks for displays, proof trees, tables and line breaks, without the book class's
    chapter and part titles and running heads, with the options of tb/<lang>.py; and the page numbers of the contents
    in a box as wide as four digits (memoir's 1.55em is too narrow for books of 1000 pages and more in a font with wide
    digits). None where the textbooks are set without fitting."""
    T=None
    if os.path.exists(R+'tb/%s.py'%l):
        sys.path.insert(0,R); T=importlib.import_module('tb.'+l)
    # every complete text gets it (21 Dec 2026: Spanish, a pdfLaTeX book without fitting, had 120 lines over 2pt);
    # COMPLETE_FIT = False in lang/<lang>.py turns it off
    if getattr(L,'COMPLETE_FIT',True) is False: return LINKWORDS
    F=FITBLOCK
    i=F.index('\\renewcommand*{\\printchaptertitle}[1]{%'); j=F.index('\\newsavebox\\OLP@fitbox')
    F=F[:i]+F[j:]
    i=F.index('\\newcommand*{\\OLPfithead}[1]{%'); j=F.index('% displays: measured first')
    F=F[:i]+F[j:]
    F=F.replace('% Fitting (the words of this script are long): a chapter or part title whose widest word is wider than\n'
                '% the line is set smaller, so that the word fits; a running head wider than the room beside the page\n'
                '% number is scaled down; a display, proof tree or table wider than the line is scaled down to the line. What fits\n'
                '% is set as before.\n',
                '% Fitting, as in the textbooks: a display, proof tree or table wider than the line is scaled down to the line;\n'
                '% what fits is set as before. The page numbers of the contents get a box as wide as four digits.\n',1)
    assert F.startswith('% Fitting, as in the textbooks'), F[:100]
    F=F.replace('\\makeatother\n',FITAMS+
        '% the contents: the page numbers in a box as wide as four digits of their font (memoir sets 1.55em)\n'
        '\\AtBeginDocument{%\n'
        '  \\settowidth{\\OLP@fitwd}{\\normalfont\\bfseries 0000}%\n'
        '  \\ifdim\\OLP@fitwd>\\@pnumwidth\\relax\n'
        '    \\wlog{OLPfit: page numbers of the contents \\the\\OLP@fitwd\\space wide}%\n'
        '    \\edef\\OLP@tmp{\\the\\OLP@fitwd}\\expandafter\\setpnumwidth\\expandafter{\\OLP@tmp}%\n'
        '    \\edef\\OLP@tmp{\\the\\dimexpr\\OLP@fitwd+1em\\relax}\\expandafter\\setrmarg\\expandafter{\\OLP@tmp}%\n'
        '  \\fi}\n'
        '% running heads (gitinfo2\'s giheadings, as the complete text uses): a head wider than the line, which memoir\n'
        '% would set on two lines (the page then runs a line too long), is scaled down to the line\n'
        '\\newcommand*{\\OLPfithead}[1]{%\n'
        '  \\sbox\\OLP@fitbox{#1}%\n'
        '  \\ifdim\\wd\\OLP@fitbox>\\linewidth\\wlog{OLPfit: running head scaled}%\n'
        '    \\resizebox{\\linewidth}{!}{\\usebox\\OLP@fitbox}\\else\\usebox\\OLP@fitbox\\fi}\n'
        '\\AtBeginDocument{%\n'
        '  \\ifcsname ps@giheadings\\endcsname\n'
        '    \\makeevenhead{giheadings}{}{}{\\OLPfithead{\\slshape\\leftmark}}%\n'
        '    \\makeoddhead{giheadings}{\\OLPfithead{\\slshape\\rightmark}}{}{}%\n'
        '  \\fi}\n'
        '\\makeatother\n',1)
    if getattr(T,'EMERGENCY',None):
        F=F.replace('\\setlength{\\emergencystretch}{3em}',EMERGENCYSET%(T.EMERGENCY,T.EMERGENCY))
    if getattr(T,'LINKLETTERS',False): F+=LINKLETTERS
    if getattr(T,'PHOTOGAP',None):
        F+=('%% the space a photo of the biographies takes is narrower here, so that the long words beside it fit\n'
            '\\makeatletter\n'
            '\\expandafter\\patchcmd\\csname\\string\\olphoto\\endcsname{{R}{1.2\\olphotowidth}}{{R}{%s\\olphotowidth}}{}%%\n'
            '  {\\PackageWarning{OpenLogic}{fitting: the space beside the photos is left as it is}}\n'
            '\\makeatother\n'%T.PHOTOGAP)
    # DISPLAYBREAKS = True in lang/<lang>.py: a display of several lines (align, gather) may break between its lines
    # (Punjabi: in Nastaliq the twelve lines of the proof of Loeb's theorem are taller than the page)
    if getattr(L,'DISPLAYBREAKS',False):
        F+=('% a display of several lines may break between them, at a high cost (amsmath: penalty 9999), where it would\n'
            '% otherwise run past the foot of the page: its lines are taller in this script\n'
            '\\allowdisplaybreaks[1]\n')
    return LINKWORDS+F
def add(l,L,N):
    # TBTEXTS=es: the texts of another language, to test a language's build before its own texts exist (tbtest.py)
    sys.path.insert(0,R); T=importlib.import_module('tb.'+os.environ.get('TBTEXTS',l))
    get=lambda p: N[p].decode('utf-8')
    # LOCALE: texts of open-logic-locale.sty that the localization lacks (LOCALIZATION.md asks for all of them), written with the
    # textbook's texts; they are appended to the locale file
    if getattr(T,'LOCALE','').strip():
        N['open-logic-locale.sty']=(get('open-logic-locale.sty').rstrip('\n')+'\n\n'+T.LOCALE.strip('\n')+'\n').encode('utf-8')
    c=get('open-logic-complete.tex'); mk=get('latexmkrc')
    mode=int(re.search(r'\$pdf_mode\s*=\s*(\d)',mk).group(1))
    I=re.search(r'\\newcommand\*\{\\ollangid\}\{([^}]*)\}',c).group(1)
    lines=[x for x in c.split('\n') if x.startswith((r'\newcommand*{\ollangid}',r'\newcommand*{\ollanguage}',r'\newcommand*{\olreferencelanguage}'))]
    fonts=re.search(r'\\input\{\\olpath/locale/\\ollangid/open-logic-(?:fonts|rtl)\.tex\}',c)
    assert (mode==1)==(fonts is None),(l,mode)
    head=('% For the localization: OpenLogic is four levels up, and the language of\n'
          '% the translation is set before the class is loaded\n'
          '\\newcommand*{\\olpath}{../../../..}\n'+'\n'.join(lines)+'\n')
    after=''
    # options the complete text passes to babel (Turkish: provide=*, so that babel takes the language from its locale files and
    # leaves : = ! as they are) go to the textbooks too, before the class loads babel
    bo=[x for x in c.split('\n') if re.match(r'\\PassOptionsToPackage\{[^}]*\}\{babel\}',x)]
    if bo: head+='% options for babel, as in the complete text\n'+'\n'.join(bo)+'\n'
    if mode!=1:
        head+=('%% Unicode fonts for the script of the translation (as in the complete\n'
               '%% text): math in Palatino, text fonts from open-logic-%s.tex\n'%('fonts' if 'fonts' in fonts.group(0) else 'rtl')+
               '\\newcommand*{\\OLPloadCoverSansFont}{}\n\\newcommand*{\\OLPloadSansFont}{}\n'
               '\\newcommand*{\\OLPloadMainFont}{}\n\\newcommand*{\\OLPloadMathFont}{\\usepackage{mathpazo}}\n')
        after=fonts.group(0)+'\n'
        if 'rtl' in fonts.group(0):
            # the series page of the class lists the editors in English; in a right-to-left book the line with the dagger
            # (a formula between two Latin runs) is set in reverse order: keep that line left to right
            after+=('% the line of the series page with the dagger stays left to right\n'
                    '\\usepackage{etoolbox}\n'
                    '\\AtBeginDocument{\\patchcmd{\\OLPfrontmatter}{Aldo Antonelli,$^\\dagger$ \\emph{University of California, Davis}}'
                    '{\\babelsublr{Aldo Antonelli,$^\\dagger$ \\emph{University of California, Davis}}}{}'
                    '{\\PackageWarning{OpenLogic}{series page: the line with the dagger was not found}}}\n')
        if mode==4:
            # LuaLaTeX writes PDF objects before the class loads pdfx, which then cannot set the PDF version of
            # PDF/A-1b (screen) or PDF/X-1a (print): set it first, with the pdfTeX names that luatex85 provides
            head=('% LuaLaTeX: the PDF version that pdfx needs, set before the class is loaded\n'
                  '\\RequirePackage{luatex85}\n\\pdfminorversion=3\n')+head
    # the fitting block (FIT); right-to-left books keep align* and multline* as they are (babel hooks into them)
    rtl=fonts is not None and 'rtl' in fonts.group(0)
    fitblock=FITBLOCK.replace('\\makeatother\n',FITAMS+'\\makeatother\n')
    # EMERGENCY in tb/<lang>.py: more stretch for a paragraph that cannot be set otherwise (default 3em)
    if getattr(T,'EMERGENCY',None):
        fitblock=fitblock.replace('\\setlength{\\emergencystretch}{3em}',EMERGENCYSET%(T.EMERGENCY,T.EMERGENCY))
    # LINKLETTERS = True in tb/<lang>.py: a web address in a link text may break between its letters
    if getattr(T,'LINKLETTERS',False): fitblock+=LINKLETTERS
    # PHOTOGAP in tb/<lang>.py: the width of the space a photo takes, in photo widths (1.2 in open-logic.sty); less
    # space beside the photo leaves more room for the long words of the text beside it
    if getattr(T,'PHOTOGAP',None):
        fitblock+=('%% the space a photo of the biographies takes is narrower here, so that the long words beside it fit\n'
                   '\\makeatletter\n'
                   '\\expandafter\\patchcmd\\csname\\string\\olphoto\\endcsname{{R}{1.2\\olphotowidth}}{{R}{%s\\olphotowidth}}{}%%\n'
                   '  {\\PackageWarning{OpenLogic}{fitting: the space beside the photos is left as it is}}\n'
                   '\\makeatother\n'%T.PHOTOGAP)
    cls=lambda o: '\\documentclass[%s]{../../../../sty/open-logic-book}\n'%o
    O={}
    # drivers
    t=rd(E+'slc-screen.tex')
    t=sub(t,cls('screen').replace('../../../../','../../'),head+cls('screen')+after)
    t=sub(t,'\\newcommand{\\olpath}{../..}\n','% \\newcommand{\\olpath}{../..} (set above)\n')
    if getattr(T,'COVER_SCREEN',''): t=sub(t,'\\usepackage[all]{nowidow}\n','\\usepackage[all]{nowidow}\n\n% the title of the translation is longer: smaller type on the cover\n'+T.COVER_SCREEN+'\n')
    if getattr(T,'FIT',getattr(L,'TB_FIT',mode!=1)): t=sub(t,'\\begin{document}\n',fitblock+'\n\\begin{document}\n')
    t=sub(t,'\\begin{document}\n',LINKWORDS+'\n\\begin{document}\n')
    O['slc-screen.tex']=t
    t=rd(E+'slc-print.tex')
    if mode!=1: t=sub(t,'\\pdfminorversion=3\n','% \\pdfminorversion=3 (pdfTeX only)\n')
    t=sub(t,cls('print').replace('../../../../','../../'),head+cls('print')+after)
    t=sub(t,'\\newcommand{\\olpath}{../../}\n','% \\newcommand{\\olpath}{../../} (set above)\n')
    if getattr(T,'FIT',getattr(L,'TB_FIT',mode!=1)): t=sub(t,'\\begin{document}\n',fitblock+'\n\\begin{document}\n')
    t=sub(t,'\\begin{document}\n',LINKWORDS+'\n\\begin{document}\n')
    O['slc-print.tex']=t
    t=rd(E+'slc-print-cover.tex')
    t=sub(t,cls('cover').replace('../../../../','../../'),head+cls('cover')+after)
    t=sub(t,'\\def\\olpath{../../}\n','% \\def\\olpath{../../} (set above)\n')
    pdf='slc-print-%s.pdf'%I
    count={1:'\\pdfximage{%s}\\edef\\olpages{\\the\\pdflastximagepages}'%pdf,
           5:'\\edef\\olpages{\\number\\XeTeXpdfpagecount "%s" }'%pdf,
           4:'\\saveimageresource{%s}\\edef\\olpages{\\the\\lastsavedimageresourcepages}'%pdf}[mode]
    t=sub(t,'\\setOLPpagenumber{436}\n','%% the width of the spine: the number of pages of the print version\n'
          '\\IfFileExists{%s}{%s}{\\PackageError{OpenLogic}{Typeset slc-print.tex first}{}}\n'
          '\\expandafter\\setOLPpagenumber\\expandafter{\\olpages}\n'%(pdf,count))
    if getattr(T,'COVER_PRINT',''): t=sub(t,'\\begin{document}\n','% the title of the translation is longer: smaller type on the cover\n'+T.COVER_PRINT+'\n\n\\begin{document}\n')
    O['slc-print-cover.tex']=t
    # the text of the book
    bio=re.search(r'\\olchapter\{his\}\{bio\}\{([^}]*)\}',get('content/history/biographies/biographies.tex')).group(1)
    t=rd(E+'slc.tex')
    t=sub(t,'{\\section*{Summary}\\addcontentsline{toc}{section}{Summary}','{\\section*{%s}\\addcontentsline{toc}{section}{%s}'%(T.SUMMARY,T.SUMMARY))
    # the entry of the appendices in the contents is written on their part page, where memoir has set the link target, not after
    # that page has gone out (then the contents give the next page); Codex (GPT-6.3 Astra, reasoning effort max), 21 Dec 2026
    t=sub(t,'\\part*{Appendices}\\addcontentsline{toc}{part}{Appendices}',
          '%% the entry in the contents is written on the part page itself (memoir has set its link target there)\n'
          '\\AddToHookNext{cmd/mempartstarinfo/after}{\\addcontentsline{toc}{part}{%s}}\n\\part*{%s}'%(T.APPENDICES,T.APPENDICES))
    t=sub(t,'\\def\\figurename{Fig.}','\\def\\figurename{%s}'%T.FIG)
    t=sub(t,'\\chapter{Biographies}','\\chapter{%s}'%bio)
    t=sub(t,'\\printglossaries','\\printglossary[title={%s},toctitle={%s}]'%(T.GLOSSARY,T.GLOSSARY))
    t=sub(t,'\\olimport*{\\olpath/content/open-logic-about}','\\olimport*{\\olpath/locale/\\ollangid/content/open-logic-about}')
    O['slc.tex']=t
    O['slc-metadata.tex']=('%% Metadata for slc\n\n\\setOLPbooktitle[%s]{%s}\n\\setOLPbooksubtitle{%s}\n\\setOLPauthor{Richard Zach}\n'
        '\\setOLPbookversion{%s}{%s}\n\\setOLPsourcelink{https://github.com/KokunoYumeto/%s/tree/main/textbooks/sets-logic-computation}\n'
        '\\setOLPauthorlink{https://richardzach.org/}\n\n'
        '%% the translation was made by artificial intelligence\n'
        '\\renewcommand*{\\olremixedby}{%s\\\\[.6ex]{\\normalsize %s}}\n'
        '\\let\\olOrigColophon\\olcolophon\n\\renewcommand*{\\olcolophon}{%s\\par\\olOrigColophon}\n'
        %(T.TITLE_SHORT,T.TITLE,T.SUBTITLE,T.VERSION[0],T.VERSION[1],L.REPO,T.REMIXED,T.AILINE,T.AICOLOPHON))
    t=rd(E+'slc-config.sty'); n0=len(t)
    t=re.sub(r'\\settexttoken\{(enumerable|nonenumerable|denumerable)\}[^\n]*\n','',t)
    assert len(t)<n0
    if T.TOKENS: t=sub(t,'\\tagtrue{defIff,defTrue}','% the words of the translation for "countable"\n'+T.TOKENS.strip('\n')+'\n\n\\tagtrue{defIff,defTrue}')
    O['slc-config.sty']=t
    O['slc-envs.sty']=rd(E+'slc-envs.sty')
    xmp=('\\Title{%s: %s}\n\\Author{Richard Zach\\sep Open Logic Project}\n\\Language{%s}\n\\Keywords{%s}\n'
         '\\Copyright{CC BY 4.0}\n\\PublicationType{book}\n\\URLlink{https://github.com/KokunoYumeto/%s}\n'
         %(T.TITLE,T.SUBTITLE,T.LANGCODE,'\\sep '.join(T.KEYWORDS),L.REPO))
    for x in ('slc-screen.xmpdata','slc-screen-%s.xmpdata'%I,'slc-print-%s.xmpdata'%I): O[x]=xmp
    # reader variants of the same text (lang/<l>.py VARIANTS = {suffix: (comment, preamble)}), e.g. Arabic with Eastern digits in
    # formulas: a driver that sets the variant and inputs the book's driver, and the metadata for its job name
    for suf,(com,pre,*_) in getattr(L,'VARIANTS',{}).items():
        for j in ('slc-screen','slc-print'):
            O['%s-%s.tex'%(j,suf)]='%% %s\n%s\n\\input{%s.tex}\n'%(com,pre,j)
            O['%s-%s-%s.xmpdata'%(j,suf,I)]=xmp
    O['include/preface.tex']=T.PREFACE.strip('\n')+'\n'
    O['include/glossary.tex']=T.GLOSSARY_TEX.strip('\n')+'\n'
    for k,v in T.SUMMARIES.items(): O['include/summary-%d.tex'%k]=v.strip('\n')+'\n'
    O['Makefile']=('# %s\n# Makefile\n\n# YOU DO NOT HAVE TO USE THIS MAKEFILE\n'
        '# Just run latexmk -r ../../latexmkrc on whichever tex file you want to compile\n\n'
        '.PHONY: FORCE_MAKE all print clean\n\nall: slc-screen-@.pdf slc-print-@.pdf slc-print-cover-@.pdf index.html\n\n'
        'print: slc-print-@.pdf slc-print-cover-@.pdf\n\n# the cover reads the number of pages of the print version\n'
        'slc-print-cover-@.pdf: slc-print-@.pdf\n\n%%-@.pdf: %%.tex FORCE_MAKE\n\tlatexmk -r ../../latexmkrc $<\n\n'
        '# the page of the book on builds.openlogicproject.org, made from README.md\n'
        'index.html: README.md ../../../../misc/index-template.html slc-screen-@.pdf\n'
        '\tconvert slc-screen-@.pdf[0] slc.png\n'
        '\tpandoc --template ../../../../misc/index-template.html -f markdown -t html -o index.html README.md\n\n'
        'clean:\n\tlatexmk -r ../../latexmkrc -c slc-screen.tex slc-print.tex slc-print-cover.tex\n'%T.TITLE).replace('@',I)
    # builds.openlogicproject.org (Richard Zach, 20 Dec 2026): the index pages come from the README.md of each textbook and
    # the INDEX.md of the localization, each with a YAML block at the end; the textbook README has absolute links.
    # The labels of the downloads are the translators' own, from README_LINE.
    REPO='https://github.com/KokunoYumeto/'+L.REPO; DL=REPO+'/releases/latest/download/'
    KINDS=('slc-screen-','slc-print-','slc-print-cover-'); lab={}
    for m in re.finditer(r'\[([^\]]+)\]\(([^)\s]+)\)',T.README_LINE):
        for k in KINDS:
            if m.group(2).endswith('/'+k+I+'.pdf'): lab.setdefault(k,m.group(1))
    assert set(lab)==set(KINDS),('README_LINE: the three downloads',lab)
    shelf=re.match(r'\*\*(.+?):\*\*',T.README_LINE.strip()).group(1).strip()
    def absolute(s):
        def f(m):
            u=m.group(1)
            return m.group(0) if re.match(r'(https?:|mailto:|#)',u) else ']('+urllib.parse.urljoin(REPO+'/blob/main/'+D,u)+')'
        return re.sub(r'\]\(([^)\s]+)\)',f,s)
    rm=absolute(T.README.strip('\n')).split('\n\n')
    assert rm[0].startswith('# ') and '\n' not in rm[0], 'README: the title line'
    intro=rm[1]; assert not intro.startswith(('#','-','[','!')), 'README: the first paragraph'
    cover='[![%s](%sslc-%s.png)](%sslc-screen-%s.pdf)'%(T.TITLE,DL,I,DL,I)
    dls='\n'.join('- [%s](%s%s%s.pdf)'%(lab[k],DL,k,I) for k in KINDS)
    # each reader variant (VARIANTS: suffix, comment, preamble, label) gets its screen and print downloads
    VAR=[(s,v[2]) for s,v in getattr(L,'VARIANTS',{}).items() if len(v)>2]
    vdl=''.join('\n- [%s، %s](%s%s%s-%s.pdf)'%(lab[k],lb,DL,k,s,I) for s,lb in VAR for k in ('slc-screen-','slc-print-'))
    dls+=vdl
    O['README.md']='\n\n'.join([rm[0],cover,intro,dls]+rm[2:])+'\n'
    ix=get('INDEX.md'); k=ix.find('open-logic-debug-%s.pdf'%I); assert k>0, 'INDEX.md: no debug line'
    e=ix.find('\n\n',k); assert e>0
    sec=('## %s\n\n### [*%s (Sets, Logic, Computation)*](%s)\n\n[![](%sslc.png)](%s)%s\n\n'
         '- [%s](%sslc-screen-%s.pdf)\n- [%s](%sslc-print-%s.pdf)%s\n- [GitHub](%s/tree/main/%s): `%s`\n'
         %(shelf,T.TITLE,D,D,D,intro,lab['slc-screen-'],D,I,lab['slc-print-'],D,I,vdl,REPO,D.rstrip('/'),D.rstrip('/')))
    if sec not in ix: N['INDEX.md']=(ix[:e+2]+sec+'\n'+ix[e+2:]).encode('utf-8')
    O['LICENSE.md']=rd(E+'LICENSE.md')
    for k,v in O.items(): N[D+k]=v.encode('utf-8')
    for f in sorted(os.listdir(ILL)): N[D+'illustrations/'+f]=open(ILL+f,'rb').read()
    # the Makefile of the localization also makes the textbooks
    m=get('Makefile')
    if 'TEXTBOOKS =' not in m:
        m=sub(m,'.PHONY : FORCE_MAKE all everything clean clean-all','.PHONY : FORCE_MAKE all everything textbooks clean clean-all')
        m=sub(m,'everything: $(ALLPDFFILES) index.html\n','everything: $(ALLPDFFILES) index.html\n\nTEXTBOOKS = sets-logic-computation incompleteness-computability boxes-and-diamonds set-theory intermediate-logic what-if sequents-proofs-types\n\n'
              'textbooks: FORCE_MAKE\n\tfor text in $(TEXTBOOKS) ; do \\\n\t\t$(MAKE) -C textbooks/$$text all ;\\\n\tdone\n')
        N['Makefile']=m.encode('utf-8')
    # the README of the localization names the textbook, after the line with the download of the complete text
    if getattr(T,'README_LINE',''):
        r=get('README.md'); k=r.find('/releases/latest/download/open-logic-complete-')
        assert k>0 and T.README_LINE not in r, 'README: no download line'
        e=r.index('\n',k); r=r[:e+1]+'\n'+T.README_LINE.strip('\n')+'\n'+r[e+1:]
        N['README.md']=r.encode('utf-8')
    return sorted(O)

if __name__=='__main__':
    sys.path.insert(0,R); l=sys.argv[1]; L=importlib.import_module('lang.'+l); N={}
    for d,_,fs in os.walk(R+'min/'+l):
        for f in fs:
            p=os.path.join(d,f); N[os.path.relpath(p,R+'min/'+l).replace('\\','/')]=open(p,'rb').read()
    print(add(l,L,N))
