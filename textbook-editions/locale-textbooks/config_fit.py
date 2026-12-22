"""config_fit.py <lang>... [--go] : puts the fitting block of a language's own SLC driver into its locale config (open-logic-config.sty), so
that the six generated textbooks (which keep Richard's drivers) get it too. Fork 1 (5c7e951b, Claude Opus 5.5 at effort max), 21 Dec 2026.

- Source: min/<l>/textbooks/sets-logic-computation/slc-screen.tex, from "% Fitting (the words of this script are long)" to its
  "\\makeatother"; French takes the Spanish block (its SLC has its own layout and no block).
- Names renamed so that they cannot clash with the SLC drivers' own copy (which still sets the same): olpfit -> olplocfit,
  OLPfit -> OLPlocfit, OLP@fit -> OLP@locfit, OLP@intable -> OLP@locintable, OLP@plain -> OLP@locplain.
- \\usepackage -> \\RequirePackage (the config is read inside open-logic.sty).
- \\makeatletter / \\makeatother -> the catcode of @ saved and restored, since open-logic.sty reads the job's config and envs after the
  locale config. The Tamil part-title block (PARTFIT) gets the same, and the block goes before it there.
- Written to the mirror (min/<l>, French fr/full2) and to z/OpenLogic/locale/<l>; both copies must be identical before and after.
Without --go it only prints what it would do.
"""
import sys, re, datetime
from pathlib import Path

R = Path('F:/olp_lang_20261220')
MARK = '% Fitting (the words of this script are long)'
HEAD = ('% Fitting, as in the SLC driver of this localization (21 Dec 2026): no line of a translated textbook may stick out\n'
        '% beyond the margin. The textbooks keep Richard\'s drivers, so the fitting is here, where LOCALIZATION.md puts redefinitions;\n'
        '% its internal names differ from the copy in the SLC and complete-text drivers, which are read later and set the same;\n'
        '% titles and running heads only in the textbook class; the comma rule is set inside each formula.\n')

EXTRA = open('F:/olp_lang_20261220/tb7/gen/config_fit_extra.tex', encoding='utf-8').read()
TAMIL_EXTRA = open('F:/olp_lang_20261220/tb7/gen/config_fit_extra_ta.tex', encoding='utf-8').read()

def mirror(l):
    return R / 'fr' / 'full2' if l == 'fr' else R / 'min' / l

def block(l):
    src = mirror('es' if l == 'fr' else l) / 'textbooks' / 'sets-logic-computation' / 'slc-screen.tex'
    t = src.read_bytes().decode('utf-8')
    i = t.index(MARK)
    j = t.index('\\makeatother', i)
    j = t.index('\n', j) + 1
    b = t[i:j]
    # every internal name renamed, so that the copy in the SLC and complete-text drivers (read later) cannot redefine
    # a macro this copy uses
    b = re.sub(r'\\(if)?OLP@', lambda m: '\\' + (m.group(1) or '') + 'OLP@loc', b)
    for a, c in [('olpfit', 'olplocfit'), ('OLPfit', 'OLPlocfit'), ('\\usepackage{', '\\RequirePackage{'), ('\\usepackage[', '\\RequirePackage[')]:
        b = b.replace(a, c)
    assert b.count('\\makeatletter') == 1 and b.count('\\makeatother') == 1, (l, b.count('\\makeatletter'), b.count('\\makeatother'))
    b = b.replace('\\makeatletter', '\\edef\\OLPlocfitrestoreat{\\catcode`\\noexpand\\@=\\the\\catcode`\\@\\relax}\\makeatletter')
    b = b.replace('\\makeatother', '\\OLPlocfitrestoreat')
    # the comma: active inside each formula only (\everymath), so that the mathcode of the comma is untouched in the preamble,
    # where the SLC and complete-text drivers read it for their own copy
    c0 = '\\mathcode`\\,=32768\n'
    assert b.count(c0) == 1, l
    b = b.replace(c0, '')
    c1 = '\\ifinner\\penalty\\binoppenalty\\fi}\n'
    assert b.count(c1) == 1, l
    b = b.replace(c1, c1 + '\\everymath\\expandafter{\\the\\everymath\\mathcode`\\,=32768\\relax}\n')
    # link texts: after the drivers' own copy (begindocument/end), and silent where that copy has already done it
    h0 = '\\AtBeginDocument{\\ifx\\href@split\\OLP@lochrefsplit@old\\let\\href@split\\OLP@lochrefsplit@new\n  \\else'
    assert b.count(h0) == 1, l
    b = b.replace(h0, '\\AddToHook{begindocument/end}{\\ifx\\href@split\\OLP@lochrefsplit@old\\let\\href@split\\OLP@lochrefsplit@new\n'
                      '  \\else\\ifx\\href@split\\OLP@hrefsplit@new\\else')
    h1 = 'differs)}\\fi}\n'
    assert b.count(h1) == 1, l
    b = b.replace(h1, 'differs)}\\fi\\fi}\n')
    # chapter and part titles: only in the textbook class (the complete text is set with memoir's own titles)
    k0 = '\\renewcommand*{\\printchaptertitle}[1]{%'
    k1 = '\\renewcommand*{\\printparttitle}[1]{\\parttitlefont\\OLPlocfittitle{\\f@size pt}{#1}#1}\n'
    assert b.count(k0) == 1 and b.count(k1) == 1, l
    b = b.replace(k0, '\\ifdefined\\barwidth\n' + k0).replace(k1, k1 + '\\fi\n')
    # running heads: only where the textbook class's page style exists
    r0 = '\\AtBeginDocument{%\n  \\def\\OLP@loctmp{screen}%'
    assert b.count(r0) == 1, l
    r = b.index(r0); e = b.index('  \\fi}\n', r)
    b = b[:r] + '\\AtBeginDocument{\\ifcsname ps@OLPpage\\endcsname\n  \\def\\OLP@loctmp{screen}%' + b[r + len(r0):e] + '  \\fi\\fi}\n' + b[e + len('  \\fi}\n'):]
    # tables (and derivations): no taller than the page leaves room for with a caption
    t0 = '\\begin{adjustbox}{max width=\\linewidth}'
    assert b.count(t0) == 1, l
    b = b.replace(t0, '\\begin{adjustbox}{max width=\\linewidth,max totalheight=.86\\textheight}')
    a0 = '    \\OLP@locmeasure#1\\intertext{}\\OLP@locend\n'
    assert b.count(a0) == 1, l
    b = b.replace(a0, '    \\OLP@locmeasure#1\\intertext{}\\OLP@locend\\OLP@locmeasureall{#1}\n')
    e0 = '\n\\OLPlocfitrestoreat\n'
    assert b.endswith(e0), l
    b = b[:-len(e0)] + '\n' + EXTRA + (TAMIL_EXTRA if l == 'ta' else '') + '\\OLPlocfitrestoreat\n'
    return HEAD + b

def main():
    a = sys.argv[1:]; go = '--go' in a; langs = [x for x in a if not x.startswith('--')]
    for l in langs:
        targets = [mirror(l) / 'open-logic-config.sty', R / 'z' / 'OpenLogic' / 'locale' / l / 'open-logic-config.sty']
        texts = [p.read_bytes().decode('utf-8') for p in targets]
        if texts[0] != texts[1]: print(l, 'STOP: the two config copies differ'); continue
        t = texts[0]
        b = block(l)
        if 'OLPlocfittitle' in t:
            s = t.index(HEAD.split('\n')[0]); e = t.index('\n\\OLPlocfitrestoreat\n', s) + len('\n\\OLPlocfitrestoreat\n')
            new = t[:s] + b + t[e:]
            print(l, 'block replaced (%d lines)' % b.count('\n'))
        elif l == 'ta':
            k = t.index('% Part titles (Tamil):')
            pf = t[k:]
            assert pf.count('\\makeatletter') == 1 and pf.count('\\makeatother') == 1
            pf = pf.replace('\\makeatletter', '\\edef\\OLPtapartrestoreat{\\catcode`\\noexpand\\@=\\the\\catcode`\\@\\relax}\\makeatletter')
            pf = pf.replace('\\makeatother', '\\OLPtapartrestoreat')
            new = t[:k] + b + '\n' + pf
        else:
            new = t.rstrip('\n') + '\n\n' + b
        if 'OLPlocfittitle' not in t:
            print(l, 'block of %d lines from %s; config %d -> %d lines' % (b.count('\n'), 'es' if l == 'fr' else l, t.count('\n'), new.count('\n')))
        if go:
            for p in targets: p.write_bytes(new.encode('utf-8'))
            with open(R / 'tb7' / l / 'FORK1_EDITS.tsv', 'ab') as f:
                f.write(('%s\topen-logic-config.sty\tthe fitting block of the SLC driver (renamed internals) added, so that no line of the six '
                         'textbooks sticks out beyond the margin (tb7/gen/config_fit.py)\n' % datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%MZ')).encode('utf-8'))

if __name__ == '__main__':
    main()
