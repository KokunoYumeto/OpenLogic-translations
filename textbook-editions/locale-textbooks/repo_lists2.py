# repo_lists2.py <lang> <repo> [--full "of|by|and"] : adds the six textbooks to min/<lang>'s README.md and INDEX.md, with the language's
# own SLC line and SLC INDEX entry as templates: only the titles, the folder, the file prefix and (INDEX) the description change.
# Titles: the H1 of the agent's README; English titles from Richard's metadata; descriptions: the first paragraph of the agent's README.
# Without --full the README entry is "<title> (<English title>): <links>"; with --full (Latin-script languages) it names the authors
# of Richard's metadata as the SLC line does. Output in tb7/gen/stage/<lang>/.
import re, sys
from pathlib import Path
lang, repo = sys.argv[1], sys.argv[2]
full = sys.argv[sys.argv.index('--full') + 1].split('|') if '--full' in sys.argv else None
R = Path('F:/olp_lang_20261220/src0c87/OpenLogicProject-OpenLogic-0c87d6b/textbooks')
M = Path('F:/olp_lang_20261220/min') / lang; A = Path('F:/olp_lang_20261220/tb7') / lang / 'readme'
BOOKS = [('IC', 'incompleteness-computability', 'ic'), ('BD', 'boxes-and-diamonds', 'bd'), ('ST', 'set-theory', 'settheory'),
         ('IL', 'intermediate-logic', 'il'), ('WI', 'what-if', 'wi'), ('SPT', 'sequents-proofs-types', 'spt')]
SLC_D, SLC_EN = 'sets-logic-computation', 'Sets, Logic, Computation'
def arg(cmd, t):
    m = re.search(r'\\%s(?:\[[^]]*\])?\{((?:[^{}]|\{[^{}]*\})*)\}' % cmd, t); return m.group(1) if m else None
BASE = Path(sys.argv[sys.argv.index('--base') + 1]) if '--base' in sys.argv else M   # the files to add to (default: min/<lang>)
readme = (BASE / 'README.md').read_text(encoding='utf-8'); index = (BASE / 'INDEX.md').read_text(encoding='utf-8')
info = []
for B, d, p in BOOKS:
    en_meta = (R / d / (p + '-metadata.tex')).read_text(encoding='utf-8')
    en = 'Set Theory: An Open Introduction' if B == 'ST' else arg('setOLPbooktitle', en_meta)
    authors = [a.strip() for a in arg('setOLPauthor', en_meta).split('\\&')]
    txt = (A / (B + '.md')).read_text(encoding='utf-8')
    title = txt.split('\n', 1)[0].lstrip('# ').strip()
    para = [x for x in txt.split('\n\n')[1:] if x.strip()][0].strip()
    info.append((B, d, p, en, authors, title, para))
# README: the SLC line
m = re.search(r'^(\*\*[^*]+\*\*) (.*\(textbooks/%s\).*)$' % SLC_D, readme, re.M); assert m, 'README SLC line'
label, item = m.group(1), m.group(2)
tm = re.search(r'([_*《]*)\[(\*?)([^\]]*?)(\*?)\]\(textbooks/%s\)([_*》]*)' % SLC_D, item); assert tm
em = re.search(r'([_*]?)%s([_*]?)' % re.escape(SLC_EN), item); assert em
k = item.find('](https://github.com/KokunoYumeto/'); k = item.rfind('[', 0, k)
middle, links = item[tm.end():k], item[k:]
colon = middle.rstrip()[-1]; end = links[-1] if links[-1] in '.。۔।' else ''; links = links[:len(links) - len(end)]
new_items = []
for B, d, p, en, authors, title, para in info:
    t = '%s[%s%s%s](textbooks/%s)%s' % (tm.group(1), tm.group(2), title, tm.group(4), d, tm.group(5))
    e = em.group(1) + en + em.group(2)
    if full:
        of, by, and_ = full; who = and_.join([', '.join(authors[:-1]), authors[-1]] if len(authors) > 1 else authors)
        mid = ', %s %s %s %s%s ' % (of, e, by, who, colon)
    elif colon == '：': mid = '（%s）%s' % (e, colon)
    else: mid = ' (%s)%s ' % (e, colon)
    new_items.append('- ' + t + mid + links.replace('/download/slc-', '/download/%s-' % p) + end)
readme = readme.replace(m.group(0), label + '\n\n- ' + item + '\n' + '\n'.join(new_items))
# INDEX: the SLC entry
# the SLC entry ends with its GitHub line; what follows it (a closing note, the YAML block Richard asked for at the end) stays last
im = re.search(r'^### .*\(textbooks/%s/\)\n.*?^- \[GitHub\]\([^)]*%s\)[^\n]*\n' % (SLC_D, SLC_D), index, re.M | re.S); assert im, 'INDEX SLC entry'
block = im.group(0).rstrip('\n') + '\n'
hm = re.match(r'### \[\*(.*) \(%s\)\*\]\(textbooks/%s/\)\n' % (re.escape(SLC_EN), SLC_D), block); assert hm, 'INDEX heading'
img = '[![](textbooks/%s/slc.png)](textbooks/%s/)' % (SLC_D, SLC_D); i0 = block.index(img) + len(img)
i1 = block.index('\n\n- [', i0)
entries = []
for B, d, p, en, authors, title, para in info:
    b = '### [*%s (%s)*](textbooks/%s/)\n' % (title, en, d) + block[hm.end():block.index(img)] + img + para + block[i1:]
    b = b.replace('textbooks/%s/slc' % SLC_D, 'textbooks/%s/%s' % (d, p)).replace('textbooks/%s' % SLC_D, 'textbooks/%s' % d)
    entries.append(b)
k2 = im.end(); index = index[:k2] + '\n' + '\n'.join(entries) + index[k2:]
out = Path('F:/olp_lang_20261220/tb7/gen/stage') / lang; out.mkdir(parents=True, exist_ok=True)
(out / 'README.md').write_bytes(readme.encode('utf-8')); (out / 'INDEX.md').write_bytes(index.encode('utf-8')); print('written', out)
