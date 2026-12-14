# SPDX-License-Identifier: MIT
"""Compare the control, the aligned equation-reference fix, and the same fix
with the explicit math-tag patch enabled. Only the three affected units are
compiled. Two unresolved references to other units are expected in this test."""
from pathlib import Path
import argparse,concurrent.futures,fitz,hashlib,re,shutil,subprocess
from name_probe import BASE,HELPER,HOOK,glyphs,project,sha,table
from eh_rtl import inspect
from st_tag_fix import repair
DEST=BASE/'run/records/superseded/ar-align-refs'
MODES=('ctrl','fixed','both')
STYLE='open-logic-page-layout.sty'
PATCH=BASE/'run/scripts/ar/olref_scope.lua'
BODY=r'''\begin{document}
\setcounter{chapter}{35}
\olpcovload{OLP-0296}{0}
\clearpage
\setcounter{chapter}{37}
\setcounter{equation}{4}
\olpcovload{OLP-0319}{0}
\olpcovload{OLP-0320}{0}
\end{document}
'''
def build(root,mode):
    src=project(root,mode)
    marker='end, "olp-table-dots")'
    test=(src/HELPER).read_text().split(marker)[0]+marker+'\n'
    assert hashlib.sha256(test.encode()).hexdigest()=='6d35e2fd51d7bf4632c64f49e3f7a25f0cf420e2f6b94539f005b557ed6dba09'
    (src/HELPER).write_text(test+('' if mode=='ctrl' else PATCH.read_text()))
    if mode=='both':repair(src/STYLE)
    subprocess.run(['python','-B','run/scripts/revision.py',str(src)],check=True)
    pre=(src/'open-logic-complete.tex').read_text().split(r'\begin{document}')[0]
    (src/'refs.tex').write_text(pre+BODY)
    command=r'''set -euo pipefail
source runtime/work/tex-env.sh
cd "$1"
mkdir tex-cache
cp -a "$TEXMFCACHE/luatex-cache" tex-cache/
export PYTHON=python TEXMFCACHE=tex-cache PYTHONDONTWRITEBYTECODE=1 max_print_line=10000
for pass in 1 2; do
 lualatex -recorder -interaction=nonstopmode -halt-on-error -jobname=refs "$2\input{refs.tex}" > "../../refs.console" 2>&1
done'''
    subprocess.run(['bash','-c',command,'probe',str(src),HOOK],check=True)
def report(root,dest):
    dest.mkdir(parents=True,exist_ok=True)
    src=[root/m/'locale/ar' for m in MODES]
    c,f,b=src
    assert (c/HELPER).read_bytes()+PATCH.read_bytes()==(f/HELPER).read_bytes()==(b/HELPER).read_bytes()
    assert sha(c/STYLE)==sha(f/STYLE)!=sha(b/STYLE)
    assert len(set(sha(s/'refs.tex') for s in src))==1
    files=[]
    for m,s in zip(MODES,src):
        log=(s/'refs.log').read_text()
        assert 'Missing character:' not in log and 'Overfull ' not in log
        assert set(re.findall(r"Reference `([^']+)' on page [0-9]+ undefined",log))=={'inc:inp:1in:thm:first-incompleteness','inc:inp:prc:sec'}
        hits=re.findall('OLP-ALIGN-REFERENCE-SCOPE=(\\d+)',log)
        assert (not hits if m=='ctrl' else hits[-1]=='29')
        name='refs-'+m+'.pdf'
        shutil.copyfile(s/'refs.pdf',dest/name)
        files.append([m,sha(s/HELPER),sha(s/STYLE),sha(s/'refs.tex'),sha(s/'refs.log'),name,sha(dest/name)])
    summary=[]
    refs=[]
    with fitz.open(c/'refs.pdf') as ctrl, fitz.open(f/'refs.pdf') as fixed, fitz.open(b/'refs.pdf') as both:
        assert len(ctrl)==len(fixed)==len(both)==5
        for i,(p,q,r) in enumerate(zip(ctrl,fixed,both),1):
            assert q.get_texttrace()==r.get_texttrace() and q.get_links()==r.get_links()
            qpix,rpix=q.get_pixmap().samples,r.get_pixmap().samples
            assert qpix==rpix
            x,y=glyphs(p),glyphs(q)
            assert [v[:3] for v in x]==[v[:3] for v in y]
            moves=[(u,v) for u,v in zip(x,y) if u!=v]
            assert all(u[1] in (40,41) and u[4]==v[4] for u,v in moves)
            before,after=inspect(p),inspect(q)
            assert [v[:5] for v in before]==[v[:5] for v in after]
            delta=0
            for u,v in zip(before,after):
                assert v[-2:]==['(',')']
                if u!=v:
                    assert u[-2:]==[')','(']
                    refs.append(u+v[-2:])
                    delta+=1
            assert len(moves)==delta*2
            l,m=p.get_links(),q.get_links()
            assert len(l)==len(m)
            assert all({k:v for k,v in a.items() if k!='from'}=={k:v for k,v in b.items() if k!='from'} for a,b in zip(l,m))
            changes=[max(abs(u-v) for u,v in zip(a['from'],b['from'])) for a,b in zip(l,m)]
            assert max(changes,default=0)<2.22
            assert all(a['from'].x0==b['from'].x0 and a['from'].x1==b['from'].x1 for a,b in zip(l,m))
            for _,y,x0,x1,*_ in after:
                assert any(link['from'].contains(fitz.Point((x0+x1)/2,y)) for link in m)
            summary.append([i,len(x),len(moves),delta,len(l),sum(v>0 for v in changes),round(max(changes,default=0),5),hashlib.sha256(qpix).hexdigest()])
    assert len(refs)==29
    table(dest/'PROBES.tsv','mode lua_sha256 style_sha256 driver_sha256 log_sha256 pdf pdf_sha256',files)
    table(dest/'PAGINATION.tsv','probe_page glyphs parentheses_moved pairs_fixed links changed_rectangles max_edge_change_pt fixed_and_combined_rgb_sha256',summary)
    table(dest/'REFERENCES.tsv','probe_page baseline_pt left_x_pt right_x_pt equation old_left old_right new_left new_right',refs)
    print('Corrected',len(refs),'pairs, unchanged destinations for',sum(r[4] for r in summary),'links')
if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--scratch',type=Path,default=Path('ar_temp/eh_refs_check'))
    ap.add_argument('--report-on',type=Path)
    ap.add_argument('--output',type=Path,default=DEST)
    a=ap.parse_args()
    if a.report_on:report(a.report_on,a.output)
    else:
        root=a.scratch.resolve()
        assert root.is_relative_to(BASE/'ar_temp')
        root.mkdir(parents=True,exist_ok=False)
        with concurrent.futures.ThreadPoolExecutor(2) as pool:
            list(pool.map(lambda m:build(root,m),MODES))
        report(root,a.output)
