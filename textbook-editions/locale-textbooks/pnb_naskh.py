"""pnb_naskh.py [TARGET] : the Naskh version of the Punjabi (Shahmukhi) edition in Richard's layout (R2, script versions).
Fork 1 (5c7e951b, Claude Opus 5.5 at effort max), 21 Dec 2026.

The same text in Noto Naskh Arabic instead of Noto Nastaliq Urdu, as on archive/edition-2026-12 (c3a1dbe2, release v0.5.0), done
the way OpenLogic-ar carries its Eastern-digit version: a driver *-naskh.tex defines \\OLPunjabiNaskh and reads the main driver;
open-logic-rtl.tex chooses the font by it, open-logic-config.sty the line spacing (Naskh 1.25, Nastaliq 1.65, as on the archive
branch), the colophon names the font. The Nastaliq output is unchanged (every switch is \\ifdefined\\OLPunjabiNaskh).

TARGET is the repository copy (default F:/olp_lang_20261220/min/pnb). Idempotent: run it again after a regeneration (mkloc.py pnb,
make_textbooks.py). It writes
  - open-logic-rtl.tex, open-logic-locale.sty and fonts/OFL.txt as lang/pnb.py generates them (font switch, colophon, the
    copyright line of Noto Naskh Arabic), checked to differ from the present files only there;
  - the spacing switch in open-logic-config.sty (that file has later steps on top of the generator: config_fit.py etc.);
  - fonts/NotoNaskhArabic-{Regular,Bold}.ttf (version 2.021, OFL 1.1) from repos/pnb.zip;
  - open-logic-complete-naskh.tex; in each textbook folder <p>-{screen,print,print-cover}-naskh.tex and the metadata
    <p>-{screen,print}-naskh-pnb.xmpdata (copies, as OpenLogic-ar does);
  - the Naskh lines in INDEX.md, README.md and each textbook's README.md.
"""
import importlib.util
import re
import sys
import zipfile
from pathlib import Path

F = Path('F:/olp_lang_20261220')
T = Path(sys.argv[1]) if len(sys.argv) > 1 else F / 'min/pnb'
BOOKS = [('sets-logic-computation', 'slc'), ('incompleteness-computability', 'ic'), ('boxes-and-diamonds', 'bd'),
         ('set-theory', 'settheory'), ('intermediate-logic', 'il'), ('what-if', 'wi'), ('sequents-proofs-types', 'spt')]
REL = 'https://github.com/KokunoYumeto/OpenLogic-pnb-Arab-PK/releases/latest/download/'


def rd(p):
    return p.read_text(encoding='utf-8')


def wr(p, t):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes(t.encode('utf-8') if isinstance(t, str) else t)


def changed_only(old, new, added, removed):
    """every added line carries one of the marks in added, every removed line one of those in removed"""
    import difflib
    d = [x for x in difflib.unified_diff(old.split('\n'), new.split('\n'), lineterm='', n=0)
         if x[:1] in '+-' and x[:3] not in ('+++', '---')]
    bad = [x for x in d if not any(a in x for a in (added if x[0] == '+' else removed))]
    assert not bad, bad[:5]
    return len(d)


# 1. the files lang/pnb.py generates
sys.path.insert(0, str(F))
s = importlib.util.spec_from_file_location('mkloc_naskh', str(F / 'mkloc.py'))
M = importlib.util.module_from_spec(s)
s.loader.exec_module(M)
L = M.load('pnb')
B = M.base('pnb')
g = lambda p: B[p].decode('utf-8-sig').replace('\r\n', '\n')
gen = {'open-logic-rtl.tex': L.files['open-logic-rtl.tex'],
       'open-logic-locale.sty': L.locale(g('open-logic-locale.sty'), M.names(L, 'pnb', B)),
       'fonts/OFL.txt': L.files['fonts/OFL.txt']}
ADDED = ('OLPunjabiNaskh', 'NotoNaskhArabic', 'notofonts/arabic', '\\else', '\\fi', '\\babelfont[urdu]')
REMOVED = ('Noto Nastaliq Urdu',)
for k, v in gen.items():
    n = changed_only(rd(T / k), v, ADDED, REMOVED)
    wr(T / k, v)
    print(k, n, 'lines changed')

# 2. the line spacing in the config
c = rd(T / 'open-logic-config.sty')
a = '% نستعلیق لئی سطراں وچ ودھ تھاں، تے سطراں وچ تھوڑی لچک\n\\linespread{1.65}\n'
b = ('% نستعلیق لئی سطراں وچ ودھ تھاں، تے سطراں وچ تھوڑی لچک؛ نسخ والے نسخے (\\OLPunjabiNaskh) وچ گھٹ\n'
     '\\ifdefined\\OLPunjabiNaskh\\linespread{1.25}\\else\\linespread{1.65}\\fi\n')
if a in c:
    wr(T / 'open-logic-config.sty', c.replace(a, b, 1))
    print('open-logic-config.sty: spacing switch added')
else:
    assert b in c
    print('open-logic-config.sty: spacing switch present')

# 3. the fonts
z = zipfile.ZipFile(F / 'repos/pnb.zip')
n0 = z.namelist()[0].split('/')[0] + '/'
for f in ('NotoNaskhArabic-Regular.ttf', 'NotoNaskhArabic-Bold.ttf'):
    wr(T / 'fonts' / f, z.read(n0 + 'fonts/' + f))

# 4. the drivers
wr(T / 'open-logic-complete-naskh.tex',
   '% پورا متن نسخ رسم الخط وچ: ایہ فائل \\OLPunjabiNaskh مقرر کر کے open-logic-complete.tex پڑھدی اے\n'
   '% (فونٹ: open-logic-rtl.tex؛ سطراں دا فاصلہ: open-logic-config.sty)۔\n'
   '\\def\\OLPunjabiNaskh{1}\n\\input{open-logic-complete.tex}\n')
for d, p in BOOKS:
    bd = T / 'textbooks' / d
    for j in ('screen', 'print', 'print-cover'):
        assert (bd / f'{p}-{j}.tex').exists(), (d, p, j)
        wr(bd / f'{p}-{j}-naskh.tex',
           f'% ایہ کتاب نسخ رسم الخط وچ: ایہ فائل \\OLPunjabiNaskh مقرر کر کے {p}-{j}.tex پڑھدی اے۔\n'
           f'\\def\\OLPunjabiNaskh{{1}}\n\\input{{{p}-{j}.tex}}\n')
    for j in ('screen', 'print'):
        wr(bd / f'{p}-{j}-naskh-pnb.xmpdata', (bd / f'{p}-{j}-pnb.xmpdata').read_bytes())

# 5. INDEX.md
t = rd(T / 'INDEX.md')
a = '- [Open Logic Text، پورا متن](open-logic-complete-pnb.pdf)'
i = t.index(a)
e = t.index('\n', i) + 1
line = '- [Open Logic Text، پورا متن، نسخ رسم الخط وچ](open-logic-complete-naskh-pnb.pdf): اوہی PDF فائل، نستعلیق دی تھاں نسخ رسم الخط وچ۔\n'
if line not in t:
    t = t[:e] + line + t[e:]
for d, p in BOOKS:
    a = f'- [چھپائی نسخہ (PDF)](textbooks/{d}/{p}-print-pnb.pdf)\n'
    add = (f'- [سکرین نسخہ، نسخ رسم الخط وچ (PDF)](textbooks/{d}/{p}-screen-naskh-pnb.pdf)\n'
           f'- [چھپائی نسخہ، نسخ رسم الخط وچ (PDF)](textbooks/{d}/{p}-print-naskh-pnb.pdf)\n')
    assert t.count(a) == 1, (d, t.count(a))
    if add not in t:
        t = t.replace(a, a + add)
wr(T / 'INDEX.md', t)

# 6. README.md: the complete text in Naskh, a sentence, and the Naskh links of each textbook
t = rd(T / 'README.md')
a = f'**[پورا متن (PDF)]({REL}open-logic-complete-pnb.pdf)**\n'
add = (f'**[پورا متن، نسخ رسم الخط وچ (PDF)]({REL}open-logic-complete-naskh-pnb.pdf)**\n\n'
       'نسخ رسم الخط والیاں PDF فائلاں دے ناں وچ `-naskh` اے؛ اوہ `*-naskh.tex` توں بندیاں نیں تے اوہناں دا فونٹ Noto Naskh Arabic اے۔\n')
assert t.count(a) == 1
if add not in t:
    t = t.replace(a, a + '\n' + add)
for d, p in BOOKS:
    a = f'[چھپائی نسخہ (PDF)]({REL}{p}-print-pnb.pdf)'
    add = (f'، [سکرین نسخہ، نسخ وچ (PDF)]({REL}{p}-screen-naskh-pnb.pdf)'
           f'، [چھپائی نسخہ، نسخ وچ (PDF)]({REL}{p}-print-naskh-pnb.pdf)')
    assert t.count(a) == 1, (p, t.count(a))
    if a + add not in t:
        t = t.replace(a, a + add)
wr(T / 'README.md', t)

# 7. each textbook's README.md: one paragraph after the one on its drivers
for d, p in BOOKS:
    q = T / 'textbooks' / d / 'README.md'
    t = rd(q)
    par = (f'نسخ رسم الخط والے نسخے `{p}-screen-naskh.tex`، `{p}-print-naskh.tex` تے `{p}-print-cover-naskh.tex` توں بندے نیں '
           f'(`{p}-screen-naskh-pnb.pdf`، `{p}-print-naskh-pnb.pdf`، `{p}-print-cover-naskh-pnb.pdf`)۔\n')
    if par in t:
        continue
    m = re.search(r'^`' + re.escape(p) + r'-screen\.tex`[^\n]*\n', t, re.M)
    assert m, (d, 'driver paragraph not found')
    t = t[:m.end()] + '\n' + par + t[m.end():]
    wr(q, t)
print('drivers, metadata, INDEX and README written in', T)
