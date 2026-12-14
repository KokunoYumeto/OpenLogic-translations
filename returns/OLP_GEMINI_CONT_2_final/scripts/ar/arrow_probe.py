#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Repeat the isolated two-section trials for linked proof implications.

python -B run/scripts/ar/arrow_probe.py --scratch ar_temp/fresh-arrows --output ar_temp/arrow-records
Use --report-on with an existing scratch root to collect a trial without rebuilding it.
"""
from name_probe import BASE,LOCALE,project,HOOK,HELPER
from arrow_check import *
import concurrent.futures, shutil, subprocess
D=Path(__file__).parent
STYLE='open-logic-page-layout.sty'
TRIALS=('ctrl','hbox','fixed','inner','babel','mach-ctrl','mach-babel','debug-ctrl','debug-babel')
METHOD={'ctrl':'control','hbox':'plain-hbox','fixed':'nested-hbox','inner':'nested-babel','babel':'babel'}
def prep(mode):
    # This reproduces both stages of the independent proof tree work.
    # Neither content section in this probe uses the other changed macros.
    original='-' not in mode
    style=(LOCALE/STYLE).read_bytes().split((D/'scope.tex').read_bytes())[0]
    style+=(D/('scope0.tex' if original else 'scope.tex')).read_bytes()
    helper=(LOCALE/HELPER).read_bytes().split((D/'arrows.lua').read_bytes())[0]
    helper+=(D/'hypothesis.lua').read_bytes() if original else b'\n-- SPDX-License-Identifier: MIT\n'
    if not mode.endswith('ctrl'):
        patch=(D/'arrows.lua').read_text()
        pattern=r'[[\babelsublr{]]..phrase..'
        substitutions={
            'hbox':r'[[\hbox dir TLT{]]..phrase..',
            'fixed':r'[[\leavevmode\hbox dir TLT{]]..phrase:gsub([=[\olref%b{}]=],[[\hbox dir TLT{%0}]])..',
            'inner':r'[[\leavevmode\hbox dir TLT{\textdir TLT ]]..phrase:gsub([=[\olref%b{}]=],[[\babelsublr{%0}]])..'}
        helper+=patch.replace(pattern,substitutions.get(mode,pattern)).encode()
    pre=(LOCALE/'open-logic-complete.tex').read_text().split(r'\begin{document}')[0]
    if mode.startswith('mach'):
        pre=(LOCALE/'open-logic-complete-machrek.tex').read_text().split(r'\input{open-logic-complete.tex}')[0]+pre
    if mode.startswith('debug'):
        pre=(LOCALE/'open-logic-debug.tex').read_text().split(r'\begin{document}')[0]+r'\input{open-logic-coverage.sty}'+'\n'
    body=r'\begin{document}'+'\n'+r'\setcounter{chapter}{69}'+'\n'
    for unit in [577,595]:
        body+=r'\olpcovload{OLP-%04d}{0}\clearpage'%unit+'\n'
    return {STYLE:style,HELPER:helper,'arrows.tex':(pre+body+r'\end{document}'+'\n').encode()}
def build(root,mode):
    src=project(root,mode)
    for f,data in prep(mode).items():(src/f).write_bytes(data)
    subprocess.run(['python','-B','run/scripts/revision.py',str(src)],check=True)
    command=r'''set -euo pipefail
source runtime/work/tex-env.sh
cd "$1"
mkdir tex-cache
cp -a "$TEXMFCACHE/luatex-cache" tex-cache/
export PYTHON=python TEXMFCACHE=tex-cache PYTHONDONTWRITEBYTECODE=1 max_print_line=10000
for i in 1 2;do
 lualatex -recorder -interaction=nonstopmode -halt-on-error -jobname=arrows "$2\input{arrows.tex}" > "../../arrows.console" 2>&1
done'''
    subprocess.run(['bash','-c',command,'probe',str(src),HOOK],check=True)
def compare(p,q):
    def glyphs(pg):
        return [(x,y,chr(u),s['font'],round(s['size'],4),bb[2]) for s in pg.get_texttrace() for u,idx,(x,y),bb in s['chars']]
    with fitz.open(p) as a,fitz.open(q) as b:
        assert len(a)==len(b)
        xs=[];ys=[];widths=[]
        for u,v in zip(a,b):
            old,new=glyphs(u),glyphs(v)
            assert Counter(g[2:5] for g in old)==Counter(g[2:5] for g in new)
            for left,right in zip(old,new,strict=True):
                assert left[3:5]==right[3:5]
                ys.append(abs(left[1]-right[1]))
            intervals=[]
            for group in [old,new]:
                spans=[]
                for j,g in enumerate(group):
                    if g and g[2]=='⇒':
                        run=group[j-3:j+5]
                        assert len(run)==8 and run[-1][2]=='.'
                        spans.append((min(a[0] for a in run),max(a[5] for a in run)))
                        for i in range(j-3,j+5):group[i]=None
                intervals.append(spans)
            for before,after in zip(*intervals,strict=True):
                widths.extend(abs(x-y) for x,y in zip(before,after))
            kept=[(l,r) for l,r in zip(old,new,strict=True) if l and r]
            for l,r in kept:
                assert l[2]==r[2]
                xs.append(abs(l[0]-r[0]))
        return len(a),max(ys),max(xs,default=0.),max(widths)
def report(root,out):
    cases=[];audit=[]
    for mode in TRIALS:
        profile='debug' if mode.startswith('debug') else 'complete_machrek' if mode.startswith('mach') else 'complete'
        prefix=mode.rsplit('-',1)[0]+'-' if '-' in mode else ''
        method=METHOD[mode[len(prefix):]]
        src=root/mode/'locale/ar'
        for f,data in prep(mode).items():assert data==(src/f).read_bytes(),(mode,f)
        p=src/'arrows.pdf';ctrl=root/(prefix+'ctrl')/'locale/ar/arrows.pdf'
        log=p.with_suffix('.log')
        assert log.read_text().count('OLP-ITEM-ARROW=')==(0 if method=='control' else 7)
        rows=clicks(p,p.with_suffix('.aux').read_text(),method=='babel')
        assert all((r['verdict']=='pass')==(method=='babel') for r in rows)
        name=profile+'-'+method+'.pdf'
        with fitz.open(p) as doc:pages=len(doc)
        dy=dx=interval=''
        if method=='babel':
            pages,dy,dx,interval=compare(ctrl,p)
            assert dy<.01 and dx<.02 and interval<.002,(mode,dy,dx)
        cases.append(dict(profile=profile,method=method,pdf=name,pages=pages,pdf_sha256=sha(p),log_sha256=sha(log),aux_sha256=sha(p.with_suffix('.aux')),
             driver_sha256=sha(src/'arrows.tex'),helper_sha256=sha(src/HELPER),layout_sha256=sha(src/STYLE),
             correct_arrow_pairs=sum(r['verdict']=='pass' for r in rows),max_baseline_shift_pt=dy,max_outside_text_x_shift_pt=dx,max_phrase_edge_shift_pt=interval))
        audit.extend(dict(pdf=name,pdf_sha256=sha(p),**r) for r in rows)
    out.mkdir(parents=True,exist_ok=True)
    for mode,case in zip(TRIALS,cases):
        shutil.copyfile(root/mode/'locale/ar/arrows.pdf',out/case['pdf'])
    tab(out/'PROBES.tsv',cases)
    tab(out/'CLICKS.tsv',audit)
    print('Retained',len(cases),'probes,',len(audit),'pair checks,',sum(r['verdict']=='pass' for r in audit),'correct pairs in selected method')
if __name__=='__main__':
    parser=argparse.ArgumentParser()
    group=parser.add_mutually_exclusive_group(required=True)
    group.add_argument('--scratch',type=Path)
    group.add_argument('--report-on',type=Path)
    parser.add_argument('--output',required=True,type=Path)
    args=parser.parse_args()
    if args.scratch:
        root=args.scratch.resolve()
        root.mkdir(parents=True,exist_ok=False)
        with concurrent.futures.ThreadPoolExecutor(3) as pool:
            list(pool.map(lambda mode:build(root,mode),TRIALS))
    report(args.scratch or args.report_on,args.output)
