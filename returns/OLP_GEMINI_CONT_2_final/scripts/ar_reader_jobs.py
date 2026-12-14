# SPDX-License-Identifier: MIT
"""Audit one converged Arabic printing. Direct inspections remain separate."""
from concurrent.futures import ThreadPoolExecutor as Pool
import os,sys,subprocess,time,re
from pathlib import Path
os.environ.update(BUILD_ROOT='arproofs',OPENBLAS_NUM_THREADS='1',PYTHONDONTWRITEBYTECODE='1',PYTHONPATH='run/scripts/ar:run/scripts')
from ar_reader import load,pdfpaths
def wait(t,b):
    while True:
        s=(b/'console').read_text(errors='replace')
        if any(x in s for x in ['Fatal error occurred','Emergency stop','Errors, so I did not complete']):raise RuntimeError(t)
        if 'Latexmk: All targets' in s and (t=='debug' or (b/'COVERAGE_AUDIT.json').exists()):break
        time.sleep(3)
    n=len(re.findall(r"^Run number [0-9]+ of rule 'lualatex'",s,re.M))
    assert n>0
    return n
def run(job):
    for cmd in job.split(' && '):
        print('Start',cmd,flush=True)
        parts=cmd.split()
        if parts[0]=='verification':
            argv=['bash','run/scripts/ar/verification.sh',*parts[1:]]
        else:
            parent='run/scripts/' if parts[0].startswith('ar_reader') else 'run/scripts/ar/'
            argv=[sys.executable,'-B',parent+parts[0]+'.py',*parts[1:]]
        if subprocess.run(argv).returncode:
            print('Failed',cmd,flush=True)
            return job
        print('Success',cmd,flush=True)
def main(t,phase='wait'):
    p,b,d=pdfpaths(t)
    steps=['wait','ready','preview','links','outline','verify','check']
    i=steps.index(phase)
    if i==0:
        n=wait(t,b)
        print(t,n,"completed passes",flush=True)
    if i<=1:assert not run('ready '+t)
    with Pool(max_workers=3) as pool:
        preview=pool.submit(run,'ar_reader preview '+t) if i<=2 else None
        if i<=3:assert not run('links_launch arproofs '+t)
        if i<=4:assert not run('outline_apply '+t)
        verify=run('verification '+t) if i<=5 else None
        if preview:assert not preview.result()
        assert load(d/'GATES.json')['automatic_gate']
        checks=[f'ar_reader compare {t}',f'inspect_detail {t}',f'st_qed {t} && st_qed_aux {t} && st_qed_notes magnify {t}',f'ar_reader_evidence order {t}',
                f'margin_check {t}'+(' && margin_metrics' if t=='debug' else ''),f'arrow_check {t}',f'st_tag_audit after {t} && st_tag_views after {t}',
                *[f'{k} after {t}' for k in ['st_direction','eh_rtl','eh_delimiters','links_edges','links_figures']],
                f'ar_reader_evidence photo {t}',f'ar_reader_evidence pagination {t}']
        failed=[f for f in [verify,*pool.map(run,checks)] if f]
    print(t,'outstanding',failed,flush=True)
    assert not failed
if __name__=='__main__':
    if not __debug__:raise SystemExit('checks require assertions')
    main(*sys.argv[1:])
