"""cover_fit.py <lang> [--books slc,ic,...] [--drivers screen,print-cover] [--gap 6] [--min 20]

Finds, for each book of a language whose front cover runs into the cover art, the largest title size that leaves <gap> pt free
above the art (6pt by default: Richard's own BD print cover leaves 9.2pt, his other covers 27pt and more), the way Richard does it for his long titles: a line \\renewcommand*{\\OLPtitlecoverfont}{\\fontsize{F}{L}\\sffamily
\\bfseries} in the book's driver (IC: 40pt/45pt on the screen cover, 50pt/54pt on the print cover).

It works in the build tree (z/OpenLogic/locale/<lang>/textbooks/<book>/), on the drivers as they are there: for each driver it writes
a test file _cf-<driver>.tex that typesets only the cover (the screen driver up to the end of \\OLPscreencover{...}; the print-cover
driver with a fixed page count in place of the count read from the print edition), with the candidate line before \\begin{document};
cover_check.py reads the result. A binary search over whole points between --min and the driver's present size (the line in the
driver, else the class's 50pt screen / 65pt print default). Results: tb7/<lang>/COVER_FONTS.tsv (one row per cover that needs a
line; rewritten for the books checked). --subtitle S sets the subtitle at S pt on every cover checked (for scripts whose
titles need so small a size that the subtitle would be as large), and every cover checked then gets a row. The test files are deleted afterwards.
"""
import argparse, glob, os, re, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cover_check

F = 'F:/olp_lang_20261220'
BOOKS = {'slc': 'sets-logic-computation', 'ic': 'incompleteness-computability', 'bd': 'boxes-and-diamonds',
         'spt': 'sequents-proofs-types', 'settheory': 'set-theory', 'wi': 'what-if', 'il': 'intermediate-logic'}
FONTLINE = '\\renewcommand*{\\OLPtitlecoverfont}{\\fontsize{%dpt}{%dpt}\\sffamily\\bfseries}'
SUBLINE = '\\renewcommand*{\\OLPsubtitlecoverfont}{\\fontsize{%dpt}{%dpt}\\sffamily\\bfseries}'

def lead(f):                       # Richard's pairs: 65/70, 50/54, 40/45
    return f + 4 if 41 <= f <= 50 else f + 5

def present_size(tex, driver):
    m = [x for x in re.finditer(r'^\\renewcommand\*\{\\OLPtitlecoverfont\}\{\\fontsize\{(\d+)pt\}', tex, re.M)]
    return int(m[-1].group(1)) if m else (50 if driver == 'screen' else 65)

def close_brace(t, i):             # i at '{'; index after the matching '}'
    depth = 0
    for j in range(i, len(t)):
        if t[j] == '\\': continue
        if t[j] == '{' and (j == 0 or t[j - 1] != '\\'): depth += 1
        elif t[j] == '}' and t[j - 1] != '\\':
            depth -= 1
            if depth == 0: return j + 1
    raise ValueError('unbalanced')

def test_source(tex, driver, size, sub=None):
    b = tex.index('\\begin{document}')
    pre, body = tex[:b], tex[b:]
    if driver == 'screen':
        c = body.index('\\OLPscreencover{'); body = body[:close_brace(body, c + len('\\OLPscreencover'))] + '\n\\end{document}\n'
    else:
        pre = re.sub(r'^\\IfFileExists\{[^\n]*-print-[^\n]*\n(?:[^\n]*\n)*?[^\n]*\\setOLPpagenumber[^\n]*\n', '\\\\setOLPpagenumber{400}\n', pre, count=1, flags=re.M)
        body = body.replace('\\OLPscreencover{', '\\OLPprintcover{')      # Richard's SPT print cover (see the generator)
    if size:
        pre = pre + FONTLINE % (size, lead(size)) + '\n'
    if sub:
        pre = pre + SUBLINE % (sub, sub + 3) + '\n'
    return pre + body

def run(lang, d, p, driver, size, gap, sub=None):
    folder = '%s/z/OpenLogic/locale/%s/textbooks/%s' % (F, lang, d)
    tex = open('%s/%s-%s.tex' % (folder, p, driver), encoding='utf-8').read()
    name = '_cf-%s-%s' % (p, driver)
    with open('%s/%s.tex' % (folder, name), 'w', encoding='utf-8', newline='\n') as fh: fh.write(test_source(tex, driver, size, sub))
    for old in glob.glob('%s/%s-%s.*' % (folder, name, lang)): os.remove(old)
    subprocess.run(['latexmk', '-r', '../../latexmkrc', '-interaction=nonstopmode', '-halt-on-error', name + '.tex'], cwd=folder,
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=600)
    pdf = '%s/%s-%s.pdf' % (folder, name, lang)
    if not os.path.exists(pdf): return None
    st, art, low, big, n, hyph = cover_check.check(pdf)
    return (low[3] if low else 0), art, hyph

def clean(lang, d):
    for x in glob.glob('%s/z/OpenLogic/locale/%s/textbooks/%s/_cf-*' % (F, lang, d)): os.remove(x)

def main():
    ap = argparse.ArgumentParser(); ap.add_argument('lang'); ap.add_argument('--books', default=','.join(BOOKS))
    ap.add_argument('--drivers', default='screen,print-cover'); ap.add_argument('--gap', type=float, default=6); ap.add_argument('--min', type=int, default=20)
    ap.add_argument('--subtitle', type=int, default=None, help='a smaller subtitle size for every cover checked (class: 25pt)')
    a = ap.parse_args(); rows = []
    for p in a.books.split(','):
        d = BOOKS[p]
        for driver in a.drivers.split(','):
            src = '%s/z/OpenLogic/locale/%s/textbooks/%s/%s-%s.tex' % (F, a.lang, d, p, driver)
            if not os.path.exists(src): continue
            f0 = present_size(open(src, encoding='utf-8').read(), driver)
            S = a.subtitle; r = run(a.lang, d, p, driver, None, a.gap, S)
            if r is None: print('%s %s-%s: test cover does not build' % (a.lang, p, driver)); rows.append((p, driver, '', '', 'no build', '', '')); continue
            low0, art, hyph0 = r
            if low0 <= art - a.gap and not hyph0:
                if S: rows.append((p, driver, f0, lead(f0), '%.1f' % low0, '%.1f' % low0, '', S, S + 3))
                print('%s %s-%s: fits at %dpt (lowest %.1f, art %d)' % (a.lang, p, driver, f0, low0, art)); continue
            lo, hi, best = a.min, f0 - 1, None           # largest size in [lo, hi] that fits
            while lo <= hi:
                mid = (lo + hi) // 2; r = run(a.lang, d, p, driver, mid, a.gap, S)
                if r and r[0] <= r[1] - a.gap: best = (mid, r); lo = mid + 1
                else: hi = mid - 1
            if best:
                f, (low, art, hyph) = best
                print('%s %s-%s: %dpt -> %dpt/%dpt (lowest %.1f -> %.1f, art %d)%s' % (a.lang, p, driver, f0, f, lead(f), low0, low, art,
                      ('  hyphenated: ' + ' '.join(hyph)) if hyph else ''))
                rows.append((p, driver, f, lead(f), '%.1f' % low0, '%.1f' % low, ' '.join(hyph)) + ((S, S + 3) if S else ()))
            else:
                print('%s %s-%s: nothing down to %dpt fits (lowest %.1f, art %d)' % (a.lang, p, driver, a.min, low0, art))
                rows.append((p, driver, '', '', '%.1f' % low0, 'no fit', ''))
        clean(a.lang, d)
    out = '%s/tb7/%s/COVER_FONTS.tsv' % (F, a.lang)
    keep = []
    if os.path.exists(out):
        checked = {(p, j) for p in a.books.split(',') for j in a.drivers.split(',')}
        keep = [l for l in open(out, encoding='utf-8').read().split('\n')[1:] if l and tuple(l.split('\t')[:2]) not in checked]
    with open(out, 'w', encoding='utf-8', newline='\n') as fh:
        fh.write('book\tdriver\tsize_pt\tleading_pt\tlowest_before\tlowest_after\thyphenated\tsubtitle_pt\tsubtitle_leading_pt\n')
        for l in keep: fh.write(l + '\n')
        for r in rows: fh.write('\t'.join(str(x) for x in r) + '\n')
    print('->', out)

if __name__ == '__main__':
    main()
