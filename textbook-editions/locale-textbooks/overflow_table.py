# overflow_table.py : lines sticking out more than 2pt (overfull hbox and vbox) in the screen build of every textbook, English and the
# ten languages, from the build logs in z/OpenLogic; writes tb7/OVERFLOWS_<date>.md. Cells: count / widest in pt; '-' = no log.
import re, sys
from pathlib import Path
Z = Path('F:/olp_lang_20261220/z/OpenLogic')
B = [('sets-logic-computation', 'slc'), ('incompleteness-computability', 'ic'), ('boxes-and-diamonds', 'bd'), ('set-theory', 'settheory'),
     ('intermediate-logic', 'il'), ('what-if', 'wi'), ('sequents-proofs-types', 'spt')]
def cell(f):
    if not f.exists(): return '-'
    v = [float(x) for x in re.findall(r'Overfull \\[hv]box \(([\d.]+)pt too', f.read_text(encoding='utf-8', errors='replace'))]
    big = [x for x in v if x > 2]
    return '%d / %.0f' % (len(big), max(big)) if big else '0'
rows = ['| | ' + ' | '.join(p for _, p in B) + ' |', '|---|' + '---|' * len(B)]
rows.append('| en (Richard, 0c87d6b9) | ' + ' | '.join(cell(Z / 'textbooks' / d / ('%s-screen.log' % p)) for d, p in B) + ' |')
for l in 'es id fr zh hi te tr ps pnb ta'.split():
    rows.append('| %s | ' % l + ' | '.join(cell(Z / 'locale' / l / 'textbooks' / d / ('%s-screen-%s.log' % (p, l))) for d, p in B) + ' |')
date = sys.argv[1] if len(sys.argv) > 1 else 'now'
out = Path('F:/olp_lang_20261220/tb7/OVERFLOWS_%s.md' % date)
out.write_bytes(('# Lines over 2pt in the screen builds of the textbooks (%s)\n\nMade by tb7/gen/overflow_table.py from the build logs in '
                 'z/OpenLogic: count of overfull boxes over 2pt / the widest, in pt. The English counts are Richard\'s own layout; the SLC '
                 'books of the languages carry our fitting block in their drivers, the six generated books do not.\n\n' % date
                 + '\n'.join(rows) + '\n').encode('utf-8'))
print('\n'.join(rows))
