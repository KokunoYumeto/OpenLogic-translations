"""fonts2sty.py <folder of a localization> [--go]

Since 22 Dec 2026 (pull request #489, commit 5e2c4d3d) sty/open-logic.sty of the Open Logic Project reads
locale/<langid>/open-logic-fonts.sty by itself, before it loads babel. This script moves a localization to that:

  - open-logic-fonts.tex, or open-logic-rtl.tex, becomes open-logic-fonts.sty (contents unchanged);
  - the lines \\input{\\olpath/locale/\\ollangid/open-logic-fonts.tex} (or -rtl.tex) go from every driver file and from include/;
  - without such a file, \\usepackage[T1]{fontenc} moves from the drivers to a new open-logic-fonts.sty;
  - comments and documentation that name the old file name the new one.

It needs Richard Zach's master of 22 Dec 2026 or later. Without --go it only lists what it would change.
Claude Opus 5.6 at effort max, 22 Dec 2026."""
import os, re, sys
sys.stdout.reconfigure(encoding='utf-8')
D = sys.argv[1].rstrip('/\\'); go = '--go' in sys.argv
old = next((f for f in ('open-logic-rtl.tex', 'open-logic-fonts.tex') if os.path.isfile(os.path.join(D, f))), None)
new = 'open-logic-fonts.sty'
if os.path.isfile(os.path.join(D, new)): sys.exit(D + ': has ' + new + ' already')
inp = re.compile(r'^[ \t]*\\input\{\\olpath/locale/\\ollangid/open-logic-(?:rtl|fonts)(?:\.tex)?\}[ \t]*(?:%.*)?\r?\n', re.M)
enc = re.compile(r'^[ \t]*\\usepackage\[T1\]\{fontenc\}[ \t]*(?:%.*)?\r?\n', re.M)
files, n = [], 0
for d, ds, fs in os.walk(D):
    ds[:] = [x for x in ds if x not in ('.git', 'content', 'fonts', 'photocredits', 'illustrations')] + (['fonts'] if d == D and 'fonts' in ds else [])
    files += [os.path.join(d, f) for f in fs if f.endswith(('.tex', '.sty', '.md', '.cff', '.txt', '.py')) or f in ('Makefile', 'latexmkrc')]
for p in sorted(files):
    b = open(p, 'rb').read()
    try: s = b.decode('utf-8')
    except UnicodeDecodeError: continue
    t, k = inp.subn('', s)
    if not old and p.endswith('.tex'): t, k = enc.subn('', t)
    t2 = re.sub(r'open-logic-rtl\.tex|open-logic-fonts\.tex', new, t); m = len(re.findall(r'open-logic-rtl\.tex|open-logic-fonts\.tex', t)); t = t2
    if t != s:
        n += 1; print('%s: %d line(s) out, %d name(s) changed' % (os.path.relpath(p, D).replace('\\', '/'), k, m))
        if go: open(p, 'wb').write(t.encode('utf-8'))
if old:
    print(old, '->', new)
    if go: os.rename(os.path.join(D, old), os.path.join(D, new))
else:
    print('new file', new)
    if go: open(os.path.join(D, new), 'w', encoding='utf-8', newline='\n').write('% Read by sty/open-logic.sty before babel. T1 fonts, so that words with accented\n% letters are hyphenated\n\\RequirePackage[T1]{fontenc}\n')
print(n, 'files;', 'done' if go else 'nothing changed (--go does it)')
