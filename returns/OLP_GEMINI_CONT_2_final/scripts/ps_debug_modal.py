# SPDX-License-Identifier: MIT
"""Bind three directly reviewed Pashto pages and their enlarged modal tables.
In the regenerated book the physical page and both raster identities control
all other page records. Run from workspace after the revised link audit.
"""
import hashlib,sys,subprocess,shutil
from pathlib import Path
import fitz
sys.path.insert(0,'run/scripts/ps')
import ps_debug_delta as delta
from st_binding import dump,digest,read
D=Path('run/records/ps/debug')
M=D.parent/'modal'
P=Path('psproofs')
p=Path('run/records/superseded/ps/modal-view/debug-after.pdf')
notes={
575:'Table 54.2 has visible gaps above the truth and falsity signs and between the middle rule and the lower diamond tips. Two four-line tableaux end in separate closure marks above the next file line.',
579:'All five rows of table 54.3 clear the horizontal rules. The eight lower tails in the first three rows and last row are separate at enlargement. Table 54.4 and a seven-line tableau fit below.',
582:'Both pairs of premises in table 54.5 sit below their respective rules. A six-line tableau and its closure mark finish above the completeness file path, and the four conditions in 54.8 have clear numbering.'}
def before():
    P.mkdir(exist_ok=True)
    with fitz.open(p) as doc:
        for n in notes:
            doc[n-1].get_pixmap(dpi=110).save(P/f'debug-review-{n:04d}.png')

def after():
    delta.carry()
    checks=read(D/'DRAFT_IDENTITY.tsv')
    assert [int(r['page']) for r in checks if r['review']=='inspect revised linked page']==list(notes)
    b,g,h=delta.linked(delta.L)
    rows=[]
    with fitz.open(b/g['pdf']) as doc:
        for r in read(M/'debug-after-images.tsv'):
            n=int(r['page'])
            f=P/f'debug-review-{n:04d}.png'
            z=hashlib.sha256(doc[n-1].get_pixmap(dpi=110).tobytes('png')).hexdigest()
            assert digest(f)==z
            assert r['page_png_sha256']==h[n-1]['image_sha256']
            assert r['image_sha256']==digest(M/r['image'])
            shutil.copyfile(f,D/f.name)
            rows.append([n,g['pdf_sha256'],h[n-1]['image_sha256'],z,r['image_sha256'],notes[n],'pass'])
    assert sorted(n[0] for n in rows)==list(notes)
    dump(D/'REVISED_TABLES.tsv','page pdf_sha256 image_sha256 png110_sha256 crop_sha256 observations verdict',rows)
    subprocess.run([sys.executable,'-B','run/scripts/ps_debug_review.py','record','debug'],
        text=True,input=''.join(f'{n} {v}\n' for n,v in notes.items()),check=True)
    delta.verify()

def details():
    draft=delta.A/'records/debug'
    old=read(draft/'DETAILS.tsv')
    current=read(D/'DETAILS.tsv')
    for a,b in zip(old,current,strict=True):
        assert a['pdf_sha256']!=b['pdf_sha256']
        assert all(a[k]==b[k] for k in a if k!='pdf_sha256')
        assert digest(draft/a['detail'])==digest(D/b['detail'])==b['detail_sha256']
    delta.qed()
    print(len(current),'proof and table enlargements verified against the reviewed pages')
if __name__=='__main__':
    {'before':before,'after':after,'details':details}[sys.argv[1]]()
