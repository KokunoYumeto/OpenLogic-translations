# SPDX-License-Identifier: MIT
"""Independent table scans and the hash of every new inspection."""
from edits import *
from pages import pdfpaths
def additional(add,manual):
 z=D/'arrow_input'
 for t in ['complete','debug']:
  p,b,d=pdfpaths(t)
  for phase in ['old','updated']:
   f=z/f'TABLES_{t}_{phase}.tsv'
   if not f.exists():continue
   a=read(f);ph=digest((R/'records/superseded/ps-pairs/builds'/t if phase=='old' else d)/p.name)
   assert len(a)==(357 if t=='complete'else 221)and all(r['pdf_sha256']==ph and r['result']=='pass'for r in a)
   add('tables-'+phase+'-'+t,'proof table position check',t,'pass',str(f.relative_to(R))+' '+ph,f"All {len(a)} split proof lines of the {phase} {t} job have the expected first glyph after the arrow, allowing for the {sum(x['expected_first_code']=='empty'for x in a)} empty right sides required by the source.")
  f=z/(t+'_PREVIEW.tsv')
  if f.exists():
   for q in read(f):
    n=q['page'];h=q['image_sha256']
    assert h==digest(d/f'view/{int(n):04d}.png')
    add('prelink-'+t+'-'+n,'new unlinked page image',f'{t} physical page {n}','pass',str(f.relative_to(R))+' '+h,q['observations']+' Pre-link view of '+t+' image '+n+'.',manual)
