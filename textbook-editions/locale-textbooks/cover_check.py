"""cover_check.py <pdf> [<pdf> ...] : does the title or subtitle on the front cover run into the cover art?

Page 1 of a screen PDF and the whole page of a print cover hold the front cover. The class sets the title and subtitle in a box above
the art (\\coverartpos from the top); a translated title that needs more lines than the English one pushes the subtitle down into the
art. The art's top is read from the page itself (first row, from the top, whose pixel at the left edge is coloured: the art block is
as wide as the page), and the words from pdfplumber (the installed pdftotext is xpdf 4.00, without -bbox). Prints one line per PDF: OK or OVER, the art's top, the lowest word above it.
Only the front cover is looked at: on a print cover, words left of the front cover's left edge (the back cover, the spine) are skipped.
"""
import os, subprocess, sys, tempfile
import pdfplumber
from PIL import Image

def check(pdf):
    with tempfile.TemporaryDirectory() as d:
        subprocess.run(['pdftoppm', '-f', '1', '-l', '1', '-r', '72', '-png', pdf, os.path.join(d, 'p')], check=True)
        png = [f for f in os.listdir(d) if f.endswith('.png')][0]
        im = Image.open(os.path.join(d, png)).convert('RGB'); W, H = im.size
        art = next((y for y in range(H) if sum(im.getpixel((2, y))) < 740), None)
    with pdfplumber.open(pdf) as doc:
        pg = doc.pages[0]
        words = [(w['x0'], w['top'], w['x1'], w['bottom'], w['text'], w['size']) for w in pg.extract_words(extra_attrs=['size'])]
    front = W - 7.565 * 72 if W > 8 * 72 else 0          # print cover: the front cover is the right-hand 7.565in (trim + bleed)
    # title and subtitle: every word of the front cover in its upper half (the version mark sits at the foot of the art)
    above = [x for x in words if x[0] >= front and art is not None and x[1] < (art + H) / 2]
    low = max(above, key=lambda x: x[3]) if above else None
    over = low is not None and low[3] > art - 2
    big = max((x[5] for x in above), default=0)            # the title's font size: the largest on the cover
    tl = sorted({round(x[1]) for x in above if abs(x[5] - big) < 0.5})
    hyph = [x[4] for x in above if abs(x[5] - big) < 0.5 and x[4].endswith('-')]
    return ('OVER' if over else 'OK'), art, low, big, len(tl), hyph

def suggest(art, low, big, n, gap=12):
    """a title size (font, baselineskip) that leaves <gap> pt above the art, in Richard's ratio (40/45, 50/54): the title's n lines
    each lose the same height; fewer lines at the smaller size only help"""
    lead = {40: 45, 50: 54, 65: 70}.get(round(big), round(big * 1.08))
    need = low[3] - (art - gap)
    b1 = lead - need / max(n, 1); f1 = int(big * b1 / lead)
    return f1, round(f1 * 1.08 + 0.5)

if __name__ == '__main__':
    for pdf in sys.argv[1:]:
        try:
            st, art, low, big, n, hyph = check(pdf)
        except Exception as e:                       # a PDF being rewritten by a running build, or missing
            print('ERR  %s' % type(e).__name__, os.path.basename(pdf)); continue
        s = ('  suggest %dpt/%dpt' % suggest(art, low, big, n)) if st == 'OVER' else ''
        print('%-4s art_top=%s lowest=%s title=%.0fpt x %d lines%s%s  %s' % (st, art, ('%.1f' % low[3]) if low else '-', big, n,
              ('  hyphenated: ' + ' '.join(hyph)) if hyph else '', s, os.path.basename(pdf)))
