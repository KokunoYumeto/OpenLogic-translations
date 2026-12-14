# SPDX-License-Identifier: MIT
"""Bind specific table observations to the line of the published log and the full detail image."""
from edits import *
from pages import pdfpaths
def examine(t):
 src,base,b=pdfpaths(t)
 log=(b/src.with_suffix('.log').name).read_text().splitlines()
 a=[i for i,v in enumerate(log,1) if v.startswith('Overfull ')]
 pics={int(x['page']):x for x in read(b/'detail/DETAILS.tsv')}
 pdf=digest(b/src.name)
 rows=[]
 for i,s in zip(a,sys.stdin.read().strip().splitlines(),strict=True):
  label,obs=s.split(' ',1);v=pics[int(label)]
  picture=b/'detail'/v['image']
  assert digest(picture)==v['image_sha256'] and pdf==v['pdf_sha256']
  assert '0.87598pt too wide' in log[i-1]
  chapter='epistemic' if rows else 'temporal'
  assert chapter+'-logic/properties-accessibility.tex' in ''.join(log[i-10:i-1])
  rows.append([t,pdf,i,log[i-1],label,str(picture.relative_to(R)),v['image_sha256'],obs,'pass'])
 dump(D/('WIDTH_'+t+'.tsv'),'target pdf_sha256 log_line warning physical_page detail detail_sha256 observations result'.split(),rows)
if __name__=='__main__':examine(sys.argv[1])
