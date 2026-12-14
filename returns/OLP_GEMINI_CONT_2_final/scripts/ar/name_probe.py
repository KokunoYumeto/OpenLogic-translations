# SPDX-License-Identifier: MIT
"""Measure the Modern Standard Arabic Latin-name fix on two isolated LuaLaTeX inputs.

At the workspace root, run python -B run/scripts/ar/name_probe.py. Use a new
--scratch directory for each clean repeat. The --report-on option reads a
prior isolated build without modifying it. Probe PDFs and numeric receipts are exported. These are typesetting tests, not book builds or visual reviews.
"""
from pathlib import Path
import argparse, concurrent.futures, csv, fitz, hashlib, json, os, re, shutil, subprocess

BASE = Path.cwd()
LOCALE = BASE/'work/locale/ar'
PATCH = BASE/'run/scripts/ar/name_scope.lua'
DEST = BASE/'run/records/superseded/ar-names'
HELPER = 'open-logic-latin-name-direction.lua'
TESTS = {
    'trial': (2, r'''\pagestyle{headings}
\tableofcontents*
\clearpage
\setcounter{page}{436}
\setcounter{chapter}{44}
\setcounter{part}{9}
\olpcovload{OLP-0383}{0}'''),
    'biotest': (1, r'''\setcounter{chapter}{86}
\setcounter{section}{4}
\olpcovload{OLP-0627}{0}''')
}
NAMES = ('Łukasiewicz','RózsaPolitzer','EötvösLorándUniversity')
HOOK = r'\AddToHook{begindocument/before}[olp-credit-field-loader]{\input{\olpath/locale/\ollangid/open-logic-credit-field-direction.sty}}'
def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
def table(p,columns,rows):
    with p.open('w',newline='',encoding='utf-8') as f:
        writer=csv.writer(f,delimiter='\t',lineterminator='\n')
        writer.writerow(columns.split())
        writer.writerows(rows)
def project(root,mode):
    target=root/mode
    src=target/'locale/ar'
    src.mkdir(parents=True)
    for d in (BASE/'trees/en').glob('*'):
        if d.name!='locale':
            (target/d.name).symlink_to(d)
    for item in ('content','fonts','include','photocredits','tools','COVERAGE.json','latexmkrc',
                 'open-logic-*.tex','open-logic-*.sty','open-logic-*.lua'):
        for d in LOCALE.glob(item):
            if d.is_dir():
                shutil.copytree(d,src/d.name)
            else:
                shutil.copy2(d,src/d.name)
    # Restore the page-layout file used for these trials.
    sty='open-logic-page-layout.sty'
    if sha(src/sty)!='10d86a851535392e1944a5369eeee298d70c10da2a24267a15969067c08f0a7f':
        shutil.copy2(BASE/'baseline/ar'/sty,src/sty)
    assert sha(src/sty)=='10d86a851535392e1944a5369eeee298d70c10da2a24267a15969067c08f0a7f'
    return src

def prepare(root,mode):
    src=project(root,mode)
    initial=(src/HELPER).read_text().split('-- Keep each Łukasiewicz name together.')[0].rstrip()+'\n'
    (src/HELPER).write_text(initial)
    assert sha(src/HELPER)=='a989fc21b3c7191305c3cf1415da3463c41df9913133dae4d625ca51da6f02a7'
    if mode=='fixed':
        (src/HELPER).write_text(initial+'\n'+PATCH.read_text())
    subprocess.run(['python','-B','run/scripts/revision.py',str(src)],check=True)
    pre=(src/'open-logic-complete.tex').read_text().split(r'\begin{document}')[0]
    for job,(_,body) in TESTS.items():
        (src/(job+'.tex')).write_text(pre+'\\begin{document}\n'+body+'\n\\end{document}\n')
    command=r'''set -euo pipefail
source runtime/work/tex-env.sh
cd "$1"
mkdir tex-cache
cp -a "$TEXMFCACHE/luatex-cache" tex-cache/
export PYTHON=python TEXMFCACHE=tex-cache PYTHONDONTWRITEBYTECODE=1 max_print_line=10000
for job in trial trial biotest; do
 lualatex -recorder -interaction=nonstopmode -halt-on-error -jobname="$job" "$2\input{$job.tex}" > "../../$job.console" 2>&1
done'''
    subprocess.run(['bash','-c',command,'probe',str(src),HOOK],check=True)

def glyphs(page):
    return [(s['font'],v[0],v[1],v[2][0],v[2][1]) for s in page.get_texttrace() for v in s['chars']]
def differences(a,b):
    assert [r[:3] for r in a]==[r[:3] for r in b]
    text=''.join(chr(r[1]) for r in a)
    found=[]
    inside=set()
    for match in re.finditer('|'.join(NAMES),text):
        i,j=match.span()
        inside.update(range(i,j))
        xs=[r[3] for r in a[i:j]]
        ys=[r[3] for r in b[i:j]]
        assert xs!=sorted(xs) and ys==sorted(set(ys))
        compact=lambda values:','.join(f'{v:.4f}' for v in values)
        found.append([match[0],i,round(a[i][4],4),compact(xs),compact(ys)])
    other=max(abs(x[3]-y[3]) for i,(x,y) in enumerate(zip(a,b)) if i not in inside)
    vertical=max(abs(x[4]-y[4]) for x,y in zip(a,b))
    assert other<.01 and vertical==0
    return found,other,vertical
def report(root,dest):
    dest.mkdir(parents=True,exist_ok=True)
    C,F=[root/k/'locale/ar' for k in ('ctrl','fixed')]
    assert (F/HELPER).read_bytes()==(C/HELPER).read_bytes()+b'\n'+PATCH.read_bytes()
    details=[]
    pages=[]
    files=[]
    for job,(passes,body) in TESTS.items():
        for mode,src in (('control',C),('scoped',F)):
            log=(src/(job+'.log')).read_text()
            assert 'Missing character:' not in log and 'Overfull ' not in log
            events=re.findall(r'OLP-LUKASIEWICZ-SCOPE=(\d+)',log)
            refs=re.findall(r'OLP-PETER-NAME-SCOPE=(\d+)',log)
            assert (int(events[-1]) if events else 0)==(25 if mode=='scoped' and job=='trial' else 0)
            assert refs==(['1','2'] if mode=='scoped' and job=='biotest' else [])
            shutil.copyfile(src/(job+'.pdf'),dest/(job+'-'+mode+'.pdf'))
            files.append([job,mode,passes,sha(src/HELPER),sha(src/(job+'.tex')),sha(src/(job+'.log')),sha(src/(job+'.pdf'))])
        assert (C/(job+'.tex')).read_bytes()==(F/(job+'.tex')).read_bytes()
        with fitz.open(C/(job+'.pdf')) as control, fitz.open(F/(job+'.pdf')) as fixed:
            assert len(control)==len(fixed)==(23 if job=='trial' else 1)
            assert control.get_toc()==fixed.get_toc()
            if job=='trial':
                assert sum('Łukasiewicz' in x[1] for x in fixed.get_toc())==2
            for page,(p,q) in enumerate(zip(control,fixed),1):
                a,b=glyphs(p),glyphs(q)
                matches,h,v=differences(a,b)
                pages.append([job,page,len(a),len(b),len(matches),f'{h:.6f}',f'{v:.6f}'])
                details.extend([[job,page,*row] for row in matches])
    assert [sum(r[2]==s for r in details) for s in NAMES]==[28,1,1]
    table(dest/'PROBES.tsv','probe mode passes lua_sha256 driver_sha256 log_sha256 pdf_sha256',files)
    table(dest/'PAGINATION.tsv','probe page glyphs_control glyphs_scoped names max_dx_other_pt max_dy_all_pt',pages)
    table(dest/'TRACE.tsv','probe page name glyph_index_zero_based baseline_pt control_x_pt scoped_x_pt',details)
    print('Matched',len(details),'names and',sum(p[2] for p in pages),'glyphs in',len(pages),'pages. Maximum other shift',max(float(p[5]) for p in pages))
def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--scratch',type=Path,default=Path('ar_temp/name-probe'))
    ap.add_argument('--report-on',type=Path)
    ap.add_argument('--output',type=Path,default=DEST)
    args=ap.parse_args()
    if args.report_on:
        report(args.report_on,args.output)
    else:
        root=args.scratch.resolve()
        assert root.is_relative_to(BASE/'ar_temp')
        root.mkdir(parents=True,exist_ok=False)
        with concurrent.futures.ThreadPoolExecutor(2) as pool:
            list(pool.map(lambda m:prepare(root,m),('ctrl','fixed')))
        report(root,args.output)
if __name__=='__main__':
    main()
