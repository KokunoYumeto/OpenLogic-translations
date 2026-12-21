# shared pieces of the plain localizations
# the glossary rule of latexmk. makeindex reads a copy of the .glo in which babel's \babelsublr{N} (right-to-left
# books write their page numbers so) is the plain number, and the group headings it writes are given plain labels:
# for a sort key outside ASCII it writes the first byte of the first letter, which is not UTF-8 (the index style
# of the textbooks does not print these headings)
OLGLOSS=r'''# Glossary: makeindex reads a copy of the .glo with the page numbers plain (right-to-left books write
# them as \babelsublr{N}); the group headings it writes get plain labels g1, g2, ..., because for a key
# outside ASCII it writes the first byte of the first letter (the index style does not print them)
add_cus_dep('glo','gls',0,'olgloss');
sub olgloss {
  my ($base)=@_;
  open(my $in,'<:raw',"$base.glo") or return 1;
  my $t=do { local $/; <$in> }; close $in;
  $t =~ s/\\babelsublr\s*\{([0-9ivxlcdm]+)\}/$1/gi;
  open(my $out,'>:raw',"$base-plain.glo") or return 1; print $out $t; close $out;
  my $r=system('makeindex','-s',"$base.ist",'-t',"$base.glg",'-o',"$base.gls","$base-plain.glo");
  if (open(my $g,'<:raw',"$base.gls")) {
    my $s=do { local $/; <$g> }; close $g; my $n=0;
    $s =~ s/\\glsgroupheading\{[^}]*\}/'\\glsgroupheading{g'.(++$n).'}'/ge;
    open(my $o,'>:raw',"$base.gls") or return 1; print $o $s; close $o;
  }
  return $r;
}
'''
def latexmkrc(mode,i,c1,c2,c3):
    return '''# %s
$pdf_mode = %d;

# %s
$jobname = '%%A-%s';

# %s
'''%(c1,mode,c2,i,c3)+OLGLOSS
MODE={1:'pdfLaTeX',5:'XeLaTeX',4:'LuaLaTeX'}
def makefile(i,name,mode,head,rev,books=''):
    return r'''# Open Logic Project, @N@ localization (clone it as locale/@I@ of an OpenLogic checkout)
# Makefile

# YOU DO NOT HAVE TO USE THIS MAKEFILE
# Just run latexmk on whichever tex file you want to compile
# The job of this makefile is to compile *everything*

# Requires latexmk https://www.ctan.org/pkg/latexmk/ and @E@.
# The file latexmkrc chooses @E@ and adds -@I@ to the names of the PDFs.
# The index page also requires pandoc http://pandoc.org/

.PHONY : FORCE_MAKE all everything@P@ clean clean-all

ALLTEXFILES = open-logic-debug.tex open-logic-complete.tex \
	$(shell grep 'INPUT content/.*/.*\.tex' open-logic-debug-@I@.fls | uniq | sed 's/INPUT //g' )

ALLPDFFILES = $(ALLTEXFILES:.tex=-@I@.pdf)

all: open-logic-debug-@I@.pdf open-logic-complete-@I@.pdf index.html

everything: $(ALLPDFFILES) index.html
@T@
%-@I@.pdf : %.tex FORCE_MAKE
	latexmk -r latexmkrc -cd $<

clean:
	latexmk -r latexmkrc -cd -c $(ALLTEXFILES)

clean-all:
	latexmk -r latexmkrc -cd -C $(ALLTEXFILES)

index.html: FORCE_MAKE
	cp INDEX.md index-@I@.md
	echo "<h2>@H@</h2>" >> index-@I@.md
	../../misc/htmltoc content content | sed -e "1d" -e 's/\.pdf>/-@I@.pdf>/g' >> index-@I@.md
	echo "<p>@R@ <code>" >> index-@I@.md
	grep shash .git/gitHeadInfo.gin |sed 's/[^{]*{\([^}]*\)},/\1/' >>index-@I@.md
	grep authsdate .git/gitHeadInfo.gin |sed 's/[^{]*{\([^}]*\)},/(\1)/' >> index-@I@.md
	echo "</code></p>" >> index-@I@.md
	pandoc index-@I@.md --template ../../misc/index-template.html -o index.html
'''.replace('@P@',' textbooks' if books else '').replace('@T@','''
TEXTBOOKS = %s

textbooks: FORCE_MAKE
	for text in $(TEXTBOOKS) ; do \\
		$(MAKE) -C textbooks/$$text all ;\\
	done
'''%books if books else '').replace('@I@',i).replace('@N@',name).replace('@E@',MODE[mode]).replace('@H@',head).replace('@R@',rev)
GITIGNORE='''*.aux
*.log
*.out
*.toc
*.fls
*.prb
*.pcr
*.thm
*.xdv
*.bbl
*.blg
*.glo
*.gls
*.glg
*.ist
*.lof
*.lot
*.xmpi
*.fdb_latexmk
*.synctex.gz
*.run.xml
/open-logic-*.pdf
/content/**/*.pdf
/textbooks/*/*.pdf
/textbooks/*/*.png
index.html
index-*.md
'''
CLONE='''git clone https://github.com/OpenLogicProject/OpenLogic
cd OpenLogic/assets
git clone https://github.com/OpenLogicProject/photos
git clone https://github.com/OpenLogicProject/portraits
cd ../locale
git clone https://github.com/KokunoYumeto/%s %s
cd %s
latexmk open-logic-complete
cd content/first-order-logic/completeness
latexmk -r ../../../latexmkrc completeness'''
def pdf(repo,i,f='open-logic-complete'): return 'https://github.com/KokunoYumeto/%s/releases/latest/download/%s-%s.pdf'%(repo,f,i)
ENGLISH='''*In English:* this repository has the layout of an OpenLogic localization. Clone it as `locale/%s` of an OpenLogic checkout and run `latexmk` (%s) as above, on the complete text or on any section, chapter or part. It compiles with the version of OpenLogic that uses `cleveref` and with the one that uses `zref-clever`. Corrections are welcome as pull requests to the files in `content/`, or as remarks on a term (“X should be translated as Y”) in an issue.'''
T1MAIN='\\usepackage[T1]{fontenc}\n\\usepackage{mathpazo}\n\\usepackage{helvet}\n\\usepackage{courier}\n'
T1SHORT='\\usepackage[T1]{fontenc}\n\\usepackage{lmodern}\n'
def cff(title,abstract,repo,message,translators):
    return '''cff-version: 1.2.0
message: "%s"
title: "%s"
type: software
authors:
  - name: "Open Logic Project"
repository-code: "https://github.com/KokunoYumeto/%s"
license: CC-BY-4.0
abstract: >-
  %s
preferred-citation:
  type: book
  title: "%s"
  authors:
    - name: "Open Logic Project"
  translators:
%s  year: 2026
  url: "https://github.com/KokunoYumeto/%s"
references:
  - type: book
    title: "Open Logic Text"
    authors:
      - name: "Open Logic Project"
    url: "https://openlogicproject.org/"
'''%(message,title,repo,abstract,title,''.join('    - name: "%s"\n'%x for x in translators),repo)

import re
def terms(t):
    r"""the \settexttoken lines and the \definetoken lines of a term file, in order, without comments"""
    s=[x.strip() for x in t.split('\n') if re.match(r'\s*\\settexttoken\s*\{',x)]; d=[x.strip() for x in t.split('\n') if re.match(r'\s*\\definetoken\s*\{',x)]
    return s,d
# !!a{...} with a term whose article is empty: no space is left behind, and !!^a{...} prints the term with a capital
NOARTICLE=r"""\makeatletter
\RenewDocumentCommand \@printtoken { t^ ta m !ts } {%
  \IfBooleanTF {#1}%
    {\IfBooleanTF {#2}%
      {\ifcsstring{TOK@A@#3}{}%
        {\IfBooleanTF {#4}{\printtoken{P}{#3}}{\printtoken{S}{#3}}}%
        {\Article{#3}~\IfBooleanTF {#4}{\printtoken{p}{#3}}{\printtoken{s}{#3}}}}%
      {\IfBooleanTF {#4}{\printtoken{P}{#3}}{\printtoken{S}{#3}}}}%
    {\IfBooleanTF {#2}%
      {\ifcsstring{TOK@a@#3}{}{}{\article{#3}~}}%
      {}%
     \IfBooleanTF {#4}{\printtoken{p}{#3}}{\printtoken{s}{#3}}}%
}
\makeatother
"""
NOART=r"""\makeatletter
\RenewDocumentCommand \@printtoken { t^ ta m !ts } {%
  \IfBooleanTF {#4}{\printtoken{p}{#3}}{\printtoken{s}{#3}}}
\makeatother
"""
def indcase(atomic,problem):
    return r"""\RenewDocumentCommand \indcase { s t{!} m m +m }{%%
  \DeclareDocumentMacro \indfrm {#3}%%
  \DeclareDocumentMacro \indfrmp {#3}%%
  \DeclareDocumentMacro \indcomplex {#4}%%
  \IfBooleanTF{#1}{$#3$ %s: }{$#3 \ident #4$: }%%
  \IfBooleanTF{#2}{%s}{#5}}
"""%(atomic,problem)
def stages(t):
    """the names of the principles about stages, from open-logic-native-helpers.sty or the term file"""
    out=[]
    for k in('stageshier','stagesord','stagesacc','stagessucc','stagesinf','limofsize','stagesinex','stagescofin'):
        m=re.search(r'\\renewcommand\*?\\'+k+r'(\{\\emph\{.*?\}\})%?\n',t); out.append('\\renewcommand\\'+k+m.group(1))
    return '\n'.join(out)+'\n'
def helpers(l):
    import zipfile
    z=zipfile.ZipFile('F:/olp_lang_20261220/repos/%s.zip'%l); n=z.namelist()[0].split('/')[0]+'/'
    return z.read(n+'open-logic-native-helpers.sty').decode('utf-8').replace('\r\n','\n')
def indic_fonts(babel,script,reg,bold,path='',com=''):
    o='[Path=\\olpath/locale/\\ollangid/fonts/%s,Script=%s,\n  BoldFont=%s,\n  ItalicFont=%s,ItalicFeatures={FakeSlant=.15},\n  BoldItalicFont=%s,BoldItalicFeatures={FakeSlant=.15}]{%s}\n'%(path,script,bold,reg,bold,reg)
    return com+r'''\PassOptionsToPackage{provide=*}{babel}
\usepackage[no-math]{fontspec}
\setmainfont{TeX Gyre Pagella}
\setsansfont{TeX Gyre Heros}
\setmonofont{TeX Gyre Cursor}
% so that text copied from the PDF, or searched in it, is the text as written
\XeTeXgenerateactualtext=1
\AddToHook{package/babel/after}{%
\babelprovide[import,onchar=ids fonts]{english}
\babelfont[english]{rm}{TeX Gyre Pagella}
\babelfont[english]{sf}{TeX Gyre Heros}
\babelfont[english]{tt}{TeX Gyre Cursor}
\babelprovide[import,onchar=ids fonts]{'''+babel+'}\n'+''.join('\\babelfont[%s]{%s}%s'%(babel,f,o) for f in('rm','sf','tt'))+'''}
'''
FONTIN='\\input{\\olpath/locale/\\ollangid/open-logic-fonts.tex}\n'

def ensure(babel):
    return r"""
% babel sets the fixed texts of a language that it loads from its locale files
% inside a language switch. The address of the source has to stay without it.
\babelensure[exclude=\OLTlinkname]{"""+babel+'}\n'
MARKS=re.compile(r'^[ \t]*%+[ \t]*(?:SEGMENT OLP-|(?:LOCAL )?SOURCE CORRECTION|F\d-\d+|[A-Z]{2,4}-[A-Z]{2,5}-\d+|OLSIZ-\d+|Keep the .*(?:panel|heading|rule)|Read only when this chapter is the focused|This sentinel is read only|(?:subfiles )?discards this preamble|\w+ translation \([\w-]+\) of Open Logic commit)[^\n]*\n',re.M)
def tidy(p,t):
    """take out marks and layout commands of ours that Richard's text does not have; the former text stays on the archive branch"""
    t=MARKS.sub('',t)
    t=re.sub(r'\\iftag\{FOL\}\{\}\{%\n\s*\\typeout\{[^}]*\}%\n\s*\\Needspace\{[^}]*\}%\n\}%\n','',t)
    t=re.sub(r'\\ifdefstring\{\\oljobname\}\{open-logic-complete\}\{%\n\s*\\typeout\{[^}]*\}%\n\s*\\Needspace\{[^}]*\}%\n\}\{\}%\n','',t)
    t=re.sub(r'^[ \t]*\\Needspace\{\d+\\baselineskip\}[ \t]*(?:%[^\n]*)?\n','',t,flags=re.M)
    t=t.replace(r'\unskip\nobreak\hfill\nobreak\openbox\NoEndMark','').replace(r'\iftag{FOL}{}{}','')
    return t
NOCASE=r'''\AddToNoCaseChangeList{\Log}
'''
def latinfont(p):
    """accented Latin letters and the bibliography in the Latin text font"""
    return r"""\newfontfamily\ollatinfont{TeX Gyre Pagella}
"""
RTLIN='\\input{\\olpath/locale/\\ollangid/open-logic-rtl.tex}\n'
def rtl_lua(babel,imp,head,font):
    """fonts and direction for a right-to-left language with LuaLaTeX"""
    return head+r"""
% babel: text in both directions, and right-to-left lists, tables, contents
\PassOptionsToPackage{provide=*,bidi=basic,
  layout=sectioning lists contents footnotes captions tabular graphics extras}{babel}

\usepackage[no-math]{fontspec}
\setmainfont{TeX Gyre Pagella}
\setsansfont{TeX Gyre Heros}
\setmonofont{TeX Gyre Cursor}
% The whole path, because luaotfload keeps the path of a font in its cache and
% chapters are compiled in other folders
\edef\olfontpath{\directlua{tex.sprint((lfs.currentdir():gsub("\string\\","/")))}/\olpath/locale/\ollangid/fonts/}
\AddToHook{package/babel/after}{%
  \babelprovide[import,onchar=ids fonts]{english}
  \babelfont[english]{rm}{TeX Gyre Pagella}
  \babelfont[english]{sf}{TeX Gyre Heros}
  \babelfont[english]{tt}{TeX Gyre Cursor}
  \babelprovide[import=@I@,main,onchar=ids fonts]{@B@}
  \babelfont[@B@]{rm}@F@
  \babelfont[@B@]{sf}@F@
  \babelfont[@B@]{tt}@F@
}

\makeatletter
\AddToHook{begindocument/end}{%
  % The entries of the bibliography are in English, from left to right
  \def\bibpreamble{\selectlanguage{english}}%
  % The line of the revision in the footer is English too
  \ifdefined\@gitFootRev
    \renewcommand{\@gitFootRev}{\babelsublr{Release\gitRels: \gitAbbrevHash{} (\gitAuthorDate)}}%
  \fi
  % Proof trees: the premises stand from left to right
  \let\ol@prepAxiom\prepAxiom
  \let\ol@DisplayProof\DisplayProof
  \def\prepAxiom{%
    \ifnum\theLevel=0
      \ifmmode\else\ifnum\bbl@thetextdir>\z@
        \leavevmode
        \begingroup\bbl@setdirs\z@
        \def\DisplayProof{\ol@DisplayProof\endgroup\ignorespaces}%
      \fi\fi
    \fi
    \ol@prepAxiom}%
  % Links: babel's direction nodes can leave a link open across a change of direction or a line break, and the
  % link area then spans the whole line or runs off the page. This closes and reopens each link at those places
  % and drops empty ones; the printed text does not change. (Gemini 4 Neon at extra high effort, 21 Dec 2026;
  % checked on the Classical Arabic edition by Codex, GPT-6.3 Astra at reasoning effort max.)
  \directlua{
    local DIR = node.id('dir')
    local WHATSIT = node.id('whatsit')
    local HLIST = node.id('hlist')
    local VLIST = node.id('vlist')
    local GLYPH = node.id('glyph')
    local RULE = node.id('rule')
    local DISC = node.id('disc')
    local START_LINK = node.subtype('pdf_start_link') or 19
    local END_LINK = node.subtype('pdf_end_link') or 20
    local function is_visible(n)
      local id = n.id
      return id == GLYPH or id == RULE or id == HLIST or id == VLIST or id == DISC
    end
    local function has_visible_between(a, b)
      local n = a
      while n and not (n == b) do
        if is_visible(n) then return true end
        n = n.next
      end
      return false
    end
    local function balance_line(head, active)
      local n = head
      if active then
        local first_vis = head
        while first_vis and not is_visible(first_vis) and not (first_vis.id == DIR) do
          first_vis = first_vis.next
        end
        local sl = node.copy(active)
        if first_vis then
          head = node.insert_before(head, first_vis, sl)
        else
          head = node.insert_before(head, head, sl)
        end
        active = sl
        n = sl.next
      end
      while n do
        local nxt = n.next
        if n.id == WHATSIT and n.subtype == START_LINK then
          active = n
        elseif n.id == WHATSIT and n.subtype == END_LINK then
          active = nil
        elseif n.id == DIR and active then
          local el = node.new(WHATSIT, END_LINK)
          local sl = node.copy(active)
          head = node.insert_before(head, n, el)
          head = node.insert_after(head, n, sl)
          active = sl
        end
        n = nxt
      end
      local carry = nil
      if active then
        carry = node.copy(active)
        local last_vis = nil
        local scan = active.next
        while scan do
          if is_visible(scan) then last_vis = scan end
          scan = scan.next
        end
        local el = node.new(WHATSIT, END_LINK)
        if last_vis then
          head = node.insert_after(head, last_vis, el)
        else
          head = node.insert_after(head, active, el)
        end
      end
      local cur = head
      while cur do
        if cur.id == WHATSIT and cur.subtype == START_LINK then
          local scan = cur.next
          local found_end = nil
          while scan do
            if scan.id == WHATSIT and scan.subtype == END_LINK then
              found_end = scan
              break
            elseif scan.id == WHATSIT and scan.subtype == START_LINK then
              break
            end
            scan = scan.next
          end
          if found_end and not has_visible_between(cur.next, found_end) then
            local after = found_end.next
            head = node.remove(head, cur)
            node.free(cur)
            head = node.remove(head, found_end)
            node.free(found_end)
            cur = after
          else
            cur = cur.next
          end
        else
          cur = cur.next
        end
      end
      return head, carry
    end
    local function walk_vlist(head)
      local active = nil
      for line in node.traverse_id(HLIST, head) do
        if line.head then
          local needs = not (active == nil)
          if not needs then
            for n in node.traverse_id(WHATSIT, line.head) do
              if n.subtype == START_LINK or n.subtype == END_LINK then
                needs = true
                break
              end
            end
          end
          if needs then
            line.head, active = balance_line(line.head, active)
          end
        end
      end
      if active then node.free(active) end
      return head
    end
    if not luatexbase.is_active_callback('post_linebreak_filter', 'olp.rtl_link_balance') then
      luatexbase.add_to_callback('post_linebreak_filter', walk_vlist, 'olp.rtl_link_balance')
    end
  }%
}

% Debug builds: the labels in the margin are set from left to right, and
% labels inside a long table are not shown (marginnote does not end there)
\newcommand\ol@marginltr{%
  \ifnum\bbl@thetextdir>\z@
    \def\llap##1{\hb@xt@\z@{\babelsublr{\hss##1}}}%
    \def\rlap##1{\hb@xt@\z@{\babelsublr{##1\hss}}}%
  \fi
  \bbl@setdirs\z@
  \let\@mn@if@RTL\@secondoftwo}
\AddToHook{package/marginnote/after}{%
  \xpatchcmd\@mn@@@marginnote{\vbox to\z@}{\ol@marginltr\vbox to\z@}{}{}}
\AddToHook{env/longtable/begin}{%
  \ifdefined\oldebugnote\RenewDocumentCommand\oldebugnote{s o m}{}\fi}
\makeatother
""".replace('@B@',babel).replace('@I@',imp).replace('@F@',font)
def old(l,p):
    """a file of the former main branch"""
    import zipfile
    z=zipfile.ZipFile('F:/olp_lang_20261220/repos/%s.zip'%l); n=z.namelist()[0].split('/')[0]+'/'; return z.read(n+p)
