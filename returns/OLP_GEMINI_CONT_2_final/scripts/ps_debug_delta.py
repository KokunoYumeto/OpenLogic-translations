# SPDX-License-Identifier: MIT
"""Bind the first linked reading to the proof-clearance revision.

Run carry only after ps_debug_review.py index on the revised linked
reader. An earlier record is retained only on the same PDF page number
with both the 72 dpi image and the 108 dpi RGB bytes identical.
Keep CP09 comparisons intact. Report every reopened leaf for inspection.
"""
import sys,json,csv,collections
from pathlib import Path
import fitz
sys.path.insert(0,'run/scripts/ps')
from st_binding import read,dump,digest
job=sys.argv[2] if len(sys.argv)>2 else 'debug'
assert job in ('complete','debug')
R=Path('run/records/ps')
D=R/job
V=R/'views'/job
L=Path('run/releases/ps')
B=L/'builds'/job
A=R.parent/'superseded/ps-first'
fields='edition pdf pdf_sha256 page image_sha256 observations verdict'

def linked(root):
    b=root/'builds'/job
    g=json.loads((b/'GATES.json').read_text())
    assert g['automatic_gate'] and g['olp_links']
    assert digest(b/g['pdf'])==g['pdf_sha256']
    health=read(b/'PAGE_HEALTH.tsv')
    assert len(health)==g['pages']
    return b,g,health

def carry():
    b,g,h=linked(L)
    a,o,t=linked(A)
    notes=read(A/f'PAGE_RECORDS_{job}.tsv')
    c=read(R/'comparison'/f'{job}.tsv')
    inherited={int(r['page']):r for r in read(V/'identical.tsv')}
    assert len(notes)==len(t)
    changes=[];paired=[];reused=[];different=[]
    for n,(fresh,cp) in enumerate(zip(h,c,strict=True),1):
        assert n==int(fresh['page'])==int(cp['page'])
        assert fresh['image_sha256']==cp['image_sha256']==digest(b/'view'/f'{n:04d}.png')
        assert cp['new_pdf_sha256']==g['pdf_sha256'] and cp['rgb108_sha256']==fresh['plain_rgb108_sha256']
        assert (n in inherited)==(cp['comparison']=='identical at both sizes')
        prev_hash=prev_rgb=prev_verdict=''
        identical=False
        if n<=len(t):
            old=t[n-1]
            v=notes[n-1]
            assert n==int(old['page'])==int(v['page']) and o['pdf_sha256']==v['pdf_sha256']
            prev_hash=old['image_sha256']
            prev_rgb=old['plain_rgb108_sha256']
            prev_verdict=v['verdict']
            assert prev_hash==v['image_sha256']==digest(a/'view'/f'{n:04d}.png')
            identical=(prev_hash,prev_rgb)==(fresh['image_sha256'],fresh['plain_rgb108_sha256'])
        if not identical:different.append(n)
        if n in inherited:
            assert identical and prev_verdict=='pass',(n,prev_verdict)
            reason='CP09 and first linked review match'
        elif identical and prev_verdict=='pass':
            reason='first linked review matches'
            reused.append(['ps',g['pdf'],g['pdf_sha256'],n,prev_hash,v['observations'],'pass'])
        else:
            reason='inspect revised linked page'
            changes.append(n)
        paired.append([job,n,o['pdf_sha256'],g['pdf_sha256'],prev_hash,fresh['image_sha256'],prev_rgb,fresh['plain_rgb108_sha256'],prev_verdict,reason])
    assert len(inherited)+len(reused)+len(changes)==len(h)
    dump(D/'DRAFT_IDENTITY.tsv','target page draft_pdf_sha256 pdf_sha256 draft_image_sha256 image_sha256 draft_rgb108_sha256 rgb108_sha256 draft_verdict review',paired)
    dump(V/'rebound.tsv',fields,reused)
    print(job,'draft-to-current image differences',different)
    print(job,len(inherited),'CP09 matches',len(reused),'first linked observations retained. Inspect',changes)

def verify():
    notes=read(L/f'PAGE_RECORDS_{job}.tsv')
    old=read(A/f'PAGE_RECORDS_{job}.tsv')
    fresh={int(r['page']):r for r in read(V/'first.tsv')}
    results=collections.Counter()
    for n,(i,v) in enumerate(zip(read(D/'DRAFT_IDENTITY.tsv'),notes,strict=True),1):
        assert n==int(v['page'])==int(i['page'])
        assert v['pdf_sha256']==i['pdf_sha256'] and v['image_sha256']==i['image_sha256'] and v['verdict']=='pass'
        reason=i['review']
        results[reason]+=1
        if reason=='inspect revised linked page':
            assert fresh[n]==v and (len(old)<n or old[n-1]['observations']!=v['observations'])
        else:
            assert i['draft_verdict']==old[n-1]['verdict']=='pass'
            assert i['draft_image_sha256']==i['image_sha256']==old[n-1]['image_sha256']
            assert i['draft_rgb108_sha256']==i['rgb108_sha256']
            assert old[n-1]['observations']==v['observations'] and n not in fresh
    assert len(fresh)==results['inspect revised linked page']
    print(job,'verified',dict(results))

def qed():
    """Carry observations only on identical full pages, enlarged crops and proof identifiers."""
    assert job=='debug'
    q=Path('records/structure/qed/debug')
    orig=A/q
    cur=R/'structure/qed/debug'
    for name in ['QED_BINDINGS.tsv','QED.tsv']:
        for a,b in zip(read(orig/name),read(cur/name),strict=True):
            assert all(a[k]==b[k] for k in a if k!='sha256')
    old=[r for r in read(orig/'QED.tsv') if r['decision']!='left-clear']
    new=read(D/'DRAFT_IDENTITY.tsv')
    seen=read(orig/'QED_REVIEW.tsv')
    for r,obs in zip(old,seen,strict=True):
        n=int(r['page'])
        m=int(r['marker'])
        assert (r['page'],r['marker'])==(obs['page'],obs['marker']) and obs['verdict']=='pass'
        i=new[n-1]
        assert int(i['page'])==n and i['draft_image_sha256']==i['image_sha256'] and i['draft_rgb108_sha256']==i['rgb108_sha256']
        name=f'closeups/page-{n:04d}-mark-{m:02d}.png'
        assert digest(orig/name)==digest(cur/name)
    dump(cur/'QED_REVIEW.tsv','page marker observations verdict',[r.values() for r in seen])
    print(len(seen),'identical magnified marks at identical positions on reviewed pages')

def draft():
    assert job=='debug'
    b,g,health=linked(L)
    obs={
        575:'Table 54.2 has the top truth and falsity signs against the upper rule and the lower two diamond tips at the middle rule.',
        579:'In the top five-row grid several conclusion descenders reach the separators, notably in the first three rows and at the foot of the last row.',
        582:'Table 54.5 has both upper modal premises touching the top edge and the two lower premise diamonds touching their row rule.'}
    clips={575:(211,62,393,167),579:(171,60,440,213),582:(175,60,438,169)}
    with fitz.open(b/g['pdf']) as doc:
        rows=[]
        for n,box in clips.items():
            p=D/f'table-{n:04d}.png'
            doc[n-1].get_pixmap(dpi=380,clip=box).save(p)
            assert digest(p)==digest(Path('psreaders/debug')/f'crop{n}.png')
            rows.append([n,g['pdf_sha256'],health[n-1]['image_sha256'],p.name,digest(p),obs[n],'finding'])
    dump(D/'DRAFT_TABLES.tsv','page pdf_sha256 image_sha256 crop crop_sha256 observations verdict',rows)
    inherited=read(V/'identical.tsv')
    revised=[]
    for row in inherited:
        n=int(row['page'])
        if n in obs:
            row['observations']=obs[n]
            row['verdict']='finding'
            revised.append(n)
    assert set(revised)==set(obs)
    dump(V/'identical.tsv',fields,[r.values() for r in inherited])
    import collect_views
    collect_views.collect('debug')
    print('Reopened three CP09 page reviews on enlarged inspection of their table borders.')

if __name__=='__main__':
    {'carry':carry,'verify':verify,'draft':draft,'qed':qed}[sys.argv[1]]()
