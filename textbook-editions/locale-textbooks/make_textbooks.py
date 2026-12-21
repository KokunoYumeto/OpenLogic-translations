r"""make_textbooks.py: the textbooks BD, IC, IL, SPT, ST and WI of one localization, in Richard Zach's layout
(locale/<id>/textbooks/<book>/, LOCALIZATION.md of master 0c87d6b9), with Pedro Lima's Portuguese editions as the model.

Fork 1 (session 5c7e951b, Claude Opus 5.5 at effort max), 21 Dec 2026.

What goes in, per book:
- Richard's English book folder at master 0c87d6b9 (every file);
- the own texts translated by the language agent (tb7/<lang>/run/final/ or run/T/en/, mapped by tb7/src/MAP.tsv), with
  Richard's leading and trailing blank lines restored;
- files of the book that repeat another English file (IL's summaries and il-derivations.tex): the translation of that file;
- the drivers: only the changes LOCALIZATION.md lists (class path, \olpath, \ollangid, \ollanguage), as in Pedro's drivers;
  for the Unicode engines also the font set-up that the language's own SLC drivers use before and after the class;
- the main file: the three lines the translators left for the build (biographies title, figure name, about page), set as in
  the language's own SLC;
- the metadata: the source link of our repository and the AI-translation credit, as in the language's SLC metadata;
- the config: the book's English token lines replaced by the agent's CONFIG_LINES.tsv; after each \settexttoken the
  locale's article forms are set again, because \settexttoken resets them to English (sty/open-logic-tokenize.sty 39-45);
- the xmpdata (title, language, keywords), the Makefile (-<id> names, latexmk -r ../../latexmkrc) and the README.

Usage: python -I -B make_textbooks.py <lang> <locale tree> [--books BD,IC,...] [--out <dir>]
Writes <out or locale tree>/textbooks/<book>/ and prints a report; exits 1 if anything is missing.
"""
import re, sys, csv, difflib
from pathlib import Path

ROOT = Path('F:/olp_lang_20261220')
EN = ROOT / 'src0c87/OpenLogicProject-OpenLogic-0c87d6b'
TB7 = ROOT / 'tb7'
BOOKS = {'BD': ('boxes-and-diamonds', 'bd'), 'IC': ('incompleteness-computability', 'ic'),
         'IL': ('intermediate-logic', 'il'), 'SPT': ('sequents-proofs-types', 'spt'),
         'ST': ('set-theory', 'settheory'), 'WI': ('what-if', 'wi')}
SLC = 'sets-logic-computation'

def rd(p): return Path(p).read_text(encoding='utf-8-sig').replace('\r\n', '\n')
def wr(p, s):
    p = Path(p); p.parent.mkdir(parents=True, exist_ok=True); p.write_bytes(s.encode('utf-8'))

problems, notes = [], []
def problem(s): problems.append(s)
def note(s): notes.append(s)

def one(pattern, text, what, group=0, flags=0):
    m = re.search(pattern, text, flags)
    if not m: raise SystemExit('not found: %s' % what)
    return m.group(group)

def sub1(text, old, new, what):
    n = text.count(old)
    if n != 1: problem('%s: expected once, found %d times: %r' % (what, n, old[:80])); return text
    return text.replace(old, new)

def relayout(en, tr):
    """the translation with the English file's leading and trailing blank lines (the helper strips them)"""
    a, b = en.split('\n'), tr.split('\n')
    def core(x):
        i = next((k for k, l in enumerate(x) if l.strip()), len(x))
        j = next((k for k in range(len(x) - 1, -1, -1) if x[k].strip()), -1)
        return i, j
    i, j = core(a); k, l = core(b)
    if (j - i) != (l - k): return tr, False
    return '\n'.join(a[:i] + b[k:l + 1] + a[j + 1:]), True

def main():
    args = sys.argv[1:]
    lang, loc = args[0], Path(args[1])
    books = list(BOOKS)
    out = loc
    if '--books' in args: books = args[args.index('--books') + 1].split(',')
    if '--out' in args: out = Path(args[args.index('--out') + 1])
    run = TB7 / lang
    tdir = run / 'run' / 'final' if (run / 'run' / 'final').is_dir() else run / 'run' / 'T' / 'en'

    # the language's own files: everything language-specific comes from them or from the agent's files
    complete = rd(loc / 'open-logic-complete.tex')
    mk = rd(loc / 'latexmkrc')
    mode = int(one(r'\$pdf_mode\s*=\s*(\d)', mk, 'pdf_mode', 1))
    I = one(r'\\newcommand\*\{\\ollangid\}\{([^}]*)\}', complete, 'ollangid', 1)
    langlines = [x for x in complete.split('\n') if x.startswith((r'\newcommand*{\ollangid}', r'\newcommand*{\ollanguage}',
                                                                   r'\newcommand*{\olreferencelanguage}'))]
    fontinput = re.search(r'^\\input\{\\olpath/locale/\\ollangid/open-logic-(?:fonts|rtl)\.tex\}', complete, re.M)
    babelopts = [x for x in complete.split('\n') if re.match(r'\\PassOptionsToPackage\{[^}]*\}\{babel\}', x)]
    _slcdrv = loc / 'textbooks' / 'sets-logic-computation' / 'slc-screen.tex'
    if _slcdrv.exists():   # Turkish passes provide=* to babel in its SLC driver, before the class
        babelopts += [x for x in rd(_slcdrv).split('\n') if re.match(r'\\PassOptionsToPackage\{[^}]*\}\{babel\}', x) and x not in babelopts]
    sdir = loc / 'textbooks' / SLC
    slc_main, slc_meta = rd(sdir / 'slc.tex'), rd(sdir / 'slc-metadata.tex')
    fig = one(r'\\def\\figurename\{([^}]*)\}', slc_main, 'SLC figure name', 1)
    # the bibliography lines of the language's SLC, where they name the locale's own bib/ (French: entries with -fr keys)
    _bs = re.search(r'^\\bibliographystyle\{[^}]*\}$', slc_main, re.M); _bb = re.search(r'^\\bibliography\{[^}]*\}$', slc_main, re.M)
    locbib = (_bs.group(0), _bb.group(0)) if _bs and _bb and '../../bib/' in _bb.group(0) else None
    m_about = re.search(r'^\\olimport\*.*open-logic-about.*$', slc_main, re.M)
    if m_about: about = m_about.group(0)
    elif (loc / 'content/open-logic-about.tex').exists():
        # French: its SLC inputs the about page its own way; the localized form of es and id is used
        about = '\\olimport*{\\olpath/locale/\\ollangid/content/open-logic-about}'
    else: raise SystemExit('not found: SLC about line')
    bio = one(r'\\olchapter\{his\}\{bio\}\{([^}]*)\}', rd(loc / 'content/history/biographies/biographies.tex'), 'bio title', 1)
    repo = one(r'\\setOLPsourcelink\{https://github\.com/KokunoYumeto/([^/}]+)', slc_meta, 'repository', 1)
    m_cr = re.search(r'\n(%[^\n]*artificial intelligence[^\n]*\n\\renewcommand\*\{\\olremixedby\}.*)$', slc_meta, re.S)
    if m_cr: credit = m_cr.group(1)
    elif (TB7 / lang / 'CREDIT_BLOCK.tex').exists():
        # French: its SLC carries the credit in textbooks/manuel.tex; tb7/fr/CREDIT_BLOCK.tex has the same block in its words
        credit = rd(TB7 / lang / 'CREDIT_BLOCK.tex')
    else: raise SystemExit('not found: SLC credit block')
    slc_xmp = rd(sdir / 'slc-screen.xmpdata')
    langcode = one(r'\\Language\{([^}]*)\}', slc_xmp, 'xmp language', 1)
    locconf = rd(loc / 'open-logic-config.sty')
    tok_word = {}                       # locale token -> singular word
    for m in re.finditer(r'\\settexttoken\{([^}]*)\}\*?\{([^}]*)\}', locconf): tok_word.setdefault(m.group(1), m.group(2))
    arts = {}                           # locale token -> its \definetoken lines for a/A
    for m in re.finditer(r'\\definetoken\{(a|A)\}\{([^}]*)\}\{([^}]*)\}', locconf):
        arts.setdefault(m.group(2), {})[m.group(1)] = m.group(3)

    # the agent's files
    mp = [r for r in csv.DictReader(open(TB7 / 'src/MAP.tsv', encoding='utf-8'), delimiter='\t')]
    strings = {}
    for r in csv.reader(open(run / 'STRINGS.tsv', encoding='utf-8'), delimiter='\t'):
        if len(r) >= 3: strings[(r[0].strip(), r[1].strip())] = r[2].strip()
    conf = [r for r in csv.DictReader(open(run / 'CONFIG_LINES.tsv', encoding='utf-8'), delimiter='\t')]

    # translations of English files, for the files of a book that repeat another file
    known = {}                          # English text -> translated text
    for r in mp:
        if r['book'] == 'SLC': continue
        d = BOOKS[r['book']][0]
        p = tdir / r['staged_file']
        if p.exists():
            en = rd(EN / 'textbooks' / d / r['path_in_book'])
            known[en] = relayout(en, rd(p))[0]
    for p in (EN / 'textbooks' / SLC).rglob('*.tex'):
        q = sdir / p.relative_to(EN / 'textbooks' / SLC)
        if q.exists() and 'include' in p.parts: known.setdefault(rd(p), rd(q))

    report = []
    # cover title sizes found by cover_fit.py for translated titles that need a smaller cover font than the English one
    covers = {}
    if (TB7 / lang / 'COVER_FONTS.tsv').exists():
        for l in rd(TB7 / lang / 'COVER_FONTS.tsv').split('\n')[1:]:
            c = l.split('\t')
            if len(c) >= 4 and c[2].isdigit() and c[3].isdigit():
                covers[(c[0], c[1])] = (c[2], c[3]) + ((c[7], c[8]) if len(c) >= 9 and c[7].isdigit() and c[8].isdigit() else ())
    for B in books:
        d, P = BOOKS[B]
        src, dst = EN / 'textbooks' / d, out / 'textbooks' / d
        files = {p.relative_to(src).as_posix(): rd(p) if p.suffix in ('.tex', '.sty', '.md', '.xmpdata', '.bib', '.tikz', '')
                 or p.name == 'Makefile' else p.read_bytes() for p in sorted(src.rglob('*')) if p.is_file()}
        done = {}
        own = {r['path_in_book']: r['staged_file'] for r in mp if r['book'] == B}
        # 1 own texts
        for path, staged in own.items():
            p = tdir / staged
            if not p.exists(): problem('%s %s: no translation %s' % (B, path, p)); continue
            t, ok = relayout(files[path], rd(p))
            if not ok: note('%s %s: line structure differs from the English; kept as translated' % (B, path))
            done[path] = (t, 'translation ' + staged)
        # 2 files that repeat another English file, or one with lines left out
        for path, en in files.items():
            if path in done or not path.endswith('.tex') or isinstance(en, bytes): continue
            if en in known: done[path] = (known[en], 'translation of the identical English file'); continue
            # an English file that repeats another with lines or \label commands left out (IL's il-derivations.tex is IC's
            # ic-derivations.tex without the chapter label, which il.tex sets): the translation with the same lines and labels left out
            lab = lambda s: re.sub(r'\\label\{[^}]*\}', '', s).rstrip()
            for e2, t2 in known.items():
                a, b = e2.split('\n'), en.split('\n')
                ops = difflib.SequenceMatcher(None, [lab(x) for x in a], [lab(x) for x in b], autojunk=False).get_opcodes()
                if all(o[0] in ('equal', 'delete') for o in ops) and len(t2.split('\n')) == len(a) and len(a) - len(b) <= 3 \
                        and sum(o[2] - o[1] for o in ops if o[0] == 'equal') > 0.9 * len(a):
                    tl, res = t2.split('\n'), []
                    for o in ops:
                        if o[0] != 'equal': continue
                        for ia, ib in zip(range(o[1], o[2]), range(o[3], o[4])):
                            x = tl[ia]
                            for L in set(re.findall(r'\\label\{[^}]*\}', a[ia])) - set(re.findall(r'\\label\{[^}]*\}', b[ib])):
                                x = x.replace(L, '')
                            res.append(x)
                    done[path] = ('\n'.join(res), 'translation of an English file with %d more line(s) or labels' % (len(a) - len(b)))
                    break
        # 3 drivers
        for path, t in files.items():
            # the book's drivers load open-logic-book; the section files in include/ (subfiles) keep their class line, as Pedro's do
            if isinstance(t, bytes) or not re.search(r'\\documentclass(\[[^]]*\])?\{\.\./\.\./sty/open-logic-book\}', t): continue
            t = re.sub(r'\\documentclass(\[[^]]*\])\{\.\./\.\./sty/open-logic-book\}', r'\\documentclass\1{../../../../sty/open-logic-book}', t)
            m = re.search(r'^(\\newcommand\{\\olpath\}|\\def\\olpath)\{[^}]*\}\n', t, re.M)
            if not m: problem('%s %s: no \\olpath line' % (B, path)); continue
            add = '\n' + '\n'.join(langlines) + '\n'
            if mode != 1 and fontinput: add += fontinput.group(0) + '\n'
            t = t[:m.start()] + m.group(1) + '{../../../..}\n' + add + t[m.end():]
            if mode == 1 and babelopts:
                k = t.find('\\documentclass'); k = t.rfind('\n', 0, k) + 1
                t = t[:k] + '% options for babel, as in the SLC driver of this localization\n' + '\n'.join(babelopts) + '\n' + t[k:]
            if mode != 1:
                pre = ''
                if mode == 4:
                    pre += ('% LuaLaTeX: the PDF version that pdfx needs, set before the class is loaded\n'
                            '\\RequirePackage{luatex85}\n')
                else:
                    t = t.replace('\\pdfminorversion=3\n', '% \\pdfminorversion=3 (pdfTeX and LuaLaTeX only)\n')
                if babelopts: pre += '% options for babel, as in the complete text\n' + '\n'.join(babelopts) + '\n'
                if (loc / 'textbooks' / 'polices.tex').exists():
                    # French: the fonts of the French textbooks (TeX Gyre Pagella and Heros), as its SLC and ST drivers load them
                    pre += '% the fonts of the French textbooks, as in the SLC and ST drivers\n\\input{../polices}\n\n'
                else: pre += ('% Unicode fonts for the script of the translation, as in the SLC of this localization: math in\n'
                        '% Palatino, text fonts from the locale\'s font file (loaded after \\ollangid below)\n'
                        '\\newcommand*{\\OLPloadCoverSansFont}{}\n\\newcommand*{\\OLPloadSansFont}{}\n'
                        '\\newcommand*{\\OLPloadMainFont}{}\n\\newcommand*{\\OLPloadMathFont}{\\usepackage{mathpazo}}\n\n')
                k = min(x for x in (t.find('\\pdfminorversion'), t.find('\\documentclass')) if x >= 0)
                k = t.rfind('\n', 0, k) + 1
                t = t[:k] + pre + t[k:]
            if 'cover' in path:
                pdf = '%s-print-%s.pdf' % (P, I)
                count = {1: '\\pdfximage{%s}\\edef\\olpages{\\the\\pdflastximagepages}' % pdf,
                         5: '\\edef\\olpages{\\number\\XeTeXpdfpagecount "%s" }' % pdf,
                         4: '\\saveimageresource{%s}\\edef\\olpages{\\the\\lastsavedimageresourcepages}' % pdf}[mode]
                t, n = re.subn(r'\\setOLPpagenumber\{\d+\}\n',
                               lambda _: '%% the width of the spine: the number of pages of the print version\n'
                               '\\IfFileExists{%s}{%s}{\\PackageError{OpenLogic}{Typeset %s-print.tex first}{}}\n'
                               '\\expandafter\\setOLPpagenumber\\expandafter{\\olpages}\n' % (pdf, count, P), t)
                if n != 1: problem('%s %s: \\setOLPpagenumber not found once' % (B, path))
                if '\\OLPscreencover{' in t:
                    # Richard's spt-print-cover.tex calls \OLPscreencover, which sets the screen cover on the print sheet
                    t = t.replace('\\OLPscreencover{', '% \\OLPprintcover, as in the other print covers (the English calls \\OLPscreencover here)\n\\OLPprintcover{', 1)
                    note('%s %s: \\OLPscreencover set to \\OLPprintcover, as in the other print covers' % (B, path))
            cf = covers.get((P, path[len(P) + 1:-4]))
            if cf:
                line = ('% the translated title needs a smaller title font on the cover than the English one (Richard sets\n'
                        '% 40pt/45pt on his IC screen cover); size from tb7/' + lang + '/COVER_FONTS.tsv\n'
                        '\\renewcommand*{\\OLPtitlecoverfont}{\\fontsize{%spt}{%spt}\\sffamily\\bfseries}\n' % cf[:2])
                if len(cf) == 4: line += '\\renewcommand*{\\OLPsubtitlecoverfont}{\\fontsize{%spt}{%spt}\\sffamily\\bfseries}\n' % cf[2:]
                m2 = list(re.finditer(r'^\\renewcommand\*\{\\OLPtitlecoverfont\}\{[^\n]*\n', t, re.M))
                if m2: t = t[:m2[-1].start()] + line + t[m2[-1].end():]
                else:
                    k = t.index('\\begin{document}'); t = t[:k] + line + '\n' + t[k:]
            done[path] = (t, 'driver')
        # 4 main file: the lines left for the build
        main = P + '.tex'
        if main in done:
            t = done[main][0]
            t = t.replace('\\chapter{Biographies}', '\\chapter{%s}' % bio)
            t = t.replace('\\def\\figurename{Fig.}', '\\def\\figurename{%s}' % fig)
            t = sub1(t, '\\olimport*{\\olpath/content/open-logic-about}', about, B + ' about line')
            if locbib and re.search(r'^\\bibliography\{[^}]*\}$', t, re.M):
                # the book keeps its own bibliography files (IL: il.bib) and gets the locale's added; the SLC's style
                extra = [x for x in re.search(r'\{([^}]*)\}', locbib[1]).group(1).split(',') if '../../bib/' in x]
                t = re.sub(r'^\\bibliographystyle\{[^}]*\}$', lambda _: locbib[0], t, count=1, flags=re.M)
                t = re.sub(r'^\\bibliography\{([^}]*)\}$', lambda m: '\\bibliography{%s}' % ','.join(m.group(1).split(',') + extra), t, count=1, flags=re.M)
            done[main] = (t, done[main][1] + ', with the build lines')
        # 5 metadata
        meta = P + '-metadata.tex'
        if meta in done:
            t = done[meta][0]
            t = re.sub(r'\\setOLPsourcelink\{[^}]*\}', lambda _: '\\setOLPsourcelink{https://github.com/KokunoYumeto/%s/tree/main/textbooks/%s}' % (repo, d), t)
            col = strings.get((B, 'AICOLOPHON'))
            if not col: problem('%s: no AICOLOPHON in STRINGS.tsv' % B); col = ''
            cb = re.sub(r'(\\renewcommand\*\{\\olcolophon\}\{).*?(\\par\\olOrigColophon\})', lambda m: m.group(1) + col + m.group(2), credit, flags=re.S)
            done[meta] = (t.rstrip('\n') + '\n\n' + cb.rstrip('\n') + '\n', done[meta][1] + ', with source link and credit')
        # 6 config
        cfg = P + '-config.sty'
        t = files[cfg]
        for r in conf:
            if r['file'].strip() != cfg: continue
            en, tr = r['english_line'], r['translated_line']
            for m in re.finditer(r'\\settexttoken\{([^}]*)\}\*?\{([^}]*)\}', tr):
                X, w = m.group(1), m.group(2)
                if re.search(r'\\definetoken\{a\}\{%s\}' % re.escape(X), tr): continue
                Y = next((y for y, ww in tok_word.items() if ww == w and y in arts), X if X in arts else None)
                if Y is None: note('%s %s: no article form in the locale for %s (%s)' % (B, cfg, X, w)); continue
                tr += ''.join('\\definetoken{%s}{%s}{%s}' % (f, X, arts[Y][f]) for f in ('a', 'A') if f in arts[Y])
            if t.count(en + '\n') != 1: problem('%s %s: config line not found once: %s' % (B, cfg, en)); continue
            t = t.replace(en + '\n', tr + '\n')
        left = [l for l in t.split('\n') if re.search(r'\\settexttoken\{[^}]*\}\*?\{[a-z ]+\}', l) and l in files[cfg].split('\n')]
        if left: problem('%s %s: English token lines left: %s' % (B, cfg, left))
        done[cfg] = (t, 'config with CONFIG_LINES.tsv and the locale\'s article forms')
        # 7 xmpdata, Makefile, README
        rm = run / 'readme' / (B + '.md')
        readme = rd(rm) if rm.exists() else None
        if readme is None: problem('%s: no README %s' % (B, rm))
        else: done['README.md'] = (readme, 'README by the language agent')
        title = one(r"^title:\s*'?\"?(.*?)'?\"?\s*$", readme or "title: ''", B + ' README title', 1, re.M) if readme else ''
        kw = strings.get((B, 'KEYWORDS'), '')
        if not kw: problem('%s: no KEYWORDS in STRINGS.tsv' % B)
        for path, t in files.items():
            if not path.endswith('.xmpdata'): continue
            t = re.sub(r'\\Title\{[^}]*\}', lambda _: '\\Title{%s}' % title, t)
            t = re.sub(r'\\Language\{[^}]*\}', lambda _: '\\Language{%s}' % langcode, t)
            t = re.sub(r'\\Keywords\{.*?\}', lambda _: '\\Keywords{%s}' % '\\sep '.join(k.strip() for k in kw.split(';')), t, flags=re.S)
            done[path] = (t, 'xmpdata')
            for j in ('%s-screen-%s.xmpdata' % (P, I), '%s-print-%s.xmpdata' % (P, I)): done[j] = (t, 'xmpdata for the -%s job' % I)
        done['Makefile'] = (('# %s\n# Makefile\n\n# YOU DO NOT HAVE TO USE THIS MAKEFILE\n# Just run latexmk -r ../../latexmkrc on whichever tex file you want to compile\n\n'
            '.PHONY: FORCE_MAKE all print clean\n\nall: P-screen-@.pdf P-print-@.pdf P-print-cover-@.pdf index.html\n\n'
            'print: P-print-@.pdf P-print-cover-@.pdf\n\n# the cover reads the number of pages of the print version\n'
            'P-print-cover-@.pdf: P-print-@.pdf\n\n%%-@.pdf: %%.tex FORCE_MAKE\n\tlatexmk -r ../../latexmkrc $<\n\n'
            '# the page of the book on builds.openlogicproject.org, made from README.md\n'
            'index.html: README.md ../../../../misc/index-template.html P-screen-@.pdf\n\tconvert P-screen-@.pdf[0] P.png\n'
            '\tpandoc --template ../../../../misc/index-template.html -f markdown -t html -o index.html README.md\n\n'
            'clean:\n\tlatexmk -r ../../latexmkrc -c P-screen.tex P-print.tex P-print-cover.tex\n'
            % (title.split(':')[0] if title else B)).replace('P-', P + '-').replace('P.png', P + '.png').replace('@', I), 'Makefile, -%s names' % I)
        # 8 write; everything else is Richard's file as it is
        for path, t in files.items():
            if path not in done:
                prose = isinstance(t, str) and path.endswith('.tex') and re.search(r'(?<![\\a-zA-Z])[A-Za-z]{4,}\s+[a-z]{3,}', re.sub(r'%.*', '', re.sub(r'\\[A-Za-z@]+\*?(\[[^]]*\])?(\{[^}]*\})?', '', t)))
                if prose: problem('%s %s: English text copied unchanged' % (B, path))
                done[path] = (t, 'Richard\'s file unchanged')
        for path, (t, how) in sorted(done.items()):
            if isinstance(t, bytes): (dst / path).parent.mkdir(parents=True, exist_ok=True); (dst / path).write_bytes(t)
            else: wr(dst / path, t)
            report.append('%s\t%s\t%s' % (B, path, how))
            if isinstance(t, str) and '\\olfileid{' in t and path != P + '-config.sty':
                problem('%s %s: \\olfileid without the language id' % (B, path))
    wr(out / 'textbooks' / ('MAKE_TEXTBOOKS_REPORT_%s.tsv' % lang), 'book\tfile\tmade from\n' + '\n'.join(report) + '\n')
    print('%s: %d files in %d books; mode %d; %d problems, %d notes' % (lang, len(report), len(books), mode, len(problems), len(notes)))
    for x in problems: print('PROBLEM', x)
    for x in notes: print('note', x)
    sys.exit(1 if problems else 0)

if __name__ == '__main__':
    main()
