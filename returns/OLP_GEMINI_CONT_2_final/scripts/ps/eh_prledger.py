# SPDX-License-Identifier: MIT
"""Validate the original review notes, measure localized proposals and include all repairs on the integrated tree."""
import csv,json,re,collections
from pathlib import Path
import pr_map as p
p.MR=Path('work/locale/ps')
base=p.OUT
def read_notes():
    notes={}
    for n in range(470,478):
        for row in (base/f'PR{n}_notes.txt').read_text().splitlines():
            key,note=row.split(' ',1)
            assert len(key)==2 and note and not any(x in note for x in ['\t','\n'])
            k=f'{n}-{key}'
            assert k not in notes
            notes[k]=note
    assert len(notes)==len(set(notes.values()))==438
    return notes
def locations():
    recording=collections.defaultdict(list)
    for path in sorted(base.glob('REPAIR_47*.tsv')):
        with path.open() as f:
            for r in csv.DictReader(f,delimiter='\t'):
                h=r['hunk']
                if h=='accepted-182':continue
                assert r['file']==p.H[h]['path']
                es='\n'.join(p.read(p.EN,r['file']))
                ps='\n'.join(p.read(p.MR,r['file']))
                before=json.loads(r['before']);after=json.loads(r['after'])
                assert before not in ps and after in ps
                x=json.loads(r['english'])
                assert x in es
                a=min((es[:o.start()].count('\n')+1 for o in re.finditer(re.escape(x),es)),key=lambda v:abs(v-p.pos(p.H[h])[0]))
                z=int(r['line'])
                if ps.count(after)==1:
                    z=ps[:ps.index(after)].count('\n')+1
                assert '\n'.join(ps.splitlines()[z-1:z+after.count('\n')]).find(after)>=0
                recording[h].append((a,a+x.count('\n'),z,z+after.count('\n')))
    return recording
def emit():
    notes=read_notes()
    fixes=locations()
    rows=[]
    for k,h in p.H.items():
        if not 470<=int(k[:3])<=477:continue
        a,b,c,d,match=p.pos(h)
        for i,j,l,r in fixes[k]:
            a,b,c,d=min(i,a),max(j,b),min(c,l),max(d,r)
        en=p.read(p.EN,h['path']);ps=p.read(p.MR,h['path'])
        a,b=max(1,a-1),min(len(en),b+1)
        c,d=max(1,c-2),min(len(ps),d+2)
        assert 1<=a<=b<=len(en) and 1<=c<=d<=len(ps),(k,a,b,c,d)
        local=' '.join(ps[c-1:d])
        for t in re.findall(r'[\u0620-\u06ff\u200c]+',notes[k]):
            assert t in local,(k,t)
        rows.append([k,h['path'],f'{a}-{b}',f'{c}-{d}',match,notes[k]])
    assert len(rows)==len(notes)==438
    with (base/'PR470_477.tsv').open('w',newline='') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n')
        w.writerow('id file en_lines ps_lines match observation'.split())
        w.writerows(rows)
    print(len(rows),'locations',collections.Counter(x[4] for x in rows),sum(map(len,fixes.values())),'review repairs')
if __name__=='__main__':emit()
