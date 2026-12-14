# SPDX-License-Identifier: MIT
"""Typesetting comparisons in an isolated Persian proof compilation."""
import argparse,subprocess,shutil,json,csv,sys,hashlib
from pathlib import Path
import tag_patch
HOME=Path.cwd()
LOCALE=HOME/'work/locale/fa'
D=HOME/'run/scripts/fa'
STYLE='open-logic-page-layout.sty'
LUA='open-logic-item-order.lua'
UNITS=[704,705,706,707,708,709,710,666,667,692,693,71,72,82,403,652,474,698,86,87,88,73,577,595,675,676,195,196,429,434,573,654]
HOOK=r'\AddToHook{begindocument/before}[olp-credit-field-loader]{\input{\olpath/locale/\ollangid/open-logic-credit-field-direction.sty}}'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def patch(src):
    assert not (src/LUA).exists()
    tag_patch.repair(src/STYLE)
    with (src/STYLE).open('ab') as fd:fd.write(b'\n'+(D/'order.tex').read_bytes())
    shutil.copyfile(D/'item_order.lua',src/LUA)
def build(name,variant,prepare=None,units=UNITS):
    root=HOME/'fa_temp/reader'/name/variant
    assert variant in ('ctrl','fixed') and root.resolve().is_relative_to(HOME/'fa_temp/reader')
    assert root.is_relative_to(HOME/'fa_temp/reader')
    src=root/'locale/fa'
    src.mkdir(parents=True)
    for p in (HOME/'trees/en').glob('*'):
        if p.name!='locale':(root/p.name).symlink_to(p)
    for pattern in ('content','fonts','include','photocredits','tools','COVERAGE.json','latexmkrc','open-logic-*.tex','open-logic-*.sty','open-logic-*.lua'):
        for p in LOCALE.glob(pattern):
            if p.is_dir():shutil.copytree(p,src/p.name)
            else:shutil.copyfile(p,src/p.name)
    archive=HOME/'trees/fa'/STYLE
    if prepare:
        prepare(src,variant)
    elif archive.exists():
        # Restore the tested control layout in the isolated project only.
        shutil.copyfile(archive,src/STYLE)
        if (src/LUA).exists():(src/LUA).unlink()
    if not prepare and variant=='fixed':patch(src)
    subprocess.run([sys.executable,'-B','run/scripts/revision.py',str(src)],check=True)
    body=(src/'open-logic-complete.tex').read_text().split(r'\begin{document}')[0]
    body+=r'\begin{document}\setcounter{chapter}{73}\olpcovinlineproblems'+'\n'
    body+=''.join(r'\olpcovload{OLP-%04d}{0}\clearpage'%unit+'\n' for unit in units)
    (src/'proofs.tex').write_text(body+r'\end{document}'+'\n')
    cmd=r'''set -euo pipefail
source runtime/work/tex-env.sh
cd "$1"
mkdir tex-cache
cp -a "$TEXMFCACHE/luatex-cache" tex-cache/
export PYTHON=python TEXMFCACHE=tex-cache PYTHONDONTWRITEBYTECODE=1 max_print_line=10000
for i in 1 2;do
 lualatex -recorder -interaction=nonstopmode -halt-on-error -jobname=proofs "$2\input{proofs.tex}" > "../../pass-$i.console" 2>&1
 cp proofs.log "../../pass-$i.log"
done'''
    subprocess.run(['bash','-c',cmd,'probe',str(src),HOOK],check=True)
    print(name,variant,sha(src/'proofs.pdf'))
if __name__=='__main__':build(*sys.argv[1:])
