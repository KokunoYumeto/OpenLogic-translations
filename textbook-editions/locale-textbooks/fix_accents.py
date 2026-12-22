"""fix_accents.py [--go] : accented Latin letters in the Hindi, Telugu and Tamil editions (found by fork 2, Claude Opus 5.6 at effort
max, 22 Dec 2026, ~00:0x UTC): with Script=Devanagari, Telugu or Tamil the shaper takes a ready-made letter such as ö apart and these
fonts have no place for a Latin accent in that script, so the dots stood beside the letter ("Go¨del", "u¨ber") in every bibliography.
The cure is fork 2's (fork2/accents_tu.tex): the accent commands give the letter followed by the combining accent, which the font
places. Added at the end of open-logic-fonts.tex, in the committed files and in the generators (lang/<l>.py). It works for accents
written as commands; the two letters typed directly are written as commands: L\\"ob (hi, IL colophon: min and tb7/hi/STRINGS.tsv) and
Ja\\'skowski (ta, natural-deduction/introduction.tex: min and overlay/ta). Fork 1 (Claude Opus 5.5 at effort max), 22 Dec 2026."""
import importlib, sys
from pathlib import Path

F = Path('F:/olp_lang_20261220')
sys.path.insert(0, str(F))
go = '--go' in sys.argv
SCRIPT = {'hi': 'Devanagari', 'te': 'Telugu', 'ta': 'Tamil'}
def block(l):
    return ('% Accented Latin letters (G\\"odel, \\"uber): with Script=@S@ the shaper takes a ready-made letter such as o with\n'
            '% diaeresis apart and the font has no place for the accent in that script, so the accent commands give the letter followed\n'
            '% by the combining accent, which the font places (22 Dec 2026). Letters typed directly are not covered: write them as commands.\n'
            ).replace('@S@', SCRIPT[l]) + Path(F / 'fork2' / 'accents_tu.tex').read_text(encoding='utf-8').strip('\n')
def add(t, l): return t.rstrip('\n') + '\n\n' + block(l) + '\n'
pending = {}
def cur(p): return pending.get(p) or p.read_text(encoding='utf-8')
def put(p, new, what):
    if cur(p) == new: print('  unchanged', p.relative_to(F)); return
    pending[p] = new; print('  change', p.relative_to(F), what)

for l in SCRIPT:
    for p in [F / 'min' / l / 'open-logic-fonts.tex', F / 'z' / 'OpenLogic' / 'locale' / l / 'open-logic-fonts.tex']:
        t = cur(p)
        if 'olp@accent' in t: print('  already', p.relative_to(F)); continue
        put(p, add(t, l), 'accent block')
    g = F / 'lang' / (l + '.py'); gt = cur(g)
    if 'olp@accent' not in gt and 'ACCENTS' not in gt:
        put(g, gt.rstrip('\n') + '\n\n# Accented Latin letters: the accent commands give letter + combining accent (22 Dec 2026)\nACCENTS=%r\n'
               "files['open-logic-fonts.tex']=files['open-logic-fonts.tex'].rstrip('\\n')+'\\n\\n'+ACCENTS+'\\n'\n" % block(l),
            'generator appends the accent block')
for p, a, b in [(F / 'min/hi/textbooks/intermediate-logic/il-metadata.tex', 'Löb', 'L\\"ob'),
                (F / 'tb7/hi/STRINGS.tsv', 'Löb', 'L\\"ob'),
                (F / 'min/ta/content/proof-theory/natural-deduction/introduction.tex', 'Jaśkowski', "Ja\\'skowski")]:
    t = cur(p); n = t.count(a)
    if n == 0: print('  already', p.relative_to(F)); continue
    assert n == 1, (p, n); put(p, t.replace(a, b), '%s -> %s' % (a, b))
# the Tamil content file also goes to the generator's overlay
src = F / 'min/ta/content/proof-theory/natural-deduction/introduction.tex'
if src in pending: pending[F / 'overlay/ta/content/proof-theory/natural-deduction/introduction.tex'] = pending[src]; print('  change overlay/ta/... (same file)')
print(len(pending), 'files')
if go:
    for p, n in pending.items(): p.parent.mkdir(parents=True, exist_ok=True); p.write_bytes(n.encode('utf-8'))
    for l in SCRIPT:
        m = importlib.import_module('lang.' + l)
        assert m.files['open-logic-fonts.tex'] == (F / 'min' / l / 'open-logic-fonts.tex').read_text(encoding='utf-8'), l
    print('written; the generators give the committed font files')
