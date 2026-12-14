# SPDX-License-Identifier: MIT
"""Recover immutable CP09 observations and measurements. The first two
PDFs are omitted from the continuation archive. Use saved receipts for
their checks, then run every current proof and annotation measurement
on the newly linked PDF itself. Do not recreate historical coordinates.
"""
from ar_reader import *
import collections
import st_fcenter as fc
import st_fcenter_perm as perm
import photo_print
from pagination import counts
def save(path,obj):
    path.parent.mkdir(exist_ok=True,parents=True)
    path.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
def controls(t):
    v,h=attest(t)
    received=load(F/(t+'.json'))
    native=received['native']
    original={'sha256':received['prior_sha256'],**received['prior']}
    prior,=read(CP/'ar-before-item1'/t/'PASS.tsv')
    assert prior['sha256']==native['sha256'] and int(prior['pages'])==native['pages']==len(h)
    assert original['pages']==len(h) and original['arrows']==native['arrows']
    assert original['sequent_reversals']==(300 if t=='debug' else 431) and original['reversed_rules']==18 and original['reversed_pairs']==7
    assert native['misplaced_numbers']==2 and native['reversed_pairs']==native['reversed_rules']==native['sequent_reversals']==0
    hold={}
    control_files={t+'.json':sha(F/(t+'.json'))}
    for key in [*fc.COLUMNS,'IMPACT','CONVERSIONS']:
        q=F/f'{t}_{key}.tsv'
        control_files[q.name]=sha(q)
        data=read(q)
        if key=='CONVERSIONS':
            conv=data
            assert [r['case'] for r in data]==['permutation']*3+['reduction']*13
            assert [r['verdict'] for r in data]==['finding']*3+['pass']*13
            continue
        if key=='IMPACT':
            assert [int(r['page']) for r in data]==received['changed_pages']
            assert all(r['glyph_multiset']=='equal' and int(r['total_old'])==int(r['total_new'])==int(h[int(r['page'])-1]['glyphs']) for r in data)
            continue
        assert list(data[0])==fc.COLUMNS[key].split()
        hold[key]=[list(r.values()) for r in data]
        for row in hold[key]:
            row[0]=int(row[0])
            if key=='ARROWS':row[1]=int(row[1])
            if key=='PAGES':
                for a in range(1,6):row[a]=int(row[a])
    assert fc.stats(hold)=={k:x for k,x in native.items() if k!='sha256'}
    for i,(row,k) in enumerate(zip(h,hold['PAGES'],strict=True),1):
        assert k[0]==i and k[1]==int(row['glyphs'])
    print(t,'CP09 order summary and intermediate traces authenticated',len(h),len(hold['ARROWS']),len(conv))
    return original,native,hold,conv,control_files
def order(t):
    old,intermediate,ctrl,unfixed,files=controls(t)
    fc.OUT.mkdir(exist_ok=True,parents=True)
    pdf=fc.getpdf(fc.CURRENT/t)
    scan,report=fc.analyze(pdf,fc.OUT/(t+'_after'))
    assert scan['sequent_reversals']==scan['reversed_pairs']==scan['reversed_rules']==0
    assert scan['categories']['literal-implication']==old['categories']['literal-implication']==2
    assert [(r[1],r[2],r[-1]) for r in report['ITEMS']]==[('L','1','pass'),('R','2','pass')]
    assert scan['arrows']==old['arrows'] and scan['rule_groups']==old['rule_groups']
    fc.compare(ctrl,report)
    for a,b in zip(ctrl['ARROWS'],report['ARROWS'],strict=True):
        assert a[:2]==b[:2] and a[4:6]==b[4:6] and a[-2:]==b[-2:],(a,b)
    cv=perm.conversions(pdf)
    assert all(x[-1]=='pass' for x in cv)
    assert [int(x['page']) for x in unfixed]==[x[0] for x in cv]
    dst=fc.OUT/'conversions';dst.mkdir(exist_ok=True)
    out=dst/(t+'.tsv');fc.table(out,perm.COLUMNS,cv)
    save(dst/(t+'.json'),dict(before_sha256=intermediate['sha256'],pdf_sha256=sha(pdf),tsv_sha256=sha(out),permutation=3,reduction=13,status='pass'))
    reps={p.name:sha(p) for k in fc.COLUMNS for p in [fc.OUT/(t+'_after_'+k+'.tsv')]}
    save(fc.OUT/(t+'.json'),dict(target=t,pdf_sha256=sha(pdf),before=old,intermediate=intermediate,after=scan,files=reps,checkpoint_controls=files,
       scope='Prior second printing from the saved control summary. Intermediate full traces from the pre-list and pre-conversion proof. All final positions and bindings read from the linked PDF.',status='pass'))
    print(t,'proof order verified',scan,flush=True)
def photo(t):
    p,b,d=pdfpaths(t)
    check=A/'records/comparison'
    dest=d/p.name
    out=R/'comparison';out.mkdir(exist_ok=True)
    old=load(check/f'{t}_CREDITS.json')
    assert old['current']==load(A/'builds'/t/'GATES.json')['pdf_sha256']
    assert old['identical_text'] and old['identical_pixels_144'] and old['identical_rectangles_and_actions']
    curr=load(d/'GATES.json');assert sha(dest)==curr['pdf_sha256']
    pcr=p.with_suffix('.pcr')
    assert sha(pcr)==old['credit_list_sha256'] and len(pcr.read_text().splitlines())==11
    log=dest.with_suffix('.log').read_text()
    assert pcr.name in log and 'No file '+pcr.name not in log
    actions=[];rows=[];seen=[]
    with fitz.open(dest) as doc:
        for n in old['pages']:
            pg=doc[n-1];ink=photo_print.sha(pg.get_pixmap(dpi=144,annots=False).samples)
            text=pg.get_text()
            links=list(photo_print.links(pg))
            subjects=[s.strip() for s in text.splitlines() if s.strip() in photo_print.names]
            assert len(subjects)==sum(bool(l[2]) for l in links)
            for i,y in enumerate(links,1):
                assert (y[0]==4 and y[2].startswith('figure.') and 0<y[3]<=len(doc))or(y[0]==2 and y[6]!=photo_print.sha(b''))
                actions.append([n,i,'photo' if y[2]else 'external',y[2],y[3]or '',y[6]if not y[2] else '',','.join(map(str,y[1])),photo_print.sha(json.dumps(y).encode())])
            seen+=subjects
            rows.append([n,', '.join(subjects),photo_print.sha(text.encode()),ink,len(links)])
    assert seen==photo_print.names and len(actions)==old['links']==(30 if t=='debug' else 26)
    for kind,data in [('CREDITS',rows),('CREDIT_ACTIONS',actions)]:
        path=f'{t}_{kind}.tsv'
        before=read(check/path)
        dump(out/path,' '.join(before[0]),data)
        assert before==read(out/path),path
    save(out/f'{t}_CREDITS.json',dict(target=t,phase='final',previous=old['current'],current=sha(dest),credit_list_sha256=sha(pcr),credit_entries=11,pages=old['pages'],links=len(actions),photo_page_links=11,identical_text=True,identical_pixels_144=True,identical_rectangles_and_actions=True))
    print(t,'verified credit pages and all actions',len(actions))
def pagination(t):
    p,b,d=pdfpaths(t)
    final=d/p.name
    g=load(d/'GATES.json')
    assert g['pdf_sha256']==sha(final) and g['source_pdf_sha256']==sha(p)
    prior=A/'records/comparison'
    old=load(prior/(t+'_PAGINATION.json'))
    assert old['changed_pages']==old['moved_boundaries']==0 and old['replacement_pdf_sha256']==load(A/'builds'/t/'GATES.json')['pdf_sha256']
    prev=read(prior/(t+'_PAGINATION.tsv'))
    health=read(A/'builds'/t/'PAGE_HEALTH.tsv')
    out=R/'comparison';out.mkdir(exist_ok=True)
    rows=[];diff=[];ledger=[];prior_total=current_total=0
    with fitz.open(p) as src,fitz.open(final) as doc:
        for n,(a,c,k,z) in enumerate(zip(src,doc,prev,health,strict=True),1):
            assert int(k['page'])==int(z['page'])==n
            assert a.get_texttrace()==c.get_texttrace()
            chars=counts(c)
            orig=int(k['new_glyphs'])
            now=chars.total()
            assert orig==int(k['old_glyphs'])
            allglyphs=sum(len(s['chars']) for s in c.get_texttrace())
            if orig!=now or allglyphs!=int(z['glyphs']):diff.append([n,orig,now,z['glyphs'],allglyphs])
            prior_total+=orig;current_total+=now
            rows.append([n,orig,now,prior_total,current_total,z['glyphs'],allglyphs])
            ledger.append([n,hashlib.sha256(json.dumps(sorted(chars.items()),separators=(',',':')).encode()).hexdigest(),'native and final traces identical'])
    dump(out/(t+'_PAGINATION.tsv'),'page cp09_nonspace final_nonspace cp09_cumulative final_cumulative cp09_total final_total',rows)
    dump(out/(t+'_PAGE_SHIFTS.tsv'),'page cp09_nonspace final_nonspace cp09_total final_total',diff)
    dump(out/(t+'_SYMBOLS.tsv'),'page font_code_count_sha256 link_revision',ledger)
    assert not diff,diff[:10]
    assert prior_total==current_total==old['current']
    save(out/(t+'_PAGINATION.json'),dict(target=t,phase='final',previous_pdf_sha256=old['replacement_pdf_sha256'],replacement_pdf_sha256=sha(final),previous=prior_total,current=current_total,pages=len(rows),changed_pages=len(diff),moved_boundaries=sum(r[3]!=r[4] for r in rows),scope='CP09 retains the all-glyph and non-space counts for each physical page. The new native and final glyph traces match exactly. The visual review and source-order tests cover changed page images.'))
    print(t,len(rows),'page counts and linked traces agree')
if __name__=='__main__':
    for t in sys.argv[2:]:{'controls':controls,'order':order,'photo':photo,'pagination':pagination}[sys.argv[1]](t)
