# SPDX-License-Identifier: MIT
"""Bind the detailed examination of the repaired Arabic diagnostic pages."""
from ar_reader import *
t='debug'
def inspect(early):
    src,b,d=pdfpaths(t)
    path=Path('ar_temp/proof1')/t/src.name if early else d/src.name
    directory=(b/'early' if early else R/'comparison')/'debug-enlarged'
    directory.mkdir(exist_ok=True,parents=True)
    out=[]
    if not early:assert sha(path)==load(d/'GATES.json')['pdf_sha256']
    with fitz.open(path) as pdf:
        def crop(n,rect,dpi):
            pg=pdf[n-1]
            dst=directory/f'{n:04d}.png'
            pg.get_pixmap(dpi=dpi,clip=fitz.Rect(rect) if rect else None).save(dst)
            comparison='first'
            h=sha(dst)
            if not early:
                prior=b/'early/debug-enlarged'/dst.name
                assert h==sha(prior),n
                comparison='identical'
                if n==486:assert h==sha(d/'detail'/dst.name)
            out.append([n,sha(path),dst.name,dpi,','.join(map(str,rect)) if rect else 'full page',h,comparison])
        crop(486,None,132)
        crop(571,(68,450,545,590),216)
        crop(585,(62,575,549,645),216)
        crop(603,(240,137,545,199),252)
        crop(639,(170,440,467,715),216)
        crop(640,(195,63,464,212),216)
    dump(directory/'DETAILS.tsv','physical_page pdf_sha256 image dpi clip_pt image_sha256 comparison',out)
    print(t,len(out),'enlargements',out[-1][-1])
if __name__=='__main__':
    assert sys.argv[1] in ('first','final')
    inspect(sys.argv[1]=='first')
