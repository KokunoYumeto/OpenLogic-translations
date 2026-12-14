# SPDX-License-Identifier: MIT
"""Bind the inspected closeups and recheck warning lines at three resolutions."""
from ar_reader import *
T=('complete','complete_machrek','debug')
tags=R/'structure/math_tags/after'
def early(t):
    import st_qed,st_qed_aux,st_qed_notes
    p,b,d=pdfpaths(t)
    pdf=Path('ar_temp/proof1')/t/p.name
    root=b/'early/qed'
    early=read(R/f'comparison/{t}-first.tsv')
    assert all(r['native_pdf_sha256']==sha0 for sha0 in [sha(pdf)] for r in early)
    st_qed.check(pdf,root)
    st_qed_aux.check(pdf,pdf,root)
    st_qed_notes.inspect(pdf,root,'magnify')
    special=[]
    for q in sorted((root/'closeups').glob('*.png')):
        special.append([t,sha(pdf),q.name,sha(q)])
    dump(R/f'comparison/{t}-first-qed.tsv','target first_pdf_sha256 file image_sha256',special)
def save_observations(t):
    p,b,d=pdfpaths(t)
    pdf=Path('ar_temp/proof1')/t/p.name
    first=sha(pdf)
    root=b/'early'
    dest=R/'comparison'
    with fitz.open(pdf) as doc:
        rows=read(dest/f'{t}-first.tsv')
        assert len(rows)==len(doc) and all(v['native_pdf_sha256']==first for v in rows)
    seen=[];items=[]
    for row in (b/'observations.txt').read_text().splitlines():
        if not row.strip():continue
        label,note=row.split(maxsplit=1)
        n=int(label)
        assert len(note)>15 and n not in seen and not note.startswith('!')
        assert rows[n-1]['comparison']=='inspect' and rows[n-1]['image_sha256']==sha(root/f'view/{n:04d}.png')
        items.append([t,first,n,rows[n-1]['image_sha256'],note,'pass'])
        seen.append(n)
    assert sorted(seen)==[int(v['page']) for v in rows if v['comparison']=='inspect']
    assert len(set(v[-2] for v in items))==len(seen)
    dump(dest/f'{t}-first-observations.tsv','target first_pdf_sha256 page image_sha256 observations verdict',items)
    inspected=[]
    marks=[r for r in read(root/'qed/QED.tsv') if r['decision']!='left-clear']
    notes=[v.split(maxsplit=3) for v in (b/'endings.txt').read_text().splitlines() if v.strip()]
    for r,(page,mark,verdict,note) in zip(marks,notes,strict=True):
        assert (r['page'],r['marker'],r['sha256'])==(page,mark,first) and verdict=='pass'
        view=root/f'qed/closeups/page-{int(page):04d}-mark-{int(mark):02d}.png'
        inspected.append([t,first,page,mark,sha(view),note,verdict])
    dump(dest/f'{t}-first-endings.tsv','target first_pdf_sha256 page marker image_sha256 observations verdict',inspected)
    if t=='debug':
        enlarged=read(root/'debug-enlarged/DETAILS.tsv')
        notes=[v.split(maxsplit=3) for v in (b/'warnings.txt').read_text().splitlines() if v.strip()]
        warning=[]
        for name,i,n,note in notes:
            q,=[q for q in enlarged if q['physical_page']==n]
            assert q['pdf_sha256']==first and q['image_sha256']==sha(root/'debug-enlarged'/q['image'])
            warning.append([t,first,n,name,i,q['image_sha256'],note,'pass'])
        dump(dest/f'{t}-first-warnings.tsv','target first_pdf_sha256 page warning ordinal image_sha256 observations verdict',warning)
    print(t,len(items),'early pages reviewed and',len(inspected),'enlarged marks')
def verified(t):
    p,b,d=pdfpaths(t)
    g=load(d/'GATES.json')
    assert g['automatic_gate'] and g['olp_links'] and sha(d/p.name)==g['pdf_sha256']
    return d/p.name,b,d,g
def warnings(t):
    s,b,d,g=verified(t)
    previous=A/'builds'/t
    old=load(previous/'GATES.json')
    summary=load(d/'SECOND_PARSE.json')
    assert summary['original_log_sha256']==g['original_log_sha256']
    records=read(R/f'comparison/{t}.tsv')
    current=read(d/'detail/DETAILS.tsv')
    report=[];matched=set()
    for q,u in zip(current,read(previous/'detail/DETAILS.tsv'),strict=True):
        n=int(q['page']);a=records[n-1]
        assert q['target']==u['target']==t
        assert q['page']==u['page']==a['page'] and q['image']==u['image'] and u['dpi']==q['dpi']=='132'
        assert u['pdf_sha256']==a['prior_pdf_sha256']==old['pdf_sha256']
        assert q['pdf_sha256']==a['new_pdf_sha256']==g['pdf_sha256']
        assert q['image_sha256']==sha(d/'detail'/q['image'])
        status='inspect'
        if a['comparison']=='identical at both sizes' and q['image_sha256']==u['image_sha256']:
            assert a['prior_image_sha256']==a['image_sha256'] and a['prior_rgb108_sha256']==a['rgb108_sha256']
            status='identical at 72, 108 and 132 dpi'
            matched.add(n)
        report.append([t,n,u['pdf_sha256'],q['pdf_sha256'],u['image_sha256'],q['image_sha256'],status])
    dump(R/f'comparison/{t}-details.tsv','target page prior_pdf_sha256 final_pdf_sha256 prior_detail_sha256 final_detail_sha256 comparison',report)
    log=s.with_suffix('.log').read_text().splitlines()
    assert sha(s.with_suffix('.log'))==g['saved_log_sha256']
    inspected={}
    if (b/'warnings.txt').exists():
        for line in (b/'warnings.txt').read_text().splitlines():
            stem,label,page,note=line.split(maxsplit=3)
            assert len(note)>20 and (stem,int(label)) not in inspected
            inspected[stem,int(label)]=(int(page),note)
    used=set()
    for stem,cmd in [('PROOFTREES','prooftrees'),('WIDTH','width_review')]:
        fn=f'{stem}_{t}.tsv';prior=read(A/'records'/fn)
        text=[];width=stem=='WIDTH'
        prefix='Overfull ' if width else 'Package prooftrees Warning: Merging conflicting justifications for line '
        entries=[r for r in log if r.startswith(prefix)]
        assert len(entries)==(g['overfull'] if width else summary['other_warnings']['Package prooftrees Warning'])
        for label,(row,line) in enumerate(zip(prior,entries,strict=True),1):
            n=int(row['physical_page'])
            if n in matched:note=row['observations']
            else:
                assert (stem,label) in inspected,(n,stem,label,'new inspection required')
                page,note=inspected[stem,label]
                assert n==page and note!=row['observations']
                used.add((stem,label))
            assert row['pdf_sha256']==old['pdf_sha256'] and row['target']==t
            if width:
                assert row['result']=='pass' and line==row['warning']
                if n in matched:assert sha(d/f'detail/{n:04d}.png')==row['detail_sha256']
            else:
                m=re.search(r'line (\d+)!.*?on input line (\d+)',line)
                assert row['verdict']=='pass' and (m[1],m[2])==(row['proof_line'],row['tex_input_line'])
                if n in matched:assert row['image_sha256']==records[n-1]['image_sha256']
            text.append(str(n)+' '+note)
        subprocess.run([sys.executable,'-B','run/scripts/ar/'+cmd+'.py',t],input='\n'.join(text),text=True,check=True)
        for label,(a,c) in enumerate(zip(prior,read(R/fn),strict=True),1):
            assert c['pdf_sha256']==g['pdf_sha256'] and log[int(c['log_line'])-1].startswith(prefix)
            skip={'pdf_sha256','log_line'}
            if (stem,label) in used:
                skip.update(['observations','image_sha256','detail_sha256'])
                assert c['observations']==inspected[stem,label][1]
            assert all(a[k]==c[k] for k in a if k not in skip)
    assert used==inspected.keys()
    print(t,'exact warning image and log matches',len(matched),'of',len(report))
def table(t):
    s,b,d,g=verified(t)
    page=647 if t=='debug' else 680
    measured=read(R/'links/figures/after'/t/'MEASURE.tsv')
    top,bottom=(next(r for r in measured if r['location']==key) for key in ['logic and program','empty type'])
    for q in top,bottom:
        assert q['status']=='pass' and int(q['page'])==page
    x=float(top['rule_x'])
    box=fitz.Rect(x-7,float(top['rule_top'])-19,x+float(top['rule_width'])+7,float(bottom['rule_bottom'])+4)
    with fitz.open(s) as doc:
        doc[page-1].get_pixmap(dpi=432,clip=box).save(tags/(t+'-table.png'))
    print(t,page,'table clipping box',box)
def endings(t):
    s,b,d,g=verified(t)
    root=R/'structure/qed'/t
    first=read(R/f'comparison/{t}-first-qed.tsv')
    final=sorted((root/'closeups').glob('*.png'))
    for q,v in zip(first,final,strict=True):
        assert q['file']==v.name and q['image_sha256']==sha(v),v.name
    assert read(root/'QED_BINDINGS.tsv')==read(b/'early/qed/QED_BINDINGS.tsv')
    with (b/'endings.txt').open() as file:
        subprocess.run([sys.executable,'-B','run/scripts/ar/st_qed_notes.py','record',t],stdin=file,check=True)
    f=load(root/'QED.json')
    assert f['pdf_sha256']==g['pdf_sha256'] and not f['proof_page_flags'] and f['equal_counts']
    rows=[q for q in read(root/'QED.tsv') if q['decision']!='left-clear']
    receipt=[]
    for j,(n,q) in enumerate(zip(read(root/'QED_REVIEW.tsv'),rows,strict=True)):
        page,mark=int(n['page']),int(n['marker'])
        assert (n['page'],n['marker'])==(q['page'],q['marker']) and n['verdict']=='pass'
        sheet=f'sheet-{j//12+1:02d}.png'
        view=f'page-{page:04d}-mark-{mark:02d}.png'
        receipt.append([t,page,mark,q['sha256'],view,sha(root/'closeups'/view),sheet,sha(root/'closeups'/sheet),j%12+1,sha(root/'QED_REVIEW.tsv')])
    dump(root/'QED_INSPECTION.tsv','target page marker pdf_sha256 closeup closeup_sha256 review_sheet sheet_sha256 sheet_position review_sha256',receipt)
    print(t,len(rows),'reviewed markers bound')
def details(t):
    s,b,d,g=verified(t)
    pages=[int(r['this_page']) for r in read(tags/f'{t}-impact.tsv')]
    assert len(pages)==(9 if t=='debug' else 10)
    page_ids=','.join(map(str,sorted(set(pages))))
    notes=dict(line.split(maxsplit=1) for line in (b/'focus.txt').read_text().splitlines() if line.strip())
    assert set(notes)=={'tags','table','comma','tree','column'} and len(set(notes.values()))==5
    rows=[]
    for key,group in [('tags',page_ids),('table',647 if t=='debug' else 680)]:
        png=tags/f'{t}-{key}.png'
        rows.append([png.name,sha(png),g['pdf_sha256'],group,'pass',notes[key]])
    dump(tags/f'{t}-VIEWS.tsv','image image_sha256 pdf_sha256 pages verdict observations',rows)
    edges=R/'links/edges'/t
    other=R/'links'/t
    cite,=read(other/'CITATION_SEPARATORS.tsv')
    assert cite['pdf_sha256']==g['pdf_sha256'] and sha(other/cite['crop'])==cite['crop_sha256']
    assert load(edges/'EDGES.json')['sha256']==g['pdf_sha256']
    evidence=[];locs=read(edges/'MEASURE.tsv')
    for key,label,num,img in [('comma','author and year',cite['page'],other/cite['crop']),('column','filtration loop',locs[0]['page'],edges/'column.png'),('tree','branch labels',locs[1]['page'],edges/'tree.png')]:
        evidence.append([f'ar-link-final-proof-{t}-{key}','ar','visual '+label,f'{t} physical page {num}','pass',str(img.relative_to('run'))+' '+sha(img),notes[key],'targeted proof check'])
    dump(other/'CLOSEUPS.tsv','id edition check target result evidence reason event_type',evidence)
    print(t,'tag, table, citation and diagram images bound')
def finish():
    import stage_ar
    f={r['path']:(None,r['sha256']) for r in read(L/'FILE_LIST.tsv')}
    rows=[]
    for t in T:
        checked=stage_ar.check_reader(t,f)
        items=read(L/'builds'/t/'ITEM_ARROWS.tsv')
        assert len(items)==7 and all(r['verdict']=='pass' and r['pdf_sha256']==checked['pdf_sha256'] for r in items)
        views=read(R/'links'/t/'CLOSEUPS.tsv')
        for v in views:
            name,h=v['evidence'].split()
            assert sha(Path('run')/name)==h and v['result']=='pass'
            rows.append(list(v.values()))
        print(t,checked['pages_reviewed'],checked['proof_endings']['located'],checked['proof_endings']['magnified'],checked['design'])
    assert len(rows)==9
    dump(R/'AR_LINK_FINAL.tsv','id edition check target result evidence reason event_type',rows)
if __name__=='__main__':
    if sys.argv[1]=='finish':finish()
    else:
        for t in sys.argv[2:]:
            {'early':early,'save':save_observations,'endings':endings,'table':table,'warnings':warnings,'details':details}[sys.argv[1]](t)
