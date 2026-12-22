"""fix_elim_space.py [--go] : the space after a rule name such as \\Elim\\lexists, which TeX swallows, so that the next word printed
against it (found by a Bengali helper of fork 2, relayed by main at 23:1x UTC, 21 Dec 2026). The English has punctuation after the
three rule names of IC-derivations.tex (\\Elim\\lexists:, by \\Elim\\eq, and by \\Elim\\lforall.); translations that put a word there
need an empty group: \\Elim\\lexists{} word. Six editions of fork 1 have the three places, in the source of the textbook generator
(tb7/<l>/run/T/en/IC-derivations.tex) and in the two books made from it (IC's include/ic-derivations.tex and IL's
il-derivations.tex, the same text without the chapter label). The Chinese text writes these rule names straight against Chinese
text, as its content does in four places (xeCJK sets the spacing), so it is left as it is. Fork 1 (Claude Opus 5.5 at effort max)."""
import re, sys
from pathlib import Path

F = Path('F:/olp_lang_20261220')
go = '--go' in sys.argv
# a rule name's last control word, then whitespace (a line break included), then a character that starts a word
PAT = re.compile(r'(\\(?:Elim|Intro)\\[A-Za-z]+)(?=[ \t]*\n?[ \t]*[^\s\\.,;:!?)\]}\'"’”»%~{$\-—–])(?=[ \t\n])')
LANGS = ['hi', 'te', 'tr', 'ps', 'pnb', 'ta']
total = 0
for l in LANGS:
    for p in [F / 'tb7' / l / 'run' / 'T' / 'en' / 'IC-derivations.tex',
              F / 'min' / l / 'textbooks' / 'incompleteness-computability' / 'include' / 'ic-derivations.tex',
              F / 'min' / l / 'textbooks' / 'intermediate-logic' / 'il-derivations.tex']:
        t = p.read_text(encoding='utf-8')
        n, k = PAT.subn(lambda m: m.group(1) + '{}', t)
        assert k == 3, (p, k)
        print(l, p.relative_to(F).as_posix(), k, 'places')
        total += k
        if go: p.write_bytes(n.encode('utf-8'))
print(total, 'places', 'written' if go else '(dry run)')
