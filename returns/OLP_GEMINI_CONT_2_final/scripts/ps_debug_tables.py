# SPDX-License-Identifier: MIT
"""Locate moved proof tables by table key and named PDF destination.
Reuse CP09's English token tests and left/right geometry on those pages.
"""
from pathlib import Path
import re,sys,inspect,fitz,json
sys.path.insert(0,'run/scripts/ps')
import check_tables
from st_binding import digest,dump
anchors={'more-rules':'nml:seq:mru:tab:more-rules','rules-G1c':'pt:seq:int:tab:G1c','rules-G3c':'pt:seq:int:tab:G3c','rules-G2c':'pt:seq:irl:tab:G2c','rules-N2':'pt:nat:seq:tab:N2','rules-tN2':'int:pty:ter:tab:tN2ip','rules-tN3':'int:pty:typ:tab:tN3ip','rules-G1i':'pt:seq:extra-OLP-0705:tab:G1i','rules-G3i':'pt:seq:extra-OLP-0708:tab:G3i','rules-LK':'pt:seq:extra-OLP-0709:tab:LK','rules-mG3i':'pt:seq:extra-OLP-0710:tab:mG3i'}
def trace(job,root,control=False):
    g=json.loads((root/job/'GATES.json').read_text())
    p=root/job/g['pdf']
    f=Path('psreaders')/job/'locale/ps'/(p.stem+'.aux')
    if control:f=Path('cp/records/ps/arrow_input')/job/f.name
    prev=(Path('cp/records/ps/arrow_input')/job/f.name).read_text()
    fresh=f.read_text()
    def table(s,key):
        reg=r'^\\newlabel\{'+re.escape(key)+r'\}\{\{([^{}]+)\}\{(\d+)\}.*?\{(table\.\d+)\}\{\}\}$'
        matches=re.findall(reg,s,re.M)
        assert len(matches)==1,(key,matches)
        return matches[0]
    with fitz.open(p) as doc:
        names=doc.resolve_names()
    shifts=[]
    def move(name,old_page):
        if name=='propositional-rules':return old_page
        key=anchors[name]
        old_n,old_folio,_=table(prev,key)
        new_n,new_folio,anchor=table(fresh,key)
        new_page=names[anchor]['page']+1
        assert old_page==int(old_folio)+1 and new_page==int(new_folio)+1,(name,old_page,old_folio,new_page,new_folio)
        shifts.append([g['pdf_sha256'],digest(f),key,new_n,anchor,old_page,new_page])
        return new_page
    fn=inspect.getsource(check_tables.trace)
    needle='if page is None:continue'
    assert fn.count(needle)==1
    ns=dict(vars(check_tables),move=move)
    exec(compile(fn.replace(needle,needle+'\n   page=move(name,page)'),str(check_tables.__file__),'exec'),ns)
    rows=list(ns['trace'](job,root))
    assert len(shifts)==(11 if job=='complete' else 7)
    if control:
        assert list(check_tables.trace(job,root))==rows
        print('Control agrees with the original for',len(rows),'lines.')
    else:
        dump(Path('run/records/ps')/job/'TABLE_ANCHORS.tsv','pdf_sha256 aux_sha256 table_label table_number destination old_page new_page',shifts)
    return rows
if __name__=='__main__':trace('complete',Path('cp/releases/ps/builds'),True)
