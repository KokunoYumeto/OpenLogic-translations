#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Check the seven Pashto ordinal and choice implications against both glyph and destination coordinates.

Run from workspace root after linking and rendering with the two reader manifests.
python -B run/scripts/ps/arrow_check.py complete debug
Use --probe with a fresh scratch root to repeat the isolated tests. Use --report-on to collect already built test PDFs.
"""
import argparse, csv, hashlib, json, os, re
from pathlib import Path
from collections import Counter
import fitz

SECTIONS = [('sth:ord-arithmetic:using-addition:', ('ord:notinomega','ord:omegaplus','ord:oneplus','ord:plusone','ord:infinite')), ('sth:choice:hartogs:', ('equivwo','equivcompare'))]
PAIRS = [(a,b) for sec,ids in SECTIONS for a,b in zip(ids,ids[1:]+ids[:1])]
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def tab(p,rows):
    assert rows
    with p.open('w',encoding='utf-8',newline='') as h:
        w=csv.DictWriter(h,fieldnames=rows[0].keys(),delimiter='\t',lineterminator='\n')
        w.writeheader()
        w.writerows(rows)

def destinations(s):
    result={}
    for prefix,ids in SECTIONS:
        for n,key in enumerate(ids,1):
            entries=[l for l in s.splitlines() if l.startswith(r'\newlabel{'+prefix+key+'}')]
            assert len(entries)==1,(key,entries)
            item=re.findall(r'\{(Item\.\d+)\}',entries[0])
            assert len(item)==1 and '{{'+str(n)+'}' in entries[0],entries
            result[key]=(str(n),item[0])
    assert len({a[1] for a in result.values()})==7
    return result

def clicks(pdf,auxtext,strict=True):
    targets=destinations(auxtext)
    refs={k for _,k in targets.values()}
    result=[]
    with fitz.open(pdf) as doc:
        names=doc.resolve_names()
        assert refs.issubset(names)
        pages=sorted({names[k]['page']+delta for k in refs for delta in range(4) if 0<=names[k]['page']+delta<len(doc)})
        for page in pages:
            p=doc[page]
            links=p.get_links()
            if not any(l.get('nameddest') in refs for l in links):continue
            chars=sorted((x,y,chr(u),bb[2],s['font']) for s in p.get_texttrace() for u,idx,(x,y),bb in s['chars'] if chr(u) in '12345()⇒')
            for x,y,c,e,f in chars:
                if c!='⇒': continue
                sides=[[],[]]
                for X,Y,C,E,F in chars:
                    if C=='⇒' or abs(y-Y)>.25 or abs(X-x)>35:continue
                    hit=[l for l in links if (X+E)/2>=l['from'].x0 and (X+E)/2<=l['from'].x1 and l['from'].y0<=Y-2<=l['from'].y1]
                    if not any(l.get('nameddest') in refs for l in hit):continue
                    assert len(hit)==1, (page+1,x,y,C,hit)
                    a=hit[0]
                    dest=names[a['nameddest']]
                    assert (a['page']==dest['page'] and 0<=a['page']<len(doc) and
                            tuple(a['to'])==tuple(dest['to']) and fitz.Point(*dest['to']) in doc[a['page']].rect)
                    sides[int(X>x)].append((X,E,C,F,a['nameddest'],a['page']+1,int(a['xref'])))
                if not any(sides):continue
                assert all(len(v)==3 and len({g[4] for g in v})==1 for v in sides),(page+1,y,sides)
                assert sides[0][-1][1]<x<e<sides[1][0][0]
                assert not any(a['from'].contains(fitz.Point((x+e)/2,y-2)) for a in links)
                def clause(which):
                    side=sides[which]
                    painted=''.join(r[2] for r in side)
                    return (painted,side[1][4],side[1][5],','.join(str(q) for q in sorted({r[6] for r in side})),round(side[1][0],3),side[1][3])
                result.append((page+1,round(y,3),round(x,3),f,*clause(0),*clause(1)))
    result.sort()
    assert len(result)==len(PAIRS)==7,(pdf.name,result)
    rows=[]
    for (left,right),row in zip(PAIRS,result,strict=True):
        page,y,x,font,lp,ld,lg,lx,lc,lf,rp,rd,rg,rx,rc,rf=row
        correct=(lp=='('+targets[left][0]+')' and rp=='('+targets[right][0]+')' and ld==targets[left][1] and rd==targets[right][1])
        if strict: assert correct,(pdf.name,left,right,row)
        rows.append(dict(page=page,baseline_pt=y,arrow_x_pt=x,arrow_font=font,expected_left=left,expected_right=right,
            left_paint=lp,left_anchor=ld,left_page=lg,left_xrefs=lx,left_numeral_x_pt=lc,left_font=lf,
            right_paint=rp,right_anchor=rd,right_page=rg,right_xrefs=rx,right_numeral_x_pt=rc,right_font=rf,
            verdict='pass' if correct else 'fail'))
    return rows

import subprocess,concurrent.futures,shutil
PATCH=Path(__file__).with_name('linked-ps.tex')
def check(t,root):
    src=root/t/'locale/ps'
    p=src/('open-logic-'+t+'-ps.pdf')
    d=Path('run/releases/ps/builds')/t
    aux=p.with_suffix('.aux')
    log=p.with_suffix('.log')
    driver=src/('open-logic-'+t+'.tex')
    assert driver.read_text().count(PATCH.read_text()+r'\begin{document}')==1
    assert log.read_text().count('OLP-PS-ITEM-ARROW')==7
    g=json.loads((d/'GATES.json').read_text())
    assert g['automatic_gate'] and g['olp_links']
    assert g['original_log_sha256']==sha(log) and g['pdf_sha256']==sha(p)==sha(d/p.name)
    assert g['xdv_sha256']==sha(p.with_suffix('.xdv'))
    rows=clicks(d/p.name,aux.read_text())
    binding=dict(profile=t,pdf_sha256=g['pdf_sha256'],xdv_sha256=g['xdv_sha256'],aux_sha256=sha(aux),log_sha256=sha(log),driver_sha256=sha(driver))
    tab(d/'ITEM_ARROWS.tsv',[dict(**binding,**q) for q in rows])
    print(t,'Seven linked implications passed with both parentheses and all fourteen destinations on pages',sorted({q['page'] for q in rows}))
def build(case):
    root,base,t,mode=case
    dst=base/(t+'-'+mode)
    src=dst/'locale/ps'
    prior=root/t/'locale/ps'
    src.mkdir(parents=True,exist_ok=False)
    for item in Path('trees/en').glob('*'):
        if item.name!='locale':(dst/item.name).symlink_to(item.resolve())
    for glob in ('content','fonts','include','photocredits','tools','open-logic-*.sty','open-logic-*.tex','gitHeadInfo.gin'):
        for q in prior.glob(glob):
            if q.is_dir():shutil.copytree(q,src/q.name)
            else:shutil.copyfile(q,src/q.name)
    name='open-logic-'+t+'.tex'
    pre=(src/name).read_text().split(r'\begin{document}')[0]
    patch=PATCH.read_text()
    if pre.endswith(patch):pre=pre[:-len(patch)]
    if mode=='driver':pre+=patch
    elif mode=='babel':
        f=src/'open-logic-page-layout.sty'
        f.write_bytes(f.read_bytes()+PATCH.read_bytes())
    if t=='debug':pre+=r'\input{open-logic-coverage.sty}'+'\n'
    body=r'\begin{document}'+'\n'+r'\setcounter{chapter}{69}'+'\n'
    for u in [577,595]:body+=r'\olpcovload{OLP-%04d}{0}\clearpage'%u+'\n'
    (src/'arrows.tex').write_text(pre+body+r'\end{document}'+'\n')
    cmd=r'''set -euo pipefail
source runtime/work/tex-env.sh
export PYTHON=python max_print_line=10000
cd "$1"
for i in 1 2; do
 xelatex -interaction=nonstopmode -halt-on-error arrows.tex >../../console 2>&1
done'''
    subprocess.run(['bash','-c',cmd,'probe',str(src)],check=True)
def report(base,out):
    out.mkdir(exist_ok=True,parents=True)
    cases=[];allrows=[];pages=[]
    for t in ['complete','debug']:
        files={m:base/(t+'-'+m)/'locale/ps/arrows.pdf' for m in ['ctrl','babel','driver']}
        for m,p in files.items():
            aux=p.with_suffix('.aux')
            log=p.with_suffix('.log')
            f=p.with_suffix('.tex')
            name=t+'-'+m+'.pdf'
            style=p.with_name('open-logic-page-layout.sty')
            assert f.read_text().count(PATCH.read_text())==(1 if m=='driver'else 0)
            assert style.read_text().count(PATCH.read_text())==(1 if m=='babel'else 0)
            assert log.read_text().count('OLP-PS-ITEM-ARROW')==(0 if m=='ctrl'else 7)
            rows=clicks(p,aux.read_text(),m!='ctrl')
            assert all((q['verdict']=='pass')==(m!='ctrl') for q in rows)
            h=sha(p)
            with fitz.open(p)as doc:count=len(doc)
            shutil.copyfile(p,out/name)
            cases.append(dict(target=t,mode=m,pdf=name,pdf_sha256=h,pages=count,driver_sha256=sha(f),style_sha256=sha(style),aux_sha256=sha(aux),log_sha256=sha(log),pairs_correct=sum(q['verdict']=='pass' for q in rows)))
            allrows.extend(dict(pdf=name,pdf_sha256=h,**q)for q in rows)
        with fitz.open(files['ctrl'])as a,fitz.open(files['babel'])as b,fitz.open(files['driver'])as c:
            for n,(u,v,w) in enumerate(zip(a,b,c,strict=True),1):
                def glyphs(pg):
                    return [(r[0],r[2][1],s['font'],round(s['size'],3))for s in pg.get_texttrace()for r in s['chars']]
                def inventory(chars):return Counter((x[0],x[2],x[3]) for x in chars)
                x,y=glyphs(u),glyphs(w)
                assert inventory(x)==inventory(y)
                baseline=max(abs(g[1]-j[1])for g,j in zip(x,y,strict=True))
                assert baseline<.002
                def render(pg):return hashlib.sha256(pg.get_pixmap(dpi=108).samples).hexdigest()
                assert render(w)==render(v)
                pages.append(dict(target=t,page=n,glyphs=len(x),max_baseline_shift_pt=baseline,control_rgb108=render(u),style_rgb108=render(v),driver_rgb108=render(w)))
    tab(out/'PROBES.tsv',cases)
    tab(out/'CLICKS.tsv',allrows)
    tab(out/'PAGINATION.tsv',pages)
    print('Checked six probes and',len(allrows),'linked pairs')
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--root',type=Path,default=Path('psreaders'))
    source=p.add_mutually_exclusive_group()
    source.add_argument('--probe',type=Path)
    source.add_argument('--report-on',type=Path)
    p.add_argument('--output',type=Path,default=Path('run/records/superseded/ps-arrows'))
    p.add_argument('targets',nargs='*')
    args=p.parse_args()
    if args.probe or args.report_on:
        assert not args.targets
        if args.probe:
            args.probe.mkdir(parents=True,exist_ok=False)
            with concurrent.futures.ThreadPoolExecutor(3)as pool:
                list(pool.map(build,[(args.root,args.probe,t,m)for t in ['complete','debug']for m in ['ctrl','babel','driver']]))
        report(args.probe or args.report_on,args.output)
    for t in args.targets:
        assert t in ['complete','debug']
        check(t,args.root)
    if not args.targets and not(args.probe or args.report_on):p.error('Choose complete or debug, or specify a probe.')
