"""fix_round_2300.py [--go] : three fixes fork 2 found in fork 1's ten editions (its message of 22:49 UTC, 21 Dec 2026), in the committed
files (min/<l>, fr/full2) and in the generators that make them. Fork 1 (Claude Opus 5.5 at effort max), 21 Dec 2026. Without --go it
only checks and reports.

(a) READMEs of id, zh, hi, ps, pnb, tr: the sentence that the text still carries our corrections of the English is out of date, since
    Gemini's second passes of 20-21 Dec are in these editions. lang/carried.py gets drop(); each of the six generators applies it.
(b) The start arrow of the state diagrams printed the English "start" in every edition but tr: each config gets
    \\AtBeginDocument{\\tikzset{initial text/.try=<word>}} with the edition's own word, before the fitting block (Tamil: at the end,
    after its part titles). The generators append the same lines to their config output (French: fr/fixfr.py, step 8).
(c) The Makefile's TEXTBOOKS listed only sets-logic-computation (French: two books): now all seven, in the order of
    lang/common4.py's BOOKS7. Generators: mktb.py and fr/mkfr.py.
"""
import importlib, re, sys
from pathlib import Path

F = Path('F:/olp_lang_20261220')
sys.path.insert(0, str(F)); sys.path.insert(0, str(F / 'tb7' / 'gen'))
from config_fit import HEAD
go = '--go' in sys.argv
BOOKS7 = 'sets-logic-computation incompleteness-computability boxes-and-diamonds set-theory intermediate-logic what-if sequents-proofs-types'
HEAD1 = HEAD.split('\n')[0]
LANGS = ['es', 'id', 'fr', 'zh', 'hi', 'te', 'tr', 'ps', 'pnb', 'ta']
CARRIED = ['id', 'zh', 'hi', 'ps', 'pnb', 'tr']
START = {  # the comment in the language of the config's own comments, and the word for "start" that the edition uses
    'es': ('Rótulo de la flecha del estado inicial en los diagramas de máquinas', 'inicio'),
    'id': ('Label panah keadaan awal pada diagram mesin', 'mulai'),
    'fr': ("Étiquette de la flèche de l'état initial dans les diagrammes de machines", 'départ'),
    'zh': ('机器状态图中初始状态箭头的标签', '开始'),
    'hi': ('मशीन-आरेखों में आरंभिक अवस्था के तीर पर लिखा शब्द', 'आरंभ'),
    'te': ('యంత్ర చిత్రాలలో ప్రారంభ స్థితి బాణంపై రాసే పదం', 'ప్రారంభం'),
    'ps': ('د ماشين په انځورونو کښې د پيل حالت په غشي ليکل شوې کلمه', 'پيل'),
    'pnb': ('مشین دیاں تصویراں وچ شروع والی حالت دے تیر اُتے لکھیا لفظ', 'شروع'),
    'ta': ('இயந்திர வரைபடங்களில் தொடக்க நிலையின் அம்பில் எழுதப்படும் சொல்', 'தொடக்கம்'),
}
def start_lines(l):
    c, w = START[l]
    return '%% %s\n\\AtBeginDocument{\\tikzset{initial text/.try=%s}}' % (c, w)

pending = {}         # path -> new text; a file changed by two fixes gets both
def cur(p): return pending[p] if p in pending else p.read_text(encoding='utf-8')
def put(p, old, new, what):
    if old == new: print('  unchanged', p.relative_to(F), what); return
    pending[p] = new; print('  change', p.relative_to(F), what)

def mirror(l): return F / 'fr' / 'full2' if l == 'fr' else F / 'min' / l
def zcopy(l): return F / 'z' / 'OpenLogic' / 'locale' / l

# ---- (a) the carried-corrections sentences
cp = F / 'lang' / 'carried.py'; ct = cp.read_text(encoding='utf-8')
DROP = '''
# Since Gemini's second passes of 20-21 Dec 2026 (merged in each edition) the texts carry none of our proposals any more, so the README
# sentences that said they did are dropped (fork 1, 21 Dec 2026): the English one and the paragraph in the edition's language.
import re as _re
_EN_RE = _re.compile(r' This text still contains corrections of ours that the English text does not have yet \\(pull requests 470 to 484 '
                     r'and others\\)\\. They are being taken out(?:; \\[list\\]\\([^)]*\\))?\\.')
def drop(r):
    r = _EN_RE.sub('', r)
    return '\\n\\n'.join(p for p in r.split('\\n\\n') if 'PROPOSED_CORRECTIONS_CARRIED.tsv' not in p)
'''
if 'def drop(' not in ct:
    put(cp, ct, ct.rstrip('\n') + '\n' + DROP, 'drop()')
    ns = {}; exec(compile(ct.rstrip('\n') + '\n' + DROP, 'carried', 'exec'), ns); drop = ns['drop']
else:
    from lang.carried import drop
print('(a)')
for l in CARRIED:
    p = mirror(l) / 'README.md'; t = p.read_text(encoding='utf-8'); n = drop(t)
    en = t.count('This text still contains corrections of ours'); para = sum('PROPOSED_CORRECTIONS_CARRIED.tsv' in x for x in t.split('\n\n'))
    assert en == 1 and 'PROPOSED_CORRECTIONS_CARRIED' not in n and 'still contains corrections' not in n, (l, en)
    # the English sentence carries the list link except in tr; the paragraph in the edition's language exists except in tr
    assert para == (0 if l == 'tr' else 2), (l, para)
    assert n.count('\n\n') == t.count('\n\n') - (0 if l == 'tr' else 1), (l, 'exactly one paragraph removed')
    put(p, t, n, 'README: the English sentence%s' % ('' if l == 'tr' else ' and the paragraph in the edition\'s language'))
    g = F / 'lang' / (l + '.py'); gt = cur(g)
    add = ("\n# Since the second passes of 20-21 Dec 2026 the text carries none of our proposals: the README sentences that said so are"
           " dropped\nfrom lang.carried import drop\nfiles['README.md']=drop(files['README.md'])\n")
    if 'drop(files' not in gt: put(g, gt, gt.rstrip('\n') + '\n' + add, 'generator applies drop()')

# ---- (b) the start label
print('(b)')
for l in START:
    for p in [mirror(l) / 'open-logic-config.sty', zcopy(l) / 'open-logic-config.sty']:
        if not p.exists(): print('  missing', p); continue
        t = p.read_text(encoding='utf-8')
        if 'initial text/.try' in t: print('  already', p.relative_to(F)); continue
        if l == 'ta':
            n = t.rstrip('\n') + '\n\n' + start_lines(l) + '\n'
        else:
            assert t.count(HEAD1) == 1, (p, t.count(HEAD1))
            s = t.index(HEAD1); n = t[:s].rstrip('\n') + '\n\n' + start_lines(l) + '\n\n' + t[s:]
        put(p, t, n, 'start label %r' % START[l][1])
    if l == 'fr':
        g = F / 'fr' / 'fixfr.py'; gt = cur(g)
        a = "keep(p,'part-notice environment of ours',t[a:b]); t=t[:a]+t[b:]; put(p,t)\n"
        b = ("keep(p,'part-notice environment of ours',t[a:b]); t=t[:a]+t[b:]\n"
             "# the label of the start arrow in the state diagrams (21 Dec 2026)\n"
             "t=t.rstrip('\\n')+'\\n\\n'+%r+'\\n'; put(p,t)\n" % start_lines('fr'))
        if 'initial text/.try' not in gt:
            assert gt.count(a) == 1; put(g, gt, gt.replace(a, b), 'fixfr.py step 8 appends the start label')
    else:
        g = F / 'lang' / (l + '.py'); gt = cur(g)
        add = ("\n# The label of the start arrow in the state diagrams, in this edition's word (21 Dec 2026)\nSTART_LABEL=%r\n"
               "_config_before_start=config\ndef config(t): return _config_before_start(t).rstrip('\\n')+'\\n\\n'+START_LABEL+'\\n'\n"
               % start_lines(l))
        if 'START_LABEL' not in gt: put(g, gt, gt.rstrip('\n') + '\n' + add, 'generator appends the start label')

# ---- (c) the Makefiles
print('(c)')
for l in LANGS:
    p = mirror(l) / 'Makefile'; t = p.read_text(encoding='utf-8')
    old = 'TEXTBOOKS = set-theory sets-logic-computation\n' if l == 'fr' else 'TEXTBOOKS = sets-logic-computation\n'
    if ('TEXTBOOKS = %s\n' % BOOKS7) in t: print('  already', p.relative_to(F)); continue
    assert t.count(old) == 1, (l, t.count(old))
    assert all((mirror(l) / 'textbooks' / b / 'Makefile').exists() for b in BOOKS7.split()), (l, 'a book without its Makefile')
    put(p, t, t.replace(old, 'TEXTBOOKS = %s\n' % BOOKS7), 'TEXTBOOKS: the seven books')
g = F / 'mktb.py'; gt = cur(g)
a = "'everything: $(ALLPDFFILES) index.html\\n\\nTEXTBOOKS = sets-logic-computation\\n\\n'"
if a in gt: put(g, gt, gt.replace(a, "'everything: $(ALLPDFFILES) index.html\\n\\nTEXTBOOKS = %s\\n\\n'" % BOOKS7), 'mktb.py: the seven books')
g = F / 'fr' / 'mkfr.py'; gt = cur(g)
a = 'TEXTBOOKS = set-theory sets-logic-computation\n'
if a in gt: assert gt.count(a) == 1; put(g, gt, gt.replace(a, 'TEXTBOOKS = %s\n' % BOOKS7), 'mkfr.py: the seven books')

print(len(pending), 'files to write')
if go:
    for p, n in pending.items(): p.write_bytes(n.encode('utf-8'))
    print('written')
    # the generators must import cleanly and give what the committed files now hold
    for l in CARRIED:
        m = importlib.import_module('lang.' + l)
        assert 'PROPOSED_CORRECTIONS_CARRIED' not in m.files['README.md'] and 'still contains corrections' not in m.files['README.md'], l
    for l in START:
        if l == 'fr': continue
        m = importlib.import_module('lang.' + l)
        assert m.START_LABEL == start_lines(l) and m.config is not m._config_before_start, l
    print('generators checked')
