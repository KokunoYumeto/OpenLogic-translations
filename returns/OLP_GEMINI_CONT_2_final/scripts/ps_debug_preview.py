# SPDX-License-Identifier: MIT
"""Inspect the converged plain XDV in parallel with the link audit. New
notes and images are admissible only with byte-for-byte final PNG checks.
Run once in the pinned TeX environment after latexmk has converged.
"""
from pathlib import Path
import hashlib,csv,sys,json,subprocess,re,fitz,contextlib,io
sys.path.insert(0,'run/scripts/ps')
from st_binding import dump,read,digest
job=sys.argv[1];assert job in ['complete','debug']
base=Path('psreaders')/job
folder=base/'locale/ps'
stem='open-logic-'+job+'-ps'
src=folder/(stem+'.xdv')
D=Path('run/records/ps')/job
old=Path('cp/releases/ps' if job=='complete' else 'cp/records/superseded/ps-pairs')
prior=read(old/'builds'/job/'PAGE_HEALTH.tsv')
seen=read(old/f'PAGE_RECORDS_{job}.tsv')
console=(base/'console').read_text(errors='replace')
assert 'Latexmk: All targets' in console or "Run number 1 of rule 'xdvipdfmx'" in console
log=src.with_suffix('.log').read_text(errors='replace')
assert not re.search(r'^! |Missing character:|There were undefined|multiply defined|multiply-defined labels|Emergency stop|Fatal error occurred',log,re.M)
assert not any(float(x)>2 for x in re.findall(r'Overfull \\[hv]box \(([\d.]+)pt too',log))
xdv=digest(src)
if (D/"EARLY_VIEWS.tsv").exists() and all(r["xdv_sha256"]==xdv for r in read(D/"EARLY_VIEWS.tsv")) and (base/"review-copy.pdf").exists():
    print(job,"stable XDV already rendered")
    sys.exit(0)
pdf=base/'review-copy.pdf'
subprocess.run(['xdvipdfmx','-q','-E','-o',str(pdf.resolve()),src.name],cwd=folder,check=True)
assert xdv==digest(src)
preview=base/'builds'/job
view=preview/'view'
view.mkdir(parents=True,exist_ok=True)
ph=digest(pdf)
diff=[];rows=[]
with fitz.open(pdf) as doc:
    length=len(doc)
    for n,pg in enumerate(doc,1):
        pix=pg.get_pixmap(dpi=72)
        image=view/f'{n:04d}.png'
        pix.save(image)
        h=digest(image)
        if n<=len(seen):
            assert int(seen[n-1]['page'])==int(prior[n-1]['page'])==n
            assert seen[n-1]['image_sha256']==prior[n-1]['image_sha256']
        same=n<=len(seen) and seen[n-1]['verdict']=='pass' and h==seen[n-1]['image_sha256']
        rows.append([n,xdv,ph,h,'same' if same else 'inspect'])
        if not same:diff.append(n)
assert digest(pdf)==ph and xdv==digest(src)
dump(D/'EARLY_VIEWS.tsv','page xdv_sha256 preview_pdf_sha256 image_sha256 review',rows)
batches=[]
for n in diff:
    if not batches or batches[-1][-1]+1!=n:batches.append([n])
    else:batches[-1].append(n)
print(job,length,'pages,',len(diff),'fresh observations on',[(g[0],g[-1]) for g in batches],flush=True)
import contact
contact.out=base
with contextlib.redirect_stdout(io.StringIO()):contact.sheets(job,1,length)
print('Sheets ready.',flush=True)
