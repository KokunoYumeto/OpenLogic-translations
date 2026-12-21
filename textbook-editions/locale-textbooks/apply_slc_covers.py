"""apply_slc_covers.py <lang> : puts the cover title size that cover_fit.py found for the language's own SLC (rows "slc" of
tb7/<lang>/COVER_FONTS.tsv) into its SLC drivers, in the mirror (min/<lang>, or fr/full2 for French) and in the build tree, the way
make_textbooks.py does for the six books: the line replaces a \\renewcommand*{\\OLPtitlecoverfont} line the driver already has, or goes
before \\begin{document}. Each change is logged in tb7/<lang>/FORK1_EDITS.tsv.
"""
import datetime, re, sys
from pathlib import Path

F = Path('F:/olp_lang_20261220'); lang = sys.argv[1]
mirror = F / 'fr' / 'full2' if lang == 'fr' else F / 'min' / lang
trees = [mirror / 'textbooks' / 'sets-logic-computation', F / 'z' / 'OpenLogic' / 'locale' / lang / 'textbooks' / 'sets-logic-computation']
rows = [l.split('\t') for l in (F / 'tb7' / lang / 'COVER_FONTS.tsv').read_text(encoding='utf-8').split('\n')[1:] if l]
now = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%MZ')
for r in rows:
    if r[0] != 'slc' or not (r[2].isdigit() and r[3].isdigit()): continue
    line = ('% the translated title needs a smaller title font on the cover than the English one (Richard sets\n'
            '% 40pt/45pt on his IC screen cover); size from tb7/' + lang + '/COVER_FONTS.tsv\n'
            '\\renewcommand*{\\OLPtitlecoverfont}{\\fontsize{%spt}{%spt}\\sffamily\\bfseries}\n' % (r[2], r[3]))
    if len(r) >= 9 and r[7].isdigit() and r[8].isdigit():
        line += '\\renewcommand*{\\OLPsubtitlecoverfont}{\\fontsize{%spt}{%spt}\\sffamily\\bfseries}\n' % (r[7], r[8])
    texts = []
    for d in trees:
        p = d / ('slc-%s.tex' % r[1]); t = p.read_text(encoding='utf-8')
        if line in t: texts.append(None); continue
        t = re.sub(r'^% the translated title needs a smaller title font on the cover[^\n]*\n%[^\n]*\n', '', t, flags=re.M)
        m = list(re.finditer(r'^\\renewcommand\*\{\\OLPtitlecoverfont\}\{[^\n]*\n', t, re.M))
        if m: t = t[:m[-1].start()] + line + t[m[-1].end():]
        else:
            k = t.index('\\begin{document}'); t = t[:k] + line + '\n' + t[k:]
        p.write_bytes(t.encode('utf-8')); texts.append(t)
    if texts[0] is not None and texts[1] is not None and texts[0] != texts[1]:
        print('%s slc-%s: the mirror and the build tree differ; both edited' % (lang, r[1]))
    with open(F / 'tb7' / lang / 'FORK1_EDITS.tsv', 'a', encoding='utf-8', newline='\n') as fh:
        path = mirror.relative_to(F).as_posix() + '/textbooks/sets-logic-computation/slc-%s.tex (and the build tree)' % r[1]
        fh.write('\t'.join([lang, path, now, 'fork 1 (Claude Opus 5.5 at effort max)',
                 'cover title %spt/%spt: the subtitle reached the cover art (lowest word %s, art top %s); size from cover_fit.py'
                 % (r[2], r[3], r[4], '252' if r[1] == 'screen' else '263')]) + '\n')
    print('%s slc-%s: %spt/%spt' % (lang, r[1], r[2], r[3]))
