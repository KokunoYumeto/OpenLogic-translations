# SPDX-License-Identifier: MIT
"""Relate preliminary margin boxes to the next run of measurements actually placed on a page."""
import itertools,json,re
from pages import pdfpaths
from st_binding import D as TOOL,read,digest,dump
def audit():
    pdf,_,d=pdfpaths("debug")
    aux=pdf.with_suffix(".aux")
    g=json.loads((d/'GATES.json').read_text())
    m=json.loads((d/'MARGINS.json').read_text())
    assert digest(aux)==m["aux_sha256"] and digest(pdf)==m["sha256"]==g["pdf_sha256"] and not m["flags"]
    assert digest(d/"MARGIN_BOXES.tsv")==m["boxes_sha256"]
    pattern=r'\\OLPMarginMetricVTwo\{(\d+)\}\{(\d+)\}\{(\d+)\}\{([LR])\}\{(-?\d+)\}'
    met={int(i):(h,b,s) for i,h,b,s,offset in re.findall(pattern,aux.read_text())}
    pos={int(q["id"]):q for q in read(d/"MARGIN_BOXES.tsv")}
    assert len(pos)==m["placements"] and sorted(met.keys()-pos.keys())==m["metrics_without_shipout_position"]
    details=[]
    for seq,(_,items) in enumerate(itertools.groupby(enumerate(m["metrics_without_shipout_position"]),key=lambda q:q[1]-q[0]),1):
        block=[i for _,i in items]
        for i in block:
            j=i+len(block)
            assert j in pos and met[i]==met[j] and int(pos[j]["spans"])>0
            h,b,s=met[i]
            details.append((g["pdf_sha256"],seq,i,j,h,b,s,pos[j]["page"],pos[j]["spans"]))
    dump(TOOL.parent/"MARGIN_METRICS_debug.tsv","pdf_sha256 run measured_id following_shipped_id equal_height_sp equal_depth_sp equal_requested_side shipped_page shipped_spans",details)
    print(len(met),"measurements",len(pos),"positions",len(details),"preliminary boxes followed by the same dimensions and requested side")
if __name__=="__main__":
    audit()
