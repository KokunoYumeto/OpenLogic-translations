# SPDX-License-Identifier: MIT
"""Compare the final Arabic renders with CP09's second printing.
Archive changed pages for review while native link certification runs.
No native preview can be accepted unless its final page and image agree.
"""
import csv,hashlib,sys,json,re,subprocess
from pathlib import Path
import fitz
sys.path.insert(0,'run/scripts/ar')
from st_binding import read,dump,sha,load
from pages import pdfpaths,ascii_udf
R=Path('run/records/ar')
L=Path('run/releases/ar')
CP=Path('cp/records/superseded')
A=CP/'ar-tables'
F=CP/'ar-fcenter/impact'
def attest(t):
    o=A/'builds'/t
    g=load(o/'GATES.json')
    assert g['automatic_gate'] and g['olp_links']
    assert g['pdf_sha256']==load(o/'OUTLINE.json')['final_sha256']
    views=read(A/f'PAGE_RECORDS_{t}.tsv')
    health=read(o/'PAGE_HEALTH.tsv')
    control=load(F/(t+'.json'))
    assert control['prior_sha256']==g['pdf_sha256']
    assert len(views)==len(health)==control['prior']['pages']==g['pages']
    findings=[]
    for n,(v,w) in enumerate(zip(views,health,strict=True),1):
        assert n==int(v['page'])==int(w['page']) and v['image_sha256']==w['image_sha256']
        assert v['pdf_sha256']==g['pdf_sha256'] and v['edition']=='ar' and v['observations']
        if v['verdict']!='pass':findings.append(n)
    assert set(findings)==set(control['prior']['flagged_pages']+control['conversion_pages'])
    print(t,len(views),'prior pages',len(findings),'earlier findings',flush=True)
    return views,health
def preview(t,early=False):
    views,health=attest(t)
    p,b,d=pdfpaths(t)
    if early:
        p=Path('ar_temp/proof1')/t/p.name
        m=re.search(r'^Output written on (\S+) \((\d+) pages, (\d+) bytes',p.with_suffix('.log').read_text(errors='replace'),re.M)
        assert m and p.name==m[1] and p.stat().st_size==int(m[3])
        g={'sha256':sha(p),'pages':int(m[2])}
    else:g=load(d/'NATIVE.json')
    assert sha(p)==g['sha256']
    dest=b/('early' if early else 'preview')
    (dest/'view').mkdir(exist_ok=True,parents=True)
    rows=[];diff=[];words=[];flags=[]
    with fitz.open(p) as doc:
        assert len(doc)==g['pages']
        for n,pg in enumerate(doc,1):
            count,hits=ascii_udf(pg)
            words.append([g['sha256'],n,count,len(hits),' '.join(hits)])
            if hits:
                flags.append(n);print(t,'native ASCII udf',n,hits,flush=True)
            a=pg.get_pixmap(dpi=72,alpha=False).tobytes('png')
            h=hashlib.sha256(a).hexdigest()
            same=n<=len(views) and h==views[n-1]['image_sha256'] and views[n-1]['verdict']=='pass'
            if not same:
                (dest/f'view/{n:04d}.png').write_bytes(a)
                diff.append(n)
            rows.append([n,g['sha256'],h,'match' if same else 'inspect'])
    assert sha(p)==g['sha256']
    phase='first' if early else 'native'
    dump(R/f'comparison/{t}-{phase}.tsv','page native_pdf_sha256 image_sha256 comparison',rows)
    dump(R/f'comparison/{t}-{phase}-words.tsv','native_pdf_sha256 page words ascii_udf flagged_words',words)
    (dest/'REVIEW.txt').write_text(' '.join(map(str,diff))+'\n')
    print(t,len(diff),'native previews require inspection',diff,flush=True)
    print(t,sum(r[2] for r in words),'words in native reader, ASCII udf flags on',flags,flush=True)
    assert not flags
def compare(t):
    import tree_views
    p,b,d=pdfpaths(t)
    g=load(d/'GATES.json')
    assert g['automatic_gate'] and g['olp_links']
    tree_views.index(t)
    native=read(R/f'comparison/{t}-native.tsv')
    prior=R/f'comparison/{t}-first.tsv'
    if prior.exists():
        first=read(prior);matches=[]
        for n,(r,q) in enumerate(zip(first,native,strict=True),1):
            assert int(r['page'])==int(q['page'])==n
            if r['comparison']=='inspect':
                assert r['image_sha256']==sha(b/f'early/view/{n:04d}.png')
            status='identical' if r['image_sha256']==q['image_sha256'] else 'inspect new image'
            matches.append([n,r['native_pdf_sha256'],q['native_pdf_sha256'],r['image_sha256'],q['image_sha256'],status])
        dump(R/f'comparison/{t}-first-to-native.tsv','page first_pdf_sha256 native_pdf_sha256 first_image_sha256 native_image_sha256 result',matches)
        changed=[r[0] for r in matches if r[-1]!='identical']
        print(t,'changed since first preview',changed)
        assert not changed,changed
    w=read(R/f'comparison/{t}-native-words.tsv')
    u=read(d/'ASCII_UDF.tsv')
    assert len(u)==g['pages'] and sum(int(r['words']) for r in u)==g['words_scanned'] and g['ascii_udf']==0
    for n,(r,q) in enumerate(zip(w,u,strict=True),1):
        assert r['native_pdf_sha256']==g['source_pdf_sha256'] and q['pdf_sha256']==g['pdf_sha256']
        assert n==int(r['page'])==int(q['page']) and r['words']==q['words'] and r['ascii_udf']==q['ascii_udf']=='0'
    other=[];review=[]
    for n,(v,q) in enumerate(zip(native,read(R/f'comparison/{t}.tsv'),strict=True),1):
        assert v['native_pdf_sha256']==g['source_pdf_sha256'] and v['image_sha256']==q['image_sha256']
        assert n==int(v['page'])==int(q['page']) and q['new_pdf_sha256']==g['pdf_sha256']
        if q['comparison']!='identical at both sizes':
            review.append(n)
            if v['comparison']!='inspect':other.append(n)
    print(t,'both-size images require inspection',len(review),'extra pages',other)
    (b/'preview/REVIEW_FINAL.txt').write_text(' '.join(map(str,review))+'\n')
def record(t):
    import tree_views,collect_views
    p,b,d=pdfpaths(t)
    g=load(d/'GATES.json')
    idx=read(R/f'comparison/{t}.tsv')
    need=[int(r['page']) for r in idx if r['comparison']!='identical at both sizes']
    notes=[v.split(maxsplit=1) for v in (b/'observations.txt').read_text().splitlines() if v.strip()]
    assert sorted(int(v[0]) for v in notes)==need
    remarks=[s for n,s in notes]
    for s in remarks:assert len(s)>15 and '\t' not in s
    remarks.extend(r['observations'] for r in read(R/'views'/t/'identical.tsv'))
    assert len(set(remarks))==len(remarks)==g['pages']
    with (b/'observations.txt').open() as sys.stdin:tree_views.review(t,'first')
    collect_views.collect(t)
    rows=read(L/f'PAGE_RECORDS_{t}.tsv')
    assert len(rows)==g['pages']
    old=read(A/f'PAGE_RECORDS_{t}.tsv')
    for n,(r,q) in enumerate(zip(rows,idx,strict=True),1):
        assert int(r['page'])==n and r['verdict']=='pass' and r['pdf_sha256']==g['pdf_sha256']
        if n not in need:
            assert old[n-1]['verdict']=='pass' and old[n-1]['observations']==r['observations']
            assert q['prior_rgb108_sha256']==q['rgb108_sha256'] and q['prior_image_sha256']==q['image_sha256']
    print(t,len(need),'fresh observations',len(rows)-len(need),'exactly identical reviews')
if __name__=='__main__':
    for t in sys.argv[2:]:
        {'attest':attest,'first':lambda v:preview(v,True),'preview':preview,'compare':compare,'record':record}[sys.argv[1]](t)
