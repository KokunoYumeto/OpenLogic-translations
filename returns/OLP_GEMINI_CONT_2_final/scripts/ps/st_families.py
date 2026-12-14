# SPDX-License-Identifier: MIT
"""Resolve the faces of all fontspec families in each Pashto log.
The distinction matters when a declared face contributes no glyph to the PDF.
"""
import json,re,subprocess,sys
from pathlib import Path
from st_fonts import TARGETS,TEX
from st_binding import D,read,digest,dump
from pages import pdfpaths

def families(t):
    pdf,work,stage=pdfpaths(t)
    log=pdf.with_suffix('.log')
    gates=json.loads((stage/'GATES.json').read_text())
    assert digest(log)==gates['original_log_sha256']
    named={n for n in re.findall(r"Font family '([^']+)\(\d+\)'",log.read_text())}
    requested=['TeX Gyre Pagella','TeX Gyre Heros','TeX Gyre Cursor','Amiri']
    assert named=={x.replace(' ','') for x in requested},named
    fonts={r['path']:r for r in read(Path('run/records/toolchain/FONTS_ps.tsv')) if r['target']==t and r['path'].endswith(('.ttf','.otf'))}
    rows=[]
    for fam in requested:
        for style in ('Regular','Bold','Italic','Bold Italic'):
            f,s,name=subprocess.check_output(['bash','-c','source "$1" && exec fc-match -f "%{family}|%{style}|%{file}" "$2"','bash',TEX/'tex-env.sh',fam+':style='+style],cwd=pdf.parent,text=True).split('|')
            assert f==fam and s==style,(f,s,fam,style)
            path=Path(name).resolve()
            rel=str(path.relative_to(TEX/'texroot/usr/share'))
            h=digest(path)
            r=fonts.pop(rel,None)
            if r: assert r['sha256']==h and r['pdf_objects']
            rows.append([t,fam,style,'supplied TeX distribution',rel,h,r['pdf_objects'] if r else '', 'embedded' if r else 'registered family, no embedded subset for this face'])
    assert not fonts
    dump(D/f'FAMILIES_{t}.tsv','target family style source file sha256 pdf_objects status',rows)
    print(t,len(rows),'face resolutions',sum(bool(r[-2]) for r in rows),'embedded faces')
if __name__=='__main__':
    for t in sys.argv[1:] or TARGETS:
        families(t)
