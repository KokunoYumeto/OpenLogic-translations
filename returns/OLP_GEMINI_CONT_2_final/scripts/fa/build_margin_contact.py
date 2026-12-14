# SPDX-License-Identifier: MIT
"""Recheck the stale diagnostic label that covered a link on physical page 614."""
from build_margin import *
from reader_common import paths,load
from build_check import RECS
origin='sth:choice:banach:{sec}'
related='sth:choice:justifications:{choiceset}'
target='sth:replacement:extrinsic:sec'
def inspect(pdf,aux,stage,save_crop):
    met,ps=position_data(aux)
    records={r['id']:r for r in ps}
    text=aux.read_text()
    names=re.findall(r'\\newlabel\{'+re.escape(target)+r'\}.*\{(section\.\d+)\}',text)
    assert len(names)==1
    name=names[0]
    spots={}
    rows=[]
    with fitz.open(pdf) as doc:
        for ident,query in [(1938,related),(1939,origin)]:
            rec=records[ident]
            n=rec['page']
            page=doc[n-1]
            span,=[s for s in page.get_texttrace() if s['font'].startswith('LMMono')
                  and abs(s['size']-TINY)<.01 and ''.join(chr(c[0]) for c in s['chars'])==query]
            r=fitz.Rect(span['bbox'])
            assert abs(rec['x']*SP-r.x0)<.02
            on_side=abs(rec['x']-rec['expected'])<=1
            inside=page.rect.contains(r)
            separated=r.x1<=72 or r.x0>=540
            links=[fitz.Rect(v['from']) for v in page.get_links() if v.get('nameddest')==name]
            if ident==1939:assert links
            intersects=sum(r.intersects(q)for q in links)
            good=on_side and inside and separated and not intersects
            if save_crop and ident==1939:
                view=fitz.Rect(0,r.y0-35,220,r.y1+35)
                page.get_pixmap(matrix=fitz.Matrix(2,2),clip=view,alpha=False).save(RECS/f'BANACH_{stage}.png')
            rows.append([stage,sha(pdf),sha(aux),n,ident,query,round(r.x0,3),round(r.x1,3),round(r.y0,3),
                         round(r.y1,3),round(rec['expected']*SP,3),int(on_side),int(inside),int(separated),
                         name,len(links),intersects,int(good)])
    print(stage,[(row[3],row[4],row[6],row[-2],row[-1])for row in rows])
    return rows
def verify(full):
    jobs=[]
    p=Path('run/records/fa/axiom_trials/first-debug/open-logic-debug-fa.pdf')
    prior=inspect(p,p.with_suffix('.aux'),'prior',True)
    assert prior[-1][3]==614 and prior[-1][-2]==1 and all(not x[-1]for x in prior)
    jobs.extend(prior)
    p,b,d=paths('debug')
    for snap in sorted((b/'passes').glob('*/'+p.name)):
        jobs.extend(inspect(snap,snap.with_suffix('.aux'),'reprint-'+snap.parent.name,False))
    if full:
        g=load(d/'GATES.json')
        assert sha(d/p.name)==g['pdf_sha256']and g['automatic_gate']
        linked=inspect(d/p.name,p.with_suffix('.aux'),'linked',True)
        assert all(v[-1]for v in linked)
        jobs.extend(linked)
    dump(RECS/'BANACH_LINK.tsv','stage pdf_sha256 aux_sha256 physical_page id label left right top bottom expected_left_sp_as_bp correct_x inside_page outside_body target link_rectangles intersecting_rectangles clear',jobs)
if __name__=='__main__':
    assert __debug__
    verify('--progress' not in sys.argv)
