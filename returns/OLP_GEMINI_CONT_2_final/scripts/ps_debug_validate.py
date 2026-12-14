# SPDX-License-Identifier: MIT
"""Magnify the changed Pashto proof pages and bind reviews to the final diagnostic file."""
import csv,sys,json,hashlib,re
from pathlib import Path
import fitz
sys.path.insert(0,'run/scripts/ps')
from st_binding import digest,read,dump
L=Path('run/releases/ps')
B=L/'builds/debug'
D=Path('run/records/ps/debug')
Q=D.parent/'structure/qed/debug'
aux=Path('psreaders/debug/locale/ps/open-logic-debug-ps.aux')
def readj(f):return json.loads(f.read_text())
def zoom():
    g=readj(B/'GATES.json')
    h=g['pdf_sha256']
    p=B/g['pdf']
    assert h==digest(p)
    arrows=read(B/'ITEM_ARROWS.tsv')
    rows=[]
    with fitz.open(p) as doc:
        anchors=doc.resolve_names()
        tables=[]
        for n in ('aml:tl:acc:tab:correspondence','aml:el:acc:tab:four'):
            m=re.findall(r'^\\newlabel\{'+n+r'\}\{\{[^}]+\}\{(\d+)\}.*?\{(table\.\d+)\}\{\}\}$',aux.read_text(),re.M)
            assert len(m)==1
            page=int(m[0][0])+1
            assert page==anchors[m[0][1]]['page']+1
            tables.append(page)
        pages=set(int(r['page']) for r in arrows)
        assert len(pages)==2
        for n in sorted(pages|{678,694,244,576,*tables}):
            why='ordered implications' if n in pages else 'table width' if n in tables else 'proof-tree justifications' if n in (244,576) else 'reopened page number'
            pix=doc[n-1].get_pixmap(dpi=154)
            path=D/f'page-{n:04d}.png'
            pix.save(path)
            rows.append([n,h,digest(B/'view'/f'{n:04d}.png'),why,path.name,digest(path)])
    dump(D/'DETAILS.tsv','page pdf_sha256 image_sha256 reason detail detail_sha256',rows)
    print('Detail images:',[(r[0],r[3]) for r in rows])
def receipt():
    from stage_ps import check_reader
    g=check_reader('debug')
    ph=g['pdf_sha256']
    notes=read(L/'PAGE_RECORDS_debug.tsv')
    index=read(D.parent/'comparison/debug.tsv')
    old=Path('cp/records/superseded/ps-pairs')
    prev=read(old/'PAGE_RECORDS_debug.tsv')
    first={int(r['page']):r for r in read(D.parent/'views/debug/first.tsv')}
    other=D.parent/'views/debug/rebound.tsv'
    rebound={int(r['page']):r for r in read(other)} if other.is_file() else {}
    assert set(first).isdisjoint(rebound)
    new={**first,**rebound}
    if rebound:
        import ps_debug_delta
        ps_debug_delta.verify()
    assert len(index)==len(notes)==g['pages_reviewed']==g['pages']
    for n,(a,b) in enumerate(zip(notes,index,strict=True),1):
        assert n==int(a['page'])==int(b['page']) and a['pdf_sha256']==ph==b['new_pdf_sha256']
        assert a['image_sha256']==b['image_sha256']
        if b['comparison']=='identical at both sizes':
            assert n not in new and a['image_sha256']==prev[n-1]['image_sha256']
            assert b['prior_rgb108_sha256']==b['rgb108_sha256'] and a['observations']==prev[n-1]['observations'] and prev[n-1]['verdict']=='pass'
        else:
            assert new[n]==a
    assert set(new)>={678,694}
    for r in read(D/'DETAILS.tsv'):
        assert digest(D/r['detail'])==r['detail_sha256'] and r['pdf_sha256']==ph
        assert notes[int(r['page'])-1]['image_sha256']==r['image_sha256']
    branch='content/normal-modal-logic/tableaux/countermodels.tex'
    source=aux.parent/branch
    assert [r['sha256'] for r in read(D.parent/'toolchain/INPUT_BINDING_debug.tsv') if r['project_path_or_font']==branch]==[digest(source)]
    a=aux.read_text()
    assert a.count('fig:counter-Box}')>=1 and 'fig:counter-Diamond}' not in a
    assert 'OLP negation frame on folio' in aux.with_suffix('.log').read_text()
    prior=read(old/'records/structure/qed/debug/QED_BINDINGS.tsv')
    anchors={r['proof']:r for r in prior}
    reviewed=read(Q/'QED_REVIEW.tsv')
    flags=[r for r in read(Q/'QED.tsv') if r['decision']!='left-clear']
    marks=read(Q/'QED.tsv')
    bound={(r['physical_end'],r['page_marker']):r for r in read(Q/'QED_BINDINGS.tsv')}
    assert len(bound)==len(marks)
    assert all(float(r['fraction_from_left'])<.43 for r in marks)
    receipts=[]
    for r,q in zip(flags,reviewed,strict=True):
        n,k=int(r['page']),int(r['marker'])
        rec=bound[str(n),str(k)]
        assert (n,k)==(int(q['page']),int(q['marker'])) and q['verdict']=='pass'
        p=Q/'closeups'/f'page-{n:04d}-mark-{k:02d}.png'
        receipts.append(['debug',n,k,digest(p),ph,rec['proof'],r['decision'],q['observations']])
    dump(Q/'QED_DETAIL_MATCH.tsv','target page marker sha256 pdf_sha256 proof flag observations',receipts)
    trees=read(D.parent/'PROOFTREES_debug.tsv')
    assert len(trees)==readj(B/'SECOND_PARSE.json')['other_warnings']['Package prooftrees Warning']
    for t in trees:
        assert t['verdict']=='pass' and ph==t['pdf_sha256']
        assert notes[int(t['physical_page'])-1]['image_sha256']==t['image_sha256']
    links=readj(B/'LINK_EVIDENCE.json')
    workers=read(D/'LINK_WORKERS.tsv')
    assert [i for q in workers for i in range(int(q['first']),int(q['last'])+1)]==list(range(1,g['pages']+1))
    assert sum(int(q['link_rectangles']) for q in workers)==links['original_links']
    before=read(D/'BEFORE_INPUT.tsv') if (D/'BEFORE_INPUT.tsv').exists() else []
    if before:
        assert all(r['after_sha256']==digest(source) for r in before)
        console=(Path('psreaders/debug/console')).read_bytes()
        r=next(r for r in before if r['monitor']=='console')
        prefix=console[:int(r['prefix_bytes'])]
        assert hashlib.sha256(prefix).hexdigest()==r['prefix_sha256'] and branch.encode() not in prefix and branch.encode() in console
    print('Verified',ph)
    print('Actual fresh page observations',len(first),'from first linked review',len(rebound),'CP09 matches',len(notes)-len(new),'total',len(notes))
    print('QED',len(marks),'enlarged checks',len(receipts),'proof warnings',len(trees),'links',links['original_links'])
if __name__=='__main__':
    {'zoom':zoom,'receipt':receipt}[sys.argv[1]]()
