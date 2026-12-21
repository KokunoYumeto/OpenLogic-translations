"""overflow_where.py <log>... : every overfull box over 2pt in a TeX log, with the source file open at that point, the kind
(paragraph / alignment / detected) and its lines, and the start of the box listing. Fork 1, 21 Dec 2026."""
import re, sys
for f in sys.argv[1:]:
    t = open(f, encoding='utf-8', errors='replace').read()
    # file stack: track ( and ) of opened files, roughly, by "(./..." or "(../" tokens
    print('=====', f.replace('\\', '/').split('/locale/')[-1])
    for m in re.finditer(r'Overfull \\([hv])box \(([\d.]+)pt too (?:wide|high)\) (in paragraph at lines (\d+)--(\d+)|in alignment at lines (\d+)--(\d+)|detected at line (\d+)|has occurred while \\output is active)', t):
        if float(m.group(2)) <= 2: continue
        pre = t[:m.start()].replace('\n', '')
        files = re.findall(r'\((?:\.\./)*(?:\./)?((?:locale/[a-z-]+/)?(?:content|textbooks|courses)?/?[^\s()]+\.tex)', pre)
        src = files[-1] if files else '?'
        kind = m.group(3).split(' at ')[0] if 'at' in m.group(3) else m.group(3)[:20]
        lines = '-'.join(x for x in m.group(4, 5, 6, 7, 8) if x)
        box = t[m.end():m.end() + 160].replace('\n', ' ').strip()
        print('%5.1fpt %-14s %-9s %s | %s' % (float(m.group(2)), kind[:14], lines, src[-75:], box[:110]))
