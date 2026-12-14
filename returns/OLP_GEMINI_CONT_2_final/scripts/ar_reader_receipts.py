# SPDX-License-Identifier: MIT
"""Join first-pass observations to the final PDFs and scan the active receipts."""
from ar_reader import *
from asset_gate import CAND,scan_text
from collections import Counter
import gzip,shutil,datetime
S=Path('run/records/superseded')
def archive(t):
    p,b,d=pdfpaths(t)
    g=load(d/'GATES.json')
    assert sha(d/g['pdf'])==g['pdf_sha256']
    pdf=d/g['pdf']
    cert=pdf.with_suffix('.olp-links.json.gz')
    assert sha(cert)==g['audit_sha256']
    with gzip.open(cert,'rt') as stream:proof=json.load(stream)
    assert proof['final_pdf_sha256']==g['pdf_sha256'] and proof['final_bytes']==pdf.stat().st_size
    prior=proof['outline_revision']
    roots=[(proof[k+'_bytes'],proof[k+'_pdf_sha256']) for k in ('source','marked')]+[(prior['previous_bytes'],prior['previous_sha256'])]
    with pdf.open('rb') as stream:
        for length,digest in roots:
            stream.seek(0)
            assert hashlib.sha256(stream.read(length)).hexdigest()==digest
    early=S/'ar-tree1'/t
    ver,=read(early/'PASS.tsv')
    before=sha(early/ver['pdf'])
    assert ver['pdf']==p.name and ver['sha256']==before
    assert sha((early/ver['pdf']).with_suffix('.log'))==ver['saved_log_sha256']
    printings=read(R/'proof_tables'/t/'PRINT_RUN.tsv')
    assert printings[0]['pdf_sha256']==before and printings[-1]['pdf_sha256']==g['source_pdf_sha256']
    combined=[];diff=[]
    def inspect(k,name,h,old,new):
        assert sha(old)==h
        if new.exists() and sha(new)==h:location=new
        else:
            location=early/'preview'/k/name
            location.parent.mkdir(exist_ok=True,parents=True)
            if not location.exists():shutil.copyfile(old,location)
            assert sha(location)==h
            diff.append(name)
        combined.append([t,before,g['pdf_sha256'],k,name,h,str(location.relative_to('run')),'shared' if location==new else 'archived'])
    for r in read(R/f'comparison/{t}-first-observations.tsv'):
        assert r['first_pdf_sha256']==before and r['verdict']=='pass'
        name='%04d.png'%int(r['page'])
        inspect('view',name,r['image_sha256'],b/'early/view'/name,d/'view'/name)
    for r in read(R/f'comparison/{t}-first-qed.tsv'):
        assert r['first_pdf_sha256']==before
        name=r['file']
        inspect('qed',name,r['image_sha256'],b/'early/qed/closeups'/name,R/'structure/qed'/t/'closeups'/name)
    if t=='debug':
        for r in read(b/'early/debug-enlarged/DETAILS.tsv'):
            assert r['pdf_sha256']==before
            name=r['image']
            inspect('detail',name,r['image_sha256'],b/'early/debug-enlarged'/name,R/'comparison/debug-enlarged'/name)
    dump(early/'VIEWS.tsv','target first_pdf_sha256 linked_pdf_sha256 group file sha256 location status',combined)
    print(t,len(combined),'views bound, earlier images archived separately',diff)
    assert not diff,diff
def verify_registrations(t):
    d=R/'comparison'
    first=read(d/f'{t}-first.tsv')
    current=read(L/f'PAGE_RECORDS_{t}.tsv')
    matches=read(d/f'{t}-first-to-native.tsv')
    comparison=read(d/f'{t}.tsv')
    observed=read(d/f'{t}-first-observations.tsv')
    registrations=read(d/f'{t}-registered-first.tsv')
    for i,(a,b,c,e) in enumerate(zip(first,current,matches,comparison,strict=True),1):
        assert a['page']==b['page']==c['page']==e['page']==str(i)
        assert a['native_pdf_sha256']==c['first_pdf_sha256']
        assert b['pdf_sha256']==e['new_pdf_sha256'] and b['verdict']=='pass'
        assert a['image_sha256']==b['image_sha256']==c['first_image_sha256']==c['native_image_sha256']==e['image_sha256']
        assert (a['comparison']=='inspect')==(e['comparison']!='identical at both sizes')
    fresh=[a for a in first if a['comparison']=='inspect']
    for a,b,c in zip(fresh,observed,registrations,strict=True):
        i=int(a['page'])-1
        assert a['page']==b['page']==c['page']
        assert c['target']==b['target']==t
        assert b['first_pdf_sha256']==a['native_pdf_sha256'] and c['pdf_sha256']==current[i]['pdf_sha256']
        assert a['image_sha256']==b['image_sha256']==c['image_sha256']
        assert b['observations']==current[i]['observations'] and b['verdict']=='pass'
        assert c['reason_for_new_view']==comparison[i]['comparison']
        assert datetime.datetime.fromisoformat(c['utc']).tzinfo==datetime.timezone.utc
    print(t,len(first),'preview pages and',len(registrations),'new observations bound to final images')
def scan(t):
    p,b,d=pdfpaths(t)
    files=set()
    for r in [d,R/'views'/t,R/'links'/t,R/'links/edges'/t,R/'links/figures/after'/t,R/'structure/qed'/t,
              R/'comparison',R/'toolchain/variants',S/'ar-tree1'/t,S/'ar-outline-trees'/t]:
        files.update(r.rglob('*'))
    for r in [R,R/'toolchain',R/'structure/proof_order',R/'structure/proof_order/conversions',R/'structure/math_tags/after',
              R/'structure/align_refs/after',R/'structure/latin_order/after']:
        files.update(r.glob('*'+t+'*'))
    files.update([R/'proof_tables'/t/'CONVERGENCE.tsv',R/'proof_tables'/t/'PRINT_RUN.tsv',
                  L/f'PAGE_RECORDS_{t}.tsv',L/'READER_INPUTS.tsv',R/'AR_LINK_FINAL.tsv'])
    if t=='complete':files.update((R/'detail').rglob('*'))
    if (R/f'comparison/{t}-registered-first.tsv').exists():verify_registrations(t)
    result=[];failed=[]
    for path in sorted(files):
        if path.name.startswith('RECEIPTS_') or not path.is_file() or path.suffix.lower() not in {'.txt','.log','.csv','.tsv','.json','.gz','.aux'}:continue
        if 'comparison' in path.parts and not (path.name.startswith(t) or t=='debug' and 'debug-enlarged' in path.parts or t=='complete_machrek' and 'machrek-enlarged' in path.parts):continue
        if t=='complete' and 'complete_machrek' in path.name:continue
        if path.suffix=='.tsv':
            with path.open(newline='') as f:
                rows=csv.reader(f,delimiter='\t')
                columns=len(next(rows))
                assert all(len(r)==columns for r in rows),path
        with (gzip.open(path,'rb') if path.suffix=='.gz' else path.open('rb')) as f:
            counts=Counter()
            for line in f:
                if CAND.search(line):
                    counts.update(scan_text(line.decode('utf-8',errors='replace'),path.name))
        if counts['local_path'] or counts['email']:failed.append((str(path),counts['local_path'],counts['email']))
        result.append([str(path.relative_to('run')),sha(path),counts['local_path'],counts['email']])
    dump(R/'toolchain'/f'RECEIPTS_{t}.tsv','file sha256 local_path email',result)
    print(t,len(result),'text and compressed records scanned',failed)
    assert not failed
if __name__=='__main__':
    for t in sys.argv[2:]:
        {'scan':scan,'archive':archive}[sys.argv[1]](t)
