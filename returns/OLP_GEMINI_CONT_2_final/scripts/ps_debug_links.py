#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Run the edition's XDV converter. Distribute its two page-local loops,
retain all tests, merge global piece numbers in physical order, and keep
the original graphic resolution, PDF update and inverse checks intact.
Invoke from the Pashto build's locale/ps with -E -o out.pdf input.xdv.
"""
from pathlib import Path
import csv, hashlib, inspect, json, sys, os, collections, concurrent.futures, gzip
import fitz
sys.path.insert(0, str(Path('tools').resolve()))
import olp_xdv_links as converter, olp_link_rectangles as rect
ROOT=Path(__file__).resolve().parents[2]
job=os.environ.get('OLP_JOB','debug')
assert job in ['complete','debug']
D=ROOT/'run/records/ps'/job
if os.environ.get('OLP_LINK_RECEIPT'):D=Path(os.environ['OLP_LINK_RECEIPT'])
digest=converter.sha
original=rect.glyph_plan
graphic=rect.page_graphics
def worker(args):
    pdf,start,stop,expected=args
    assert digest(pdf)==expected
    body=inspect.getsource(original)
    term='for physical in range(1, len(document)+1):'
    assert body.count(term)==1
    scope=dict(vars(rect), start=start,stop=stop)
    exec(compile(body.replace(term,'for physical in range(start, stop):'),str(rect.__file__),'exec'),scope)
    report=scope['glyph_plan'](pdf)
    reader=rect.pypdf.PdfReader(pdf)
    graphics=[graphic(reader,n) for n in range(start,stop)]
    assert digest(pdf)==expected
    return report,graphics
def ordered(pdf,nworkers=7):
    with fitz.open(pdf) as doc:
        total=len(doc)
    nworkers=min(nworkers,total)
    partitions=[(i*total//nworkers+1,(i+1)*total//nworkers+1) for i in range(nworkers)]
    sha=digest(pdf)
    out=dict(counts=collections.Counter(),proposed_rectangles=[],all_page_ownership_relations=[],unresolved=[])
    fonts={}
    graphs={}
    evidence=[]
    with concurrent.futures.ProcessPoolExecutor(nworkers) as pool:
        futures=[pool.submit(worker,(pdf,a,b,sha)) for a,b in partitions]
        for (a,b),future in zip(partitions,futures,strict=True):
            report,graphics=future.result()
            assert len(report['all_page_ownership_relations'])==b-a==len(graphics)
            assert report['all_glyphs_covered_and_foreign_ink_disjoint']==(not report['unresolved'])
            out['counts'].update(report['counts'])
            out['unresolved'].extend(report['unresolved'])
            offset=len(out['proposed_rectangles'])
            index=collections.defaultdict(list)
            for idx,r in enumerate(report['proposed_rectangles'],1):
                assert r['piece_id']==idx and a<=r['physical_page']<b
                index[r['physical_page']].append(idx)
                r['piece_id']+=offset
                out['proposed_rectangles'].append(r)
            for n,(r,g) in enumerate(zip(report['all_page_ownership_relations'],graphics,strict=True),a):
                assert r['physical_page']==n==g[1]['physical_page']==len(out['all_page_ownership_relations'])+1
                assert r['content_sha256']==g[1]['content_sha256'] and r['proposed_piece_ids']==index[n]
                r['proposed_piece_ids']=[offset+i for i in index[n]]
                out['all_page_ownership_relations'].append(r)
                graphs[n]=g
            for f in report['embedded_fonts']:
                assert fonts.setdefault(f['xref'],f)==f
            evidence.append([sha,a,b-1,len(graphics),report['counts']['glyphs'],report['counts']['original_link_rectangles'],len(report['proposed_rectangles']),len(report['unresolved'])])
            print('Checked pages',a,'to',b-1,'with both decoders',flush=True)
    assert len(graphs)==total and sha==digest(pdf)
    out['counts']=dict(out['counts'])
    out['all_glyphs_covered_and_foreign_ink_disjoint']=not out['unresolved']
    out['embedded_fonts']=list(fonts.values())
    def from_worker(reader,n):
        item=graphs.pop(n)
        assert item[1]['content_sha256']==rect.base.dig(reader.pages[n-1].get_contents().get_data())
        return item
    rect.page_graphics=from_worker
    try:
        plan=rect.extend_graphic_plan(pdf,out)
        assert not graphs and sha==digest(pdf)
    finally:
        rect.page_graphics=graphic
    return plan,evidence
def dispatch(pdf):
    plan,rows=ordered(pdf,int(os.environ.get("OLP_PAGE_WORKERS","4")))
    with (D/'LINK_WORKERS.tsv').open('w') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n')
        w.writerow('marked_pdf_sha256 first last both_decoders glyphs link_rectangles glyph_proposals unresolved_before_graphic_pass'.split())
        w.writerows(rows)
    return plan
def already_checked(argv):
    # The edition's latexmkrc forces PDF output even in XDV mode. The
    # checker has then run serially through the unmodified edition helper.
    # Verify the exact result and do not re-convert the final XDV.
    pdf=Path(argv[argv.index('-o')+1])
    xdv=Path(argv[-1])
    gz=pdf.with_suffix('.olp-links.json.gz')
    if not (pdf.is_file() and gz.is_file()):return False
    with gzip.open(gz,'rt') as f:j=json.load(f)
    if j['source_xdv_sha256']!=digest(xdv):return False
    assert j['status']=='pass' and j['final_pdf_sha256']==digest(pdf)
    assert j['both_complete_byte_inverses_verified'] and all(digest(Path('tools')/k)==v for k,v in j['helper_files'].items())
    plan=j['plan']
    assert plan['all_glyphs_covered_and_foreign_ink_disjoint'] and not plan['unresolved']
    assert plan['graphic_paint_relation']['all_linked_XObject_enclosures_covered']
    pages=plan['all_page_ownership_relations']
    assert all(n==r['physical_page'] and r['every_literal_operand_matches_independent_decoder'] for n,r in enumerate(pages,1))
    assert len(j['all_marked_page_relations'])==len(pages)
    with (D/'LINK_WORKERS.tsv').open('w') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n')
        w.writerow('marked_pdf_sha256 first last both_decoders glyphs link_rectangles glyph_proposals unresolved_before_graphic_pass'.split())
        gr=plan['graphic_paint_relation']
        w.writerow([j['marked_pdf_sha256'],1,len(pages),len(pages),plan['counts']['glyphs'],plan['counts']['original_link_rectangles'],len(plan['proposed_rectangles'])-len(gr['new_piece_ids']),len(gr['all_original_pending_rows'])])
    print('Native serial converter has already certified',len(pages),'pages. Verified PDF, XDV, helpers, and both decoding passes.')
    return True
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Assertions required')
    if sys.argv[1]=='--test':
        path=Path(sys.argv[2])
        serial=rect.plan(path)
        distributed,_=ordered(path,3)
        assert serial==distributed
        print('Serial and distributed reports agree for',path.name,len(serial['all_page_ownership_relations']),'pages.')
    else:
        assert digest(Path(rect.__file__))=='fa89e10636c06288da4386b1baf34dbe881f9450abaa5559e84ff758b0755d63'
        if already_checked(sys.argv[1:]):sys.exit(0)
        rect.plan=dispatch
        sys.exit(converter.main(sys.argv[1:]))
