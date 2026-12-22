"""fix_lost_space.py [--go] : the space after one-word commands (\\Cut, \\CutCS, \\QR, \\MP, \\FalseInt, \\FalseCl, \\Dual, the \\stages...
names, \\limofsize ...) that TeX swallows, so that the next word, formula or token printed against the command. Places from fork 2's
list fork2/LOST_SPACE_other_languages.tsv (Claude Opus 5.6 at effort max, 23:50 UTC, 21 Dec 2026), for hi, ps and id; the cure is
Richard's own form, \\Cut{} (he writes \\CutCS{}, \\MP{}). The Chinese places (11) are left: each is followed by a Chinese character,
and the Chinese content writes these names straight against Chinese text elsewhere (xeCJK sets that spacing). A scan of fork 1's ten
editions with the same commands found no place outside this list that is followed by a word, formula or token (the other matches are
in math or tables). Writes each changed file in min/<l> and in overlay/<l> (the generator's hand edits, which mkloc.py lays over its
output). Fork 1 (Claude Opus 5.5 at effort max), 21-22 Dec 2026."""
import csv, re, sys, collections
from pathlib import Path

F = Path('F:/olp_lang_20261220')
go = '--go' in sys.argv
LANGS = ['hi', 'ps', 'id']
rows = list(csv.reader(open(F / 'fork2' / 'LOST_SPACE_other_languages.tsv', encoding='utf-8'), delimiter='\t'))[1:]
want = collections.Counter((r[0], r[1], int(r[2])) for r in rows if r[0] in LANGS)
M = ['CutCS', 'Cut', 'Dual', 'FalseCl', 'FalseInt', 'MP', 'Nec', 'PL', 'QR', 'RK', 'limofsize', 'stagesacc', 'stagescofin',
     'stagesinex', 'stagesinf', 'stagesord', 'stagessucc']
# the command, then blanks (or the end of the line), then a word (any script), a digit, a formula ($) or a token (!!)
PAT = re.compile(r'\\(?:' + '|'.join(M) + r')(?![A-Za-z{])(?=(?:[ \t]+|[ \t]*\n[ \t]*)(?:[^\W_]|\$|!!))')
files = collections.defaultdict(list)
for (l, f, ln), n in want.items(): files[(l, f)].append((ln, n))
total = 0
for (l, f), lines in sorted(files.items()):
    p = F / 'min' / l / f; t = p.read_text(encoding='utf-8')
    starts = [0] + [m.end() for m in re.finditer('\n', t)]
    hits = [m for m in PAT.finditer(t)]
    keep = []
    for ln, n in lines:
        a, b = starts[ln - 1], (starts[ln] if ln < len(starts) else len(t))
        here = [m for m in hits if a <= m.start() < b]
        assert len(here) == n, (l, f, ln, n, len(here), t[a:b][:120])
        keep += here
    new = t
    for m in sorted(keep, key=lambda m: -m.end()): new = new[:m.end()] + '{}' + new[m.end():]
    total += len(keep)
    print(l, f, len(keep))
    if go:
        p.write_bytes(new.encode('utf-8'))
        q = F / 'overlay' / l / f; q.parent.mkdir(parents=True, exist_ok=True); q.write_bytes(new.encode('utf-8'))
print(total, 'places;', sum(want.values()), 'in the list', '(written)' if go else '(dry run)')
