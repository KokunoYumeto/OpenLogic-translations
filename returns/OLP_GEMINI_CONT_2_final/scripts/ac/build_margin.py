# SPDX-License-Identifier: MIT
"""Test Classical Arabic diagnostic note placement using the LuaLaTeX auxiliary and PDF text traces.
Each note has a page-local horizontal anchor, a sequential metric and a saved
position. In the first pass a margin anchor is still unknown. Stale anchors
can survive one further pass whenever pagination changes. The final check
requires the shipped positions and actual note ink to occupy the margins.
"""
from collections import Counter, defaultdict
import itertools
from pathlib import Path
import fitz, hashlib, json, re, sys
from reader_common import sha, dump, read
from reader_common import paths as pdfpaths

SP = 72 / 72.27 / 65536
# The 48pt note width and 8pt gutter come from the local memoir configuration.
# The two margins differ by one scaled point in reciprocal rounding.
LEFT, RIGHT = 1066270, 35931422
WIDTH = 48*65536*SP
TINY = 6*65536*SP
REGEX = (r'\\newmarginnote\{note\.(\d+\.\d+)\}\{\{(\d+)\}\{(-?\d+)sp\}\}\s*'
         r'\\zref@newlabel\{olpmargin-(\d+)\}\{\\posx\{(-?\d+)\}\\posy\{(-?\d+)\}\\abspage\{(\d+)\}\}')

def position_data(aux):
    raw=aux.read_text()
    metrics={int(i):(int(h),int(d),s,int(o)) for i,h,d,s,o in re.findall(
        r'\\OLPMarginMetricVTwo\{(\d+)\}\{(\d+)\}\{(\d+)\}\{([LR])\}\{(-?\d+)\}',raw)}
    points=re.findall(REGEX,raw)
    assert len(metrics)==raw.count(r'\OLPMarginMetricVTwo{')
    assert len(points)==raw.count(r'\newmarginnote{note.')==raw.count(r'\zref@newlabel{olpmargin-')
    assert len(points)==len({v[0] for v in points})==len({v[3] for v in points})
    pos=[]
    for name,n,anchor,i,x,y,page in points:
        i=int(i)
        h,d,side,shift=metrics[i]
        physical_left=(int(n)%2==1)==(side=='L')
        pos.append(dict(id=i,key=name,anchor=int(anchor),x=int(x),up=int(y)+h,
                        height=h+d,page=int(page),side=side,shift=shift,
                        expected=LEFT if physical_left else RIGHT))
    return metrics,pos

def check(pdf,aux,out=None,debug=True,source=None):
    metrics,positions=position_data(aux)
    if debug:
        assert positions
    else:
        assert not positions and not metrics
    points=defaultdict(list)
    for a in positions:
        points[a['page']].append(a)
    counts=Counter()
    issues=[]
    details=[]
    rows=[]
    letters=Counter()
    with fitz.open(pdf) as doc:
        page_no=len(doc)
        for index,pg in enumerate(doc,1):
            spans=[s for s in pg.get_texttrace() if s['font'].startswith('LMMono')
                   and abs(s['size']-TINY)<.01 and s['chars']]
            observed=points[index]
            boxes={}
            here=Counter()
            for a in observed:
                x,y=a['x']*SP,pg.rect.height-a['up']*SP
                box=fitz.Rect(x,y,x+WIDTH,y+a['height']*SP)
                boxes[a['id']]=box
                if abs(a['x']-a['expected'])>1:
                    here['wrong_side_position']+=1
                if not pg.rect.contains(box):
                    here['box_outside_sheet']+=1
                if box.x1>72 and box.x0<540:
                    here['box_in_body']+=1
            pairs=list(boxes.items())
            for j,(_,box) in enumerate(pairs):
                for _,other in pairs[:j]:
                    intersection=box&other
                    if intersection.width>.01 and intersection.height>.01:
                        here['overlap']+=1
            linked=defaultdict(list)
            for s in spans:
                letters[s['font']]+=len(s['chars'])
                r=fitz.Rect(s['bbox'])
                if not pg.rect.contains(r):
                    here['span_outside_sheet']+=1
                if r.x1>72 and r.x0<540:
                    here['span_in_body']+=1
                here['outside_glyphs']+=sum(not pg.rect.contains(fitz.Point(*c[2])) for c in s['chars'])
                owners=[i for i,box in boxes.items() if
                    all(box.x0-.02<=c[2][0]<=box.x1+.02 and
                        box.y0-.02<=c[2][1]<=box.y1+.02 for c in s['chars'])]
                if len(owners)!=1:
                    here['unbound_or_ambiguous']+=1
                for i in owners:
                    linked[i].append(s)
            for a in observed:
                notes=linked[a['id']]
                box=boxes[a['id']]
                if not notes:
                    here['missing_text']+=1
                chars=''.join(chr(c[0]) for s in notes for c in s['chars'])
                details.append([index,a['id'],a['key'],a['side'],a['anchor'],a['x'],a['up'],
                                a['height'],a['shift'],round(box.x0,3),round(box.y0,3),
                                round(box.height,3),len(notes),len(chars),
                                hashlib.sha256(chars.encode()).hexdigest()])
            left=sum(s['bbox'][2]<=72 for s in spans)
            right=sum(540<=s['bbox'][0] and s['bbox'][2]<=pg.rect.width for s in spans)
            counts.update(dict(left=left,right=right,spans=len(spans),pages_with_labels=int(bool(spans))))
            counts.update(here)
            rows.append([index,len(observed),left,right]+[here[k] for k in FLAGS])
            if any(here.values()):
                issues.append([index,dict(+here)])
    assert len(details)==len(positions)
    unused=sorted(metrics.keys()-{a['id'] for a in positions})
    report=dict(sha256=sha(pdf),source_pdf_sha256=sha(source or pdf),aux_sha256=sha(aux),
                pages=page_no,metrics=len(metrics),placements=len(positions),flags=len(issues),
                metrics_without_shipout_position=unused,outline_glyphs=dict(letters),
                **{k:counts[k] for k in ['left','right','spans','pages_with_labels',*FLAGS]})
    if out:
        out.mkdir(parents=True,exist_ok=True)
        dump(out/'MARGINS.tsv','page placements left_spans right_spans '+' '.join(FLAGS),rows)
        dump(out/'MARGIN_BOXES.tsv',
             'page id anchor_id requested_side anchor_sp x_sp top_from_bottom_sp height_sp '
             'applied_shift_sp x y height spans glyphs glyph_text_sha256',details)
        report.update(margins_sha256=sha(out/'MARGINS.tsv'),boxes_sha256=sha(out/'MARGIN_BOXES.tsv'))
        (out/'MARGINS.json').write_text(json.dumps(report,indent=2)+'\n')
    print(pdf.name,len(positions),'placements',counts['spans'],'spans',len(issues),'flagged pages',
          dict(+Counter({k:counts[k] for k in FLAGS})),issues[:3])
    return report

FLAGS='wrong_side_position box_outside_sheet box_in_body overlap span_outside_sheet span_in_body outside_glyphs unbound_or_ambiguous missing_text'.split()

def pairing(aux,dest,m):
    """Check preliminary measurements against the following sequence of shipped notes."""
    met,points=position_data(aux)
    assert sha(aux)==m['aux_sha256'] and not m['flags']
    assert sha(dest/'MARGIN_BOXES.tsv')==m['boxes_sha256']
    seen={int(v['id']):v for v in read(dest/'MARGIN_BOXES.tsv')}
    assert len(seen)==len(points)==m['placements']
    assert set(seen)=={p['id']for p in points}
    missing=sorted(set(met)-set(seen))
    assert missing==m['metrics_without_shipout_position']
    rows=[]
    runs=itertools.groupby(enumerate(missing),key=lambda v:v[1]-v[0])
    for k,(_,members) in enumerate(runs,1):
        group=[i for j,i in members]
        for i in group:
            j=i+len(group)
            assert j in seen and met[i][:3]==met[j][:3]
            assert int(seen[j]['spans']) and int(seen[j]['glyphs'])
            rows.append([m['sha256'],k,i,j,*met[i][:3],seen[j]['page'],seen[j]['spans'],seen[j]['glyphs']])
    assert len(rows)==len(missing)
    dump(dest/'MARGIN_METRICS.tsv','pdf_sha256 run preliminary_id placed_id height_sp depth_sp requested_side page spans glyphs',rows)
    print(len(rows),'preliminary dimensions and requested sides matched subsequent printed notes')

def final(t):
    p,base,d=pdfpaths(t)
    g=json.loads((d/'GATES.json').read_text())
    assert sha(p)==g['source_pdf_sha256'] and sha(d/p.name)==g.get('pdf_sha256',g.get('final_pdf_sha256'))
    m=check(d/p.name,p.with_suffix('.aux'),d,t=='debug',p)
    assert m['pages']==g['pages'] and not m['flags']
    if t=='debug':
        assert m['placements'] and m['left'] and m['right']
        pairing(p.with_suffix('.aux'),d,m)

if __name__=='__main__':
    for target in sys.argv[1:] or ['debug']:
        final(target)
