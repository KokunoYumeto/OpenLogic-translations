#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Check seven Classical Arabic ordinal and choice implications in the native and linked PDF.

Run from workspace root after the final title and link corrections.
python -B run/scripts/ac/arrow_check.py complete debug
Use --native-only for a preflight without writing evidence.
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
            assert len(item)==1 and '{{'+chr(0x660+n)+'}' in entries[0],entries
            result[key]=(chr(0x660+n),item[0])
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
            chars=sorted((x,y,('(' if idx==13 else ')') if 'Scheherazade'in s['font'] and idx in (12,13) and u in (40,41) else chr(u),bb[2],s['font']) for s in p.get_texttrace() for u,idx,(x,y),bb in s['chars'] if chr(u) in '١٢٣٤٥()⇐')
            for x,y,c,e,f in chars:
                if c!='⇐': continue
                sides=[[],[]]
                for X,Y,C,E,F in chars:
                    if C=='⇐' or abs(y-Y)>.25 or abs(X-x)>35:continue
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
                    painted=''.join(r[2] for r in reversed(side))
                    return (painted,side[1][4],side[1][5],','.join(str(q) for q in sorted({r[6] for r in side})),round(side[1][0],3),side[1][3])
                result.append((page+1,round(y,3),round(x,3),f,*clause(0),*clause(1)))
    result.sort()
    assert len(result)==len(PAIRS)==7,(pdf.name,result)
    rows=[]
    for (right,left),row in zip(PAIRS,result,strict=True):
        page,y,x,font,lp,ld,lg,lx,lc,lf,rp,rd,rg,rx,rc,rf=row
        correct=(lp=='('+targets[left][0]+')' and rp=='('+targets[right][0]+')' and ld==targets[left][1] and rd==targets[right][1])
        if strict: assert correct,(pdf.name,left,right,row)
        rows.append(dict(page=page,baseline_pt=y,arrow_x_pt=x,arrow_font=font,expected_left=left,expected_right=right,
            left_paint=lp,left_anchor=ld,left_page=lg,left_xrefs=lx,left_numeral_x_pt=lc,left_font=lf,
            right_paint=rp,right_anchor=rd,right_page=rg,right_xrefs=rx,right_numeral_x_pt=rc,right_font=rf,
            verdict='pass' if correct else 'fail'))
    return rows

def check(t,native_only=False):
    prefix='open-logic-'+t.replace('_','-')+'-ar-classical'
    p=Path(os.environ.get('BUILD_ROOT','acresolved'))/t/'locale/ar-classical'/(prefix+'.pdf')
    d=Path('run/releases/ar-classical/builds')/t
    aux=p.with_suffix('.aux')
    auxtxt=aux.read_text()
    log=p.with_suffix('.log')
    assert 'OL-CLASSICAL-RTL-MATH=native-mathdirection-TRT' in log.read_text()
    native=clicks(p,auxtxt)
    if native_only:
        print(t,'native',len(native),'pairs, 14 valid links')
        return
    linked=d/p.name
    gates=json.loads((d/'GATES.json').read_text())
    assert gates['source_pdf_sha256']==sha(p) and gates['pdf_sha256']==sha(linked)
    final=clicks(linked,auxtxt)
    for a,b in zip(native,final,strict=True):
        assert all(a[k]==b[k] for k in a if not k.endswith('xrefs')),(a,b)
    fields=dict(profile=t,pdf_sha256=sha(linked),source_pdf_sha256=sha(p),aux_sha256=sha(aux),log_sha256=sha(log))
    rows=[dict(**fields,**b,native_left_xrefs=a['left_xrefs'],native_right_xrefs=a['right_xrefs']) for a,b in zip(native,final)]
    tab(d/'ITEM_ARROWS.tsv',rows)
    print(t,'native and linked',len(final),'pairs, 14 valid links each on pages',sorted({r['page'] for r in rows}))
if __name__=='__main__':
    a=argparse.ArgumentParser(description=__doc__)
    a.add_argument('--native-only',action='store_true')
    a.add_argument('targets',nargs='+',choices=('complete','debug'))
    args=a.parse_args()
    for t in args.targets:check(t,args.native_only)
