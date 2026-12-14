# SPDX-License-Identifier: MIT
"""Compare printed symbols by font, code and page, allowing intentional horizontal reorder within a page.
Check global totals as well as page shifts. Any difference outside the listed
names, tag or diagram contexts requires detailed inspection.
"""
from edits import *
from pages import pdfpaths
from collections import Counter
import fitz
base=R/'records/superseded'
def counts(pg):
 return Counter((s['font'],c[0])for s in pg.get_texttrace() for c in s['chars']if c[0]!=32)
def summary(c):
 return ', '.join(f'{f} U+{v:04X} count {n}' for (f,v),n in sorted(c.items()))
def compare(t,phase):
 s,_,d=pdfpaths(t)
 old=base/'ar-initial/builds'/t/s.name
 if phase=='trial':phase='pass1'
 assert phase=='final' or phase in ['pass'+str(k) for k in range(1,11)]
 new=(d if phase=='final' else base/('ar-reprint'+phase[4:])/t)/s.name
 out=D/'comparison' if phase=='final' else new.parent
 if phase=='pass1':phase='trial'
 out.mkdir(exist_ok=True)
 prior=Counter();current=Counter();pages=[];delta=[];shift=[]
 with fitz.open(old)as a,fitz.open(new)as b:
  for n in range(max(len(a),len(b))):
   x=counts(a[n]) if n<len(a) else Counter()
   y=counts(b[n]) if n<len(b) else Counter()
   prior.update(x);current.update(y)
   if x!=y:delta.append([n+1,summary(x-y),summary(y-x)])
   if prior!=current:shift.append(n+1)
   pages.append([n+1,x.total(),y.total(),(x-y).total(),(y-x).total(),(prior-current).total(),(current-prior).total()])
 info=dict(target=t,phase=phase,previous_pdf_sha256=digest(old),replacement_pdf_sha256=digest(new),previous=prior.total(),current=current.total(),pages=len(pages),changed_pages=len(delta),moved_boundaries=len(shift),added=summary(current-prior),lost=summary(prior-current))
 dump(out/(t+'_PAGINATION.tsv'),'page old_glyphs new_glyphs old_only new_only cumulative_old_only cumulative_new_only'.split(),pages)
 dump(out/(t+'_PAGE_SHIFTS.tsv'),'page old_only new_only'.split(),delta)
 (out/(t+'_PAGINATION.json')).write_text(json.dumps(info,indent=2)+'\n')
 print(info,flush=True)
 print('Boundaries with different cumulative totals',shift[:25],flush=True)
if __name__=='__main__':compare(*sys.argv[1:3])
