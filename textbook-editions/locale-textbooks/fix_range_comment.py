"""fix_range_comment.py [--go] : correct the comment above \\zcsetup{rangetopair=false} (R8, commit of 21:57 UTC, 21 Dec 2026) in the
ten language files (mirror min/<l> or fr/full2, and the z copy) and in the generators mkloc.py and fr/mkfr.py. Fork 1, 21 Dec 2026.
The comment said that two consecutive references are written as a range; zref-clever's rangetopair acts only on a range written as
\\zcref[range]{a,b}: with rangetopair=false a two-member range stays a range. Comments only; the PDFs do not change.
Without --go it only reports."""
import sys
from pathlib import Path

F = Path('F:/olp_lang_20261220')
go = '--go' in sys.argv
EN_OLD = "% Two consecutive references are written as a range, as three or more are (Pedro Lima's settings, 20 Dec 2026)."
EN_NEW = "% A range in the text (\\zcref[range]) stays a range when it has only two members (Pedro Lima's settings, 20 Dec 2026)."
FR_OLD = "% Deux renvois consécutifs s'écrivent comme un intervalle, comme trois ou plus (réglages de Pedro Lima, 20 déc. 2026)."
FR_NEW = "% Un intervalle du texte (\\zcref[range]) reste un intervalle même s'il n'a que deux éléments (réglages de Pedro Lima, 20 déc. 2026)."
files = []
for l in ['es', 'id', 'zh', 'hi', 'te', 'tr', 'ps', 'pnb', 'ta']:
    files += [(F / 'min' / l / 'open-logic-locale.sty', EN_OLD, EN_NEW), (F / 'z/OpenLogic/locale' / l / 'open-logic-locale.sty', EN_OLD, EN_NEW)]
files += [(F / 'fr/full2/open-logic-locale.sty', FR_OLD, FR_NEW), (F / 'z/OpenLogic/locale/fr/open-logic-locale.sty', FR_OLD, FR_NEW)]
# the generators carry the comment inside Python strings: the same text, with the backslash of \zcref doubled where the string is not raw
gens = [(F / 'mkloc.py', EN_OLD, EN_NEW.replace('\\zcref', '\\\\zcref')), (F / 'fr/mkfr.py', FR_OLD, FR_NEW)]
for p, a, b in files + gens:
    t = p.read_text(encoding='utf-8')
    n = t.count(a)
    if b in t and n == 0:
        print('already', p); continue
    assert n == 1, (p, n)
    print('fix', p)
    if go:
        p.write_bytes(t.replace(a, b).encode('utf-8'))
