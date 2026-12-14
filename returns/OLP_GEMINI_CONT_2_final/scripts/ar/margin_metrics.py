# SPDX-License-Identifier: MIT
"""Verify each trial box is followed by a shipped box of equal height,
depth and requested margin. Offsets belong to the actual placements."""
import itertools, json
from collections import defaultdict
from st_binding import sha, dump, read, RECORDS
from pages import pdfpaths
from margin_check import position_data

# Actual dimensions of the local memoir text block in scaled points.
# The log prints 72.485pt upper/lower, 649.99998pt height, and the
# margin style specifies a four-point gap. The exact lower bound was
# recovered from the first complete run of bottom-adjusted notes.
BOTTOM=4750377
TOP=BOTTOM+42598399
GAP=262144
def predict(points):
 groups=defaultdict(list)
 for a in points:
  groups[(a['page'],a['side'])].append(a)
 predicted={}
 for group in groups.values():
  group=sorted(group,key=lambda a:(-a['up']-a['shift'],a['id']))
  cursor=TOP
  candidate={}
  for p in group:
   y=p['up']+p['shift']
   candidate[p['id']]=min(y,cursor)
   cursor=candidate[p['id']]-p['height']-GAP
  cursor=BOTTOM
  for p in reversed(group):
   y=p['up']+p['shift']
   choice=max(candidate[p['id']],cursor+p['height'])
   assert choice<=TOP
   predicted[p['id']]=y-choice
   cursor=choice+GAP
 return predicted

def verify_flow(aux,prior=None):
    metrics,points=position_data(aux)
    if prior:
        proposed=predict(position_data(prior)[1])
        assert all(m[-1]==proposed.get(i,0) for i,m in metrics.items())
    new=predict(points)
    changes=sum(m[-1]!=new.get(i,0) for i,m in metrics.items())
    return dict(vertical_candidates=len(new), changed_offsets_next_pass=changes,
                nonzero_next_pass=sum(value!=0 for value in new.values()),
                gap_sp=GAP, bottom_sp=BOTTOM, top_sp=TOP,
                prior_offsets_verified=len(metrics) if prior else 0)

def verify(aux,pdf,measurements):
    metrics,points=position_data(aux)
    report=json.loads((measurements/'MARGINS.json').read_text())
    assert sha(aux)==report['aux_sha256'] and sha(pdf)==report['sha256']
    boxes=measurements/'MARGIN_BOXES.tsv'
    assert sha(boxes)==report['boxes_sha256']
    printed={int(r['id']):r for r in read(boxes)}
    assert set(printed)=={a['id'] for a in points} and len(printed)==report['placements']
    preliminary=sorted(metrics.keys()-printed.keys())
    assert preliminary==report['metrics_without_shipout_position']
    pairs=[]
    for group,(_,items) in enumerate(itertools.groupby(enumerate(preliminary),key=lambda r:r[1]-r[0]),1):
        block=[i for _,i in items]
        for i in block:
            j=i+len(block)
            assert j in printed and metrics[i][:3]==metrics[j][:3] and int(printed[j]['spans'])>0, (i,j)
            h,d,s,_=metrics[i]
            pairs.append([report['sha256'],group,i,j,h,d,s,printed[j]['page'],printed[j]['spans']])
    print(len(metrics),'measured notes',len(points),'shipped',len(pairs),'preliminary metrics matched')
    return pairs

def save(path,pairs):
    dump(path,'pdf_sha256 group measured_id following_shipped_id equal_height_sp equal_depth_sp '
         'equal_requested_side shipped_page shipped_spans',pairs)

def audit():
    p,_,d=pdfpaths('debug')
    g=json.loads((d/'GATES.json').read_text())
    m=json.loads((d/'MARGINS.json').read_text())
    assert not m['flags'] and sha(p)==m['source_pdf_sha256']==g['source_pdf_sha256']
    assert sha(d/p.name)==g['pdf_sha256']
    save(RECORDS/'MARGIN_METRICS_debug.tsv',verify(p.with_suffix('.aux'),d/p.name,d))
    flow=verify_flow(p.with_suffix('.aux'))
    flow.update(aux_sha256=m['aux_sha256'],pdf_sha256=m['sha256'])
    (RECORDS/'MARGIN_FLOW_debug.json').write_text(json.dumps(flow,indent=2)+'\n')
    assert not flow['changed_offsets_next_pass'],flow

if __name__=='__main__':
    audit()
