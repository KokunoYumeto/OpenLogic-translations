# render_overflows.py <log> <pdf> <min pt> <out prefix> : for every overfull box wider (or taller) than <min pt> in a build log,
# the page it lands on (the next page shipped after the warning), rendered at 60 dpi with pdftoppm as <out prefix>-<page>.png,
# so that it can be looked at. Prints one line per overflow: points, source lines, file, printed page, physical page.
# Fork 1, 21 Dec 2026 (overflows are inspected by eye; the build is changed only where one causes a visible problem).
import re, subprocess, sys
from pypdf import PdfReader
log, pdf, minpt, out = sys.argv[1], sys.argv[2], float(sys.argv[3]), sys.argv[4]
t = open(log, encoding='utf-8', errors='replace').read()
labels = PdfReader(pdf).page_labels
done = set()
for m in re.finditer(r'Overfull \\[hv]box \(([\d.]+)pt too (?:wide|high)\) (in paragraph at lines (\d+)--\d+|detected at line (\d+)|has occurred while \\output is active)', t):
    pt = float(m.group(1))
    if pt <= minpt:
        continue
    before = t[:m.start()]
    files = re.findall(r'\(([^ ()\n]*\.tex)', before)
    src = files[-1].split('content/')[-1] if files else '?'
    nxt = re.search(r'\[(\d+)[\]\s]', t[m.end():])
    pg = nxt.group(1) if nxt else '?'
    ph = [i + 1 for i, x in enumerate(labels) if x == pg]
    ph = ph[0] if ph else None
    print('%6.1fpt  line %-5s %-70s printed %-5s physical %s' % (pt, m.group(3) or m.group(4) or '-', src[:70], pg, ph))
    if ph and ph not in done:
        done.add(ph)
        subprocess.run(['pdftoppm', '-r', '60', '-f', str(ph), '-l', str(ph), '-png', pdf, out], check=False)
