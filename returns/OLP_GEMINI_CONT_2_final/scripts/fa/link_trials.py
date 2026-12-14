# SPDX-License-Identifier: MIT
"""Link geometry for provisional Persian standalone jobs, irrespective of open heading and URI findings."""
from reader_common import *
import gzip,shutil
import links
def standalone():
    root=R/'proof_trials/standalone'
    records=[]
    for t in ('sets','basics'):
        p,_,_=paths(t,'fatrial')
        old=Path('fa_temp/reader/test-links')/p.name
        dst=root/t;dst.mkdir(exist_ok=True,parents=True)
        if not old.exists():
            old.parent.mkdir(exist_ok=True,parents=True)
            links.make(p,old)
        cert=old.with_suffix('.olp-links.json.gz')
        a=json.loads(gzip.decompress(cert.read_bytes()))
        assert a['status']=='pass' and not a['unresolved'] and a['source_pdf_sha256']==sha(p) and a['final_pdf_sha256']==sha(old)
        with fitz.open(old)as doc:
            rows=[]
            for pg in doc:
                words,nd,raw=inspect_page(pg)
                bad=sum('github.com/OpenLogicProject/OpenLogic/blob/master/' in j.get('uri','') and '/content/' not in j.get('uri','') for j in pg.get_links())
                rows.append([pg.number+1,words,nd,len(raw),' '.join(raw),bad])
        dump(dst/'NATIVE_FINDINGS.tsv','page words notdef raw_markers tokens incomplete_source_path',rows)
        for f in (old,cert):
            if not (dst/f.name).exists():shutil.copyfile(f,dst/f.name)
            assert sha(dst/f.name)==sha(f)
        records.append([t,sha(p),sha(old),sha(cert),a['page_count'],a['link_count'],a['summary'].get('native_foreign',0),sum(r[3]for r in rows),sum(r[5]for r in rows),'pass','open'])
    dump(root/'TRIALS.tsv','target native_sha256 projected_sha256 certificate_sha256 pages linked_rectangles native_foreign_ink raw_markers incomplete_source_path geometry_only full_reader',records)
if __name__=='__main__':standalone()
