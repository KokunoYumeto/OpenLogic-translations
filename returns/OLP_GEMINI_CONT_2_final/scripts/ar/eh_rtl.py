# SPDX-License-Identifier: MIT
"""Locate the parenthesized equation references on three derivation pages.
Inspect the physical x order of glyphs. The Arabic label at the right of
each pair distinguishes a reference from the equation's own number."""
from pathlib import Path
import argparse,csv,fitz,hashlib,json,re,collections
from name_probe import sha,table
BASE=Path('run/records/ar/structure/align_refs')
PAGES={'complete':(368,383,385),'complete_machrek':(368,383,385),'debug':(353,369,371)}
SEQUENCE=['35.2 35.3 35.1 35.5 35.4','37.5 37.6 37.7 37.8 37.9 37.11 37.10 37.12 37.13 37.5','37.14 37.15 37.16 37.17 37.19 37.18 37.21 37.20 37.14 37.23 37.22 37.24 37.25 37.22']
def rows(page):
    data=[(x,y,chr(ch),s['font']) for s in page.get_texttrace() if abs(s['dir'][1])<.005 for ch,g,(x,y),box in s['chars']]
    line=[]
    baseline=-1
    for item in sorted(data,key=lambda r:r[1]):
        if item[1]-baseline>.1:
            if line:yield sorted(line)
            line=[]
            baseline=item[1]
        line.append(item)
    if line:yield sorted(line)
def inspect(page):
    found=[]
    for line in rows(page):
        text=''.join(r[2] for r in line)
        for m in re.finditer(r'([()])((?:35|37)\.\d{1,2})([()])(?=ةلداعم)',text):
            left,right=line[m.start()],line[m.end()-1]
            if left[3]!='Scheherazade-Regular' or right[3]!=left[3]:continue
            found.append([page.number+1,round(left[1],3),round(left[0],3),round(right[0],3),m[2],m[1],m[3]])
    return found
def check(mode,target,path):
    gates=json.loads((path/'GATES.json').read_text())
    pdf=path/gates['pdf']
    assert sha(pdf)==gates['pdf_sha256'] and target==gates['target'] and gates['automatic_gate']
    result=[]
    folders=BASE/mode
    folders.mkdir(exist_ok=True,parents=True)
    counts={}
    with fitz.open(pdf) as book:
        for physical,sequence in zip(PAGES[target],SEQUENCE):
            # Restrict to the visible derivation block. Running prose below
            # it also cites some equations, with already correct punctuation.
            ylo,yhi={368:(468,590),383:(152,422),385:(140,486),
                     353:(382,502),369:(141,400),371:(136,470)}[physical]
            found=[r for r in inspect(book[physical-1]) if ylo<=r[1]<=yhi]
            values=sequence.split()
            assert [r[4] for r in found]==values,(target,physical,found)
            counts[physical]=len(found)
            for r in found:
                assert r[-2:]==([')','('] if mode=='before' else ['(',')']),(target,physical,r)
            result.extend(found)
    table(folders/(target+'.tsv'),'physical_page baseline_pt left_x_pt right_x_pt equation left_glyph right_glyph',result)
    summary={'target':target,'pdf_sha256':gates['pdf_sha256'],'phase':mode,'physical_page_counts':counts,'references':len(result),'inward':sum(r[-1]==')' for r in result),'outward':sum(r[-1]=='(' for r in result)}
    if mode=='after':
        rows=list(csv.DictReader(open(BASE/'before'/(target+'.tsv')),delimiter='\t'))
        assert len(rows)==len(result)
        assert [(str(r[0]),r[4]) for r in result]==[(r['physical_page'],r['equation']) for r in rows]
        summary['max_baseline_change_pt']=round(max(abs(float(r['baseline_pt'])-new[1]) for r,new in zip(rows,result)),3)
    (folders/(target+'.json')).write_text(json.dumps(summary,indent=2)+'\n')
    print(summary)
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('mode',choices=['before','after'])
    p.add_argument('targets',nargs='*')
    p.add_argument('--base',type=Path)
    a=p.parse_args()
    root=a.base or Path('run/records/superseded/ar-initial/builds' if a.mode=='before' else 'run/releases/ar/builds')
    for t in (a.targets or PAGES):check(a.mode,t,root/t)
