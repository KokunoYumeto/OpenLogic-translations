# SPDX-License-Identifier: MIT
"""Cross-check the revised reader's distributed link plan against the serial
draft. The table edit has no linked items. Global piece ordering, both
rectangles, all owned glyph positions and the graphics pass should agree.
"""
import sys,json,csv,gzip,hashlib
from pathlib import Path
sys.path.insert(0,'run/scripts/ps')
from st_binding import digest,read,dump
job=sys.argv[1] if len(sys.argv)>1 else 'debug'
assert job in ('complete','debug')
D=Path('run/records/ps')/job
A=Path('run/records/superseded/ps-first')
def canonical(v):return hashlib.sha256(json.dumps(v,sort_keys=True,separators=(',',':')).encode()).hexdigest()
def load(base,release,records):
    jobfile=Path(base)/job/'locale/ps'/f'open-logic-{job}-ps.olp-links.json.gz'
    g=json.loads((release/'builds'/job/'GATES.json').read_text())
    assert digest(jobfile)==g['audit_sha256']
    a=json.load(gzip.open(jobfile))
    assert a['status']=='pass' and a['final_pdf_sha256']==g['pdf_sha256']
    w=read(records/'LINK_WORKERS.tsv')
    assert all(r['marked_pdf_sha256']==a['marked_pdf_sha256'] for r in w)
    assert [n for r in w for n in range(int(r['first']),int(r['last'])+1)]==list(range(1,g['pages']+1))
    assert all(int(r['both_decoders'])==1+int(r['last'])-int(r['first']) for r in w)
    assert sum(int(r['link_rectangles']) for r in w)==a['plan']['counts']['original_link_rectangles']
    return a,w
def check():
    x,old=load('psfirst',A,A/'records'/job)
    y,new=load('psreaders',Path('run/releases/ps'),D)
    assert len(old)==1
    assert x['helper_files']==y['helper_files']
    assert x['converter_binary_sha256']==y['converter_binary_sha256']
    a,b=x['plan'],y['plan']
    assert a['counts']==b['counts']
    assert all(not t['unresolved'] and t['all_glyphs_covered_and_foreign_ink_disjoint'] for t in (a,b))
    ids=[]
    for n,(p,q) in enumerate(zip(a['all_page_ownership_relations'],b['all_page_ownership_relations'],strict=True),1):
        assert n==p['physical_page']==q['physical_page']
        assert p['glyphs']==q['glyphs'] and p['proposed_piece_ids']==q['proposed_piece_ids'],n
        if p['content_sha256']!=q['content_sha256']:ids.append(n)
    count=len(a['proposed_rectangles'])
    for n,(p,q) in enumerate(zip(a['proposed_rectangles'],b['proposed_rectangles'],strict=True),1):
        assert p['piece_id']==q['piece_id']==n
        assert p==q,(n,p['physical_page'],[k for k in p if p[k]!=q[k]])
    rows=[]
    for root,r,workers in [('first linked reading',x,old),('revised linked reading',y,new)]:
        t=r['plan']
        rows.append([job,root,r['final_pdf_sha256'],len(workers),len(t['all_page_ownership_relations']),t['counts']['glyphs'],t['counts']['linked_glyphs'],count,canonical(t['proposed_rectangles']),canonical(r['helper_files']),','.join(map(str,ids)),'pass'])
    assert rows[0][8:10]==rows[1][8:10]
    dump(D/'LINK_PLAN_IDENTITY.tsv','target build pdf_sha256 workers pages glyphs linked_glyphs link_pieces proposed_rectangles_sha256 helper_hashes_sha256 pages_with_different_content_streams verdict',rows)
    print(job,count,'complete link proposals in identical global order. Pages with different marked content streams',ids[:20])
if __name__=='__main__':check()
