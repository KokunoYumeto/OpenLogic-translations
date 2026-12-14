# SPDX-License-Identifier: MIT
"""Classify right-to-left proof reductions and permutation arrows."""
import csv,json,sys,fitz,re,shutil
from pathlib import Path

from st_fcenter import analyze,trace,table,PAIRS
import arrow_check,st_tag_audit
DEST=Path('run/records/ar-classical/proof_trials')
def conversions(pdf):
 rows=[]
 with fitz.open(pdf) as d:
  for page in d:
   chars=trace(page)
   text=''.join(c[0] for c in chars)
   for m in re.finditer('−←',text):
    i=m.start()
    if 'Elim' not in text[i-18:i] and text[i-2:i] not in ('ψi','ψ2'):continue
    tail=text[i+2:]
    # A longtable may break a page after the arrow. Continue at the head of
    # the next page, excluding any running header by its physical baseline.
    if len(tail)<24 and page.number+1<len(d):
     tail+=''.join(c[0]for c in trace(d[page.number+1])if c[2]>=64)
    kind='permutation' if '𞺣∨𞹤' in tail[:30] and not tail.startswith('δ') else 'reduction'
    x=min(c[1] for c in chars[i-5:i]);u,y=chars[i][1:3];v=chars[i+1][1]
    rows.append((page.number+1,round(x,3),round(u,3),round(v,3),round(y,3),kind,'pass' if u<x and v<u else 'finding'))
 return rows
CONVERSION_HEADER='page source_left_origin_pt shaft_x_pt point_x_pt baseline_pt case verdict'
TAGS_HEADER='physical_page x0_pt x1_pt baseline_pt tag_class left_codepoint left_gid right_codepoint right_gid verdict'
