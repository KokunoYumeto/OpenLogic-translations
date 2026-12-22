r"""cmp4.py <lang> [root]: the translation (root/content, default gemini_codex4/<lang>) against Richard's English at 0c87d6b9
(z/OpenLogic/content), file by file: files, \olimport order, part/chapter ids, environments, headings, formulas (words in \text{} masked),
commands the English file lacks or that are lost, editorial notes, tokens. Report in cmp4_<lang>.txt.
Fork 2, Claude Opus 5.6 at effort max, 21 Dec 2026"""
import os, re, sys, collections
l = sys.argv[1]; R = 'F:/olp_lang_20261220/'
U = R + 'z/OpenLogic/content/'; T = (sys.argv[2] if len(sys.argv) > 2 else R + 'gemini_codex4/' + l).rstrip('/') + '/content/'
nc = lambda t: re.sub(r'(?<!\\)%.*', '', t)
IM = re.compile(r'\\olimport\*?\s*(?:\[([^\]]*)\])?\s*\{([^}]*)\}')
ID = re.compile(r'\\(olpart|olchapter|olsection|olsubsection|olsubsubsection)\*?\s*(?:\[[^\]]*\])?\s*(\{[^{}]*\})?')
ENV = re.compile(r'\\(begin|end)\{([a-zA-Z*]+)\}')
M = re.compile(r'\$\$.*?\$\$|\\\[.*?\\\]|\$(?:\\.|[^$\\])+\$|\\begin\{(align\*?|equation\*?|gather\*?|multline\*?)\}.*?\\end\{\1\}', re.S)
def norm(s):
    for _ in range(3):
        s = re.sub(r'\\(?:text|intertext|textit|textrm|mbox|emph|textsf|mathrm|textbf)\s*\{(?:[^{}]|\{(?:[^{}]|\{[^{}]*\})*\})*\}', '', s)
    s = re.sub(r'\\(?:quad|qquad|notag|,|;|!|:)', '', s)
    return re.sub(r'[\s~.,;:]+', '', s)
CMD = re.compile(r'\\[A-Za-z@]+\*?')
TOK = re.compile(r'!!(\^?a?)\{([^}]*)\}(s?)')
def rd(p): return open(p, encoding='utf-8-sig').read().replace('\r\n', '\n')
ef = {os.path.relpath(os.path.join(d, f), U).replace('\\', '/') for d, _, fs in os.walk(U) for f in fs if f.endswith('.tex')}
tf = {os.path.relpath(os.path.join(d, f), T).replace('\\', '/') for d, _, fs in os.walk(T) for f in fs}
o = open('cmp4_%s.txt' % l, 'w', encoding='utf-8'); P = lambda *a: print(*a, file=o)
P('missing files', sorted(ef - tf)); P('extra files', len(tf - ef), sorted(tf - ef)[:30])
allE = collections.Counter(); newc = collections.Counter(); where = {}; tot = collections.Counter(); lines = []
for p in sorted(ef): allE.update(CMD.findall(nc(rd(U + p))))
for p in sorted(ef & tf):
    e, t = nc(rd(U + p)), nc(rd(T + p)); r = []
    a, b = IM.findall(e), IM.findall(t)
    if a != b: r.append('IMPORT -%s +%s' % ([x for x in a if x not in b], [x for x in b if x not in a])); tot['import'] += 1
    a, b = [x for x in ID.findall(e)], [x for x in ID.findall(t)]
    if [x[0] for x in a] != [x[0] for x in b]: r.append('HEADINGS %s | %s' % ([x[0] for x in a], [x[0] for x in b])); tot['headings'] += 1
    a, b = ENV.findall(e), ENV.findall(t)
    if a != b:
        ca, cb = collections.Counter(a), collections.Counter(b); r.append('ENV -%s +%s%s' % (dict(ca - cb), dict(cb - ca), ' order' if ca == cb else '')); tot['env'] += 1
    a, b = collections.Counter(norm(m.group(0)) for m in M.finditer(e)), collections.Counter(norm(m.group(0)) for m in M.finditer(t))
    if a != b:
        x, y = list((a - b).elements()), list((b - a).elements()); tot['formula files'] += 1; tot['formulas lost'] += len(x); tot['formulas extra'] += len(y)
        r.append('MATH -%d +%d  -%s  +%s' % (len(x), len(y), [z[:70] for z in x[:4]], [z[:70] for z in y[:4]]))
    a, b = collections.Counter(CMD.findall(e)), collections.Counter(CMD.findall(t))
    x, y = {k: v for k, v in (a - b).items()}, {k: v for k, v in (b - a).items()}
    for k, v in y.items():
        if k not in allE: newc[k] += v; where.setdefault(k, p)
    if x or y: r.append('CMD -%s +%s' % (dict(list(x.items())[:14]), dict(list(y.items())[:14]))); tot['cmd files'] += 1
    a, b = collections.Counter(TOK.findall(e)), collections.Counter(TOK.findall(t))
    if collections.Counter(z[1] for z in a.elements()) != collections.Counter(z[1] for z in b.elements()): tot['token-name files'] += 1
    if r: lines.append(p + '\n    ' + '\n    '.join(r))
P('totals', dict(tot)); P('commands the English content never uses:', [(k, v, where[k]) for k, v in newc.most_common()])
P('\n'.join(lines)); o.close()
print(l, 'files', len(ef & tf), 'missing', len(ef - tf), 'extra', len(tf - ef), dict(tot)); print('  new commands', [(k, v) for k, v in newc.most_common(30)])
