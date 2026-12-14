# SPDX-License-Identifier: MIT
"""Measure the type above Figure 27.1 in the warm Persian reader previews."""
import csv, hashlib, json
from pathlib import Path
import fitz
import numpy as np

DEST=Path('run/records/superseded/fa-warm/fig27')
DEST.mkdir(parents=True,exist_ok=True)
def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def measure(subset,job,n):
    d=Path('fa_temp/reader')/subset/job
    pdf=d/f'open-logic-{job}-fa.pdf'
    image=d/'review/view'/f'{n:04d}.png'
    source=d/'review/SOURCE.tsv'
    with source.open() as inp:
        ref,=[r for r in csv.DictReader(inp,delimiter='\t') if int(r['page'])==n]
    assert sha(pdf)==ref['native_pdf_sha256'] and sha(image)==ref['image_sha256']
    with fitz.open(pdf) as reader:
        page=reader[n-1]
        box,=[r for r in page.get_drawings() if 169.99<r['rect'].width<170.2 and 85<r['rect'].height<85.5]
        r=box['rect']
        top=r.y0-box['width']/2
        crop=fitz.Rect(200,round(top)-17,550,round(top)+23)
        target=DEST/f'{job}-{n}.png'
        page.get_pixmap(clip=crop,matrix=fitz.Matrix(5,5)).save(target)
        roi=fitz.Rect(r.x0+3,top-8,r.x1-3,top+1)
        k=60
        pix=page.get_pixmap(clip=roi,matrix=fitz.Matrix(k,k),colorspace=fitz.csGRAY)
        field=np.frombuffer(pix.samples,dtype=np.uint8).reshape((pix.height,pix.width))
        dark=np.where((field<128).any(axis=1))[0]
        gaps=[(int(i),int(j)) for i,j in zip(dark,dark[1:]) if j-i>1]
        old,new=gaps[-1]
        assert abs(top-(pix.y+new)/k)<1/k
        blank=new-old-1
        assert blank>0 and np.all(field[old+1:new,:]>=128)
        return dict(proof=subset,job=job,physical_page=n,source_table_sha256=sha(source),reader=pdf.name,
                    **ref,figure_bounds_pt=list(r),stroke_width_pt=box['width'],top_edge_pt=top,
                    crop=target.name,crop_sha256=sha(target),crop_pts=list(crop),crop_dpi=360,
                    measured_window_pts=list(roi),measurement_dpi=72*k,threshold=128,
                    last_ink_row_before_rule=pix.y+old,first_rule_row=pix.y+new,
                    clear_rows=blank,gap_pt=blank/k)
if __name__=='__main__':
    report=dict(
        scope="Warm Persian page images only. Transfer to another printing requires matching image digest and physical page.",
        subject="Figure 27.1, preceding Persian line and upper border of diagram.",
        script_sha256=sha(Path(__file__)),pymupdf=fitz.VersionBind,
        method="Top-down PDF page coordinates. Sample the eight points above the outer edge and one point through the stroke, omitting the three-point rounded ends. Each clear row has no pixel darker than 128. Measure the last clear band immediately above the first row of the top rule.",
        reading="The border is close to the text. The enlarged view shows a distinct gap, including beneath chi. All words and labels remain legible.",
        observations=[measure('warm2','complete',284),measure('warm','debug',270)])
    (DEST/'MEASUREMENT.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
    print([(r['job'],r['physical_page'],r['gap_pt']) for r in report['observations']])
