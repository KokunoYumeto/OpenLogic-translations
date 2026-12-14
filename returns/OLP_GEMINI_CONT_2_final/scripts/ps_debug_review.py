# SPDX-License-Identifier: MIT
"""Review and bind the recreated, linked Pashto diagnostic reader to the
carried reviews. Require exact image, physical page, and review identity.
Run from workspace root using the CP09 scripts in run/scripts/ps.
"""
import csv, hashlib, json, sys, re, collections, subprocess, shutil, gzip
from pathlib import Path
import fitz
sys.path.insert(0,'run/scripts/ps')
from st_binding import read, dump, digest
job=sys.argv[2] if len(sys.argv)>2 else 'debug'
assert job in ('complete','debug')
D=Path('run/records/ps')/job
L=Path('run/releases/ps')
B=L/'builds'/job
CP=Path('cp')
OLD=CP/'records/superseded/ps-pairs'
PRE=CP/'releases/ps/builds/debug'
src=Path('psreaders')/job/'locale/ps'
name='open-logic-'+job+'-ps'
def inputs():
    rows=[]
    expected={r['path']:r['sha256'] for r in json.loads(Path('work/locale/ps/COVERAGE.json').read_text())['units']}
    for row in read(CP/'records/ps/BUILD_INPUTS.tsv'):
        if row['target']!=job:continue
        h=digest(src/row['file'])
        assert h==expected[row['file']]==digest(Path('work/locale/ps')/row['file'])
        assert row['expected_sha256']==row['build_sha256']
        rows.append((row['unit'],row['file'],row['expected_sha256'],h))
    assert len(rows)==len(set(x[0] for x in rows))==722
    dump(D/'SOURCE_SHA256.tsv','unit file checkpoint_09_sha256 build_sha256',rows)
    old=read(OLD/'records/toolchain/INPUT_BINDING_debug.tsv' if job=='debug' else CP/'records/ps/toolchain/INPUT_BINDING_complete.tsv')
    for row in old:
        p=(Path('trees/en') if row['scope']=='accepted' else src)/row['project_path_or_font']
        if row['scope']=='locale':
            assert digest(p)==digest(Path('work/locale/ps')/row['project_path_or_font'])
        else: assert digest(p)==row['sha256'],p
    print('Bound all 722 units and validated',len(old),'recorder inputs including the repaired driver')
def preview():
    old=read(OLD/'builds/debug/PAGE_HEALTH.tsv')
    prev=read(OLD/'PAGE_RECORDS_debug.tsv')
    renders=read(PRE/'PLAIN_RENDER.tsv')
    original=json.loads((OLD/'builds/debug/GATES.json').read_text())
    prior=json.loads((PRE/'RENDER_INPUT.json').read_text())
    assert len(renders)==prior['pages']==830
    differs=[]
    for n,(v,p,x) in enumerate(zip(prev,old,renders,strict=True),1):
        assert n==int(v['page'])==int(p['page'])==int(x['page'])
        assert v['pdf_sha256']==original['pdf_sha256'] and x['plain_pdf_sha256']==prior['plain_pdf_sha256']
        assert v['image_sha256']==p['image_sha256']
        h=digest(PRE/'view'/f'{n:04d}.png')
        assert h==x['image_sha256']
        if h!=p['image_sha256'] or v['verdict']!='pass':
            differs.append(n)
    print('Changed from the earlier reader to the carried preview:',differs)
    assert differs==[678,694]
if __name__=='__main__' and sys.argv[1]=='inputs':
    inputs()
    if job=='debug':preview()

def readj(p):return json.loads(p.read_text())
def index():
    earlier=OLD if job=='debug' else CP/'releases/ps'
    old=read(earlier/'builds'/job/'PAGE_HEALTH.tsv')
    prev=read(earlier/f'PAGE_RECORDS_{job}.tsv')
    original=readj(earlier/'builds'/job/'GATES.json')
    prior=read(PRE/'PLAIN_RENDER.tsv') if job=='debug' else None
    fresh=read(B/'PAGE_HEALTH.tsv')
    g=readj(B/'GATES.json')
    assert g['automatic_gate'] and g['olp_links'] and len(fresh)==g['pages']
    assert g['pdf_sha256']==digest(B/g['pdf'])==digest(src/g['pdf'])
    assert len(prev)==len(old)==original['pages']
    index=[];reuse=[];different=[];repaired=[];preview_diff=[]
    early=D/'EARLY_VIEWS.tsv'
    if early.exists():
        preview_images=read(early)
        for a,b in zip(preview_images,fresh,strict=True):
            assert a['xdv_sha256']==g['xdv_sha256'] and a['image_sha256']==b['image_sha256'] and a['page']==b['page']
        print(job,len(preview_images),'converged XDV and final linked renders match')
        ids=[(job,g['pdf_sha256'],g['xdv_sha256'],digest(early),digest(B/'PAGE_HEALTH.tsv'),len(preview_images),'pass')]
        dump(D/'EARLY_IDENTITY.tsv','target pdf_sha256 xdv_sha256 preview_receipt_sha256 final_receipt_sha256 matching_pages verdict',ids)
    for i,x in enumerate(fresh,1):
        h=x['image_sha256'];rgb=x['plain_rgb108_sha256']
        assert i==int(x['page']) and h==digest(B/'view'/f'{i:04d}.png')
        before=before_rgb=preview_hash=''
        reason='new page'
        if prior is not None and i<=len(prior):
            preview_hash=prior[i-1]['image_sha256']
            assert preview_hash==digest(PRE/'view'/f'{i:04d}.png')
            if preview_hash!=h:preview_diff.append(i)
        if i<=len(prev):
            v=prev[i-1];p=old[i-1]
            assert i==int(v['page'])==int(p['page'])
            assert v['pdf_sha256']==original['pdf_sha256'] and v['image_sha256']==p['image_sha256']
            before=v['image_sha256'];before_rgb=p['plain_rgb108_sha256']
            reason='identical at both sizes' if before==h and before_rgb==rgb else 'different rendering'
            if v['verdict']!='pass':reason='previous concern'
        if reason=='identical at both sizes':
            assert v['verdict']=='pass'
            reuse.append(['ps',g['pdf'],g['pdf_sha256'],i,h,v['observations'],'pass'])
        else:
            different.append(i)
            if i in (678,694) and job=='debug':repaired.append(i)
        index.append([job,i,original['pdf_sha256'],g['pdf_sha256'],before,h,before_rgb,rgb,reason,preview_hash])
    dump(Path('run/records/ps/comparison')/(job+'.tsv'),'target page prior_pdf_sha256 new_pdf_sha256 prior_image_sha256 image_sha256 prior_rgb108_sha256 rgb108_sha256 comparison diagnostic_preview_sha256',index)
    dump(Path('run/records/ps/views')/job/'identical.tsv','edition pdf pdf_sha256 page image_sha256 observations verdict',reuse)
    print(job,'reused',len(reuse),'independent page reviews needed',len(different),different)
    if job=='debug':print('Changes from the diagnostic preview:',preview_diff)
    sys.stdout.flush()

def fonts():
    import st_fonts,tempfile
    scratch=Path('psreaders')/job
    with tempfile.TemporaryDirectory(dir=scratch) as tmp:
        current=st_fonts.bind(job,Path(tmp).resolve())
    out=D/'FONT_INPUTS.tsv'
    dump(out,'target source path role bytes sha256 evidence pdf_objects pdf_names',current)
    then=read(CP/'records/toolchain/FONTS_ps.tsv')
    source={r['path']:r['sha256'] for r in then}
    now=read(out)
    assert all(r['sha256']==source[r['path']] for r in now if r['source']!='generated TeX maps')
    import st_families
    previous_read=st_families.read
    st_families.read=lambda path:previous_read(out if path.name=='FONTS_ps.tsv' else path)
    st_families.families(job)
    fam=read(Path('run/records/ps/toolchain')/f'FAMILIES_{job}.tsv')
    prior=read(CP/'records/ps/toolchain/FAMILIES_complete.tsv')
    for r,t in zip(fam,prior,strict=True):
        assert all(r[k]==t[k] for k in ('family','style','sha256','file'))

def details():
    import ps_debug_tables as check_tables
    from contact import sheets
    g=readj(B/'GATES.json')
    N=g['pages'];ph=g['pdf_sha256']
    lines=list(check_tables.trace(job,L/'builds'))
    assert len(lines)==(357 if job=='complete' else 221)
    assert sum(r['expected_first_code']=='empty' for r in lines)==(5 if job=='complete' else 0)
    assert all(r['result']=='pass' and float(r['preceding_edge_pt'])<float(r['arrow_left_pt']) and (not r['following_origin_pt'] or float(r['arrow_right_pt'])<float(r['following_origin_pt'])) for r in lines)
    dump(Path('run/records/ps/arrow_input')/f'TABLES_{job}_updated.tsv',' '.join(lines[0]),[r.values() for r in lines])
    print(job,len(lines),'split sequent lines passed')
    import contextlib,io
    with contextlib.redirect_stdout(io.StringIO()):sheets(job,1,N)
    sheetlist=[]
    for i in range(1,N+1,12):
        end=min(i+11,N)
        p=B/'sheets'/f'{i:04d}-{end:04d}.jpg'
        sheetlist.append([p.name,i,end,digest(p),ph])
    dump(B/'SHEETS.tsv','sheet first_page last_page sha256 pdf_sha256',sheetlist)
    print(job,len(sheetlist),'sheets')
    early=OLD/'records' if job=='debug' else CP/'records/ps'
    r=read(early/f'PROOFTREES_{job}.tsv')
    fresh=read(B/'PAGE_HEALTH.tsv')
    different=[n['physical_page'] for n in r if n['image_sha256']!=fresh[int(n['physical_page'])-1]['image_sha256']]
    if different:
        print('Inspect changed proof trees',different)
        return
    text=''.join(n['physical_page']+' '+n['observations']+'\n' for n in r)
    subprocess.run([sys.executable,'-B','run/scripts/ps/prooftrees.py',job],input=text,text=True,check=True)
    for a,b in zip(r,read(Path('run/records/ps')/f'PROOFTREES_{job}.tsv'),strict=True):
        assert all(a[k]==b[k] for k in a if k not in ('pdf_sha256','log_line'))
    print(job,'proof warnings bound by identical page and proof-line numbers')

if __name__=='__main__' and sys.argv[1] in ('index','fonts','details'):globals()[sys.argv[1]]()

def record():
    import arrow_views, collect_views
    arrow_views.old=OLD if job=='debug' else CP/'releases/ps'
    arrow_views.review(job,'first')
    collect_views.collect(job)
def pair():
    import st_binding
    for t in ('complete','debug'):
        profile=Path('psreaders')/t/'locale/ps'
        for item in read(Path('run/records/ps')/t/'SOURCE_SHA256.tsv'):
            n=item['file']
            assert digest(profile/n)==digest(Path('work/locale/ps')/n)==item['build_sha256']
        assert digest(profile/'open-logic-coverage-map.tex')==digest(Path('work/locale/ps/open-logic-coverage-map.tex'))
    subprocess.run([sys.executable,'-B','run/scripts/ps/coverage_sync.py'],check=True)
    st_binding.pair()
if __name__=='__main__' and sys.argv[1] in ('record','pair'):globals()[sys.argv[1]]()
