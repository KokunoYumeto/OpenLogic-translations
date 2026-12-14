# SPDX-License-Identifier: MIT
"""Compare the untyped control, a layout-only trial, and the actual two restored pairs."""
from reader_common import *
from perm_probe import PATCH,REL
from probe_record import record
def pairs(doc):
 for i,p in enumerate(doc,1):
  v=[(chr(c[0]),*c[2],r['font']) for r in p.get_texttrace() for c in r['chars']]
  s=''.join(z[0]for z in v)
  for m in re.finditer('(?:xy|𞸗𞸘)∨Elim',s):
   j=m.start();a,x,y,f=v[j];b,z,u,g=v[j+1]
   assert x>z and f==g and abs(y-u)<.5
   yield [i,round(x,4),round(z,4),round(y,4),f,f'U+{ord(a):05X}',f'U+{ord(b):05X}','native' if m[0].startswith('𞸗')else 'latin']
def linked(t):
 p,b,d=paths(t)
 h=sha(d/p.name)
 assert load(d/'GATES.json')['pdf_sha256']==h
 with fitz.open(d/p.name)as doc:labels=list(pairs(doc))
 assert all(x[-1]=='native' for x in labels) and len(labels)>=10
 table=d/'DISCHARGE.tsv'
 dump(table,'page first_x_pt second_x_pt baseline_y_pt font first_code second_code pair',[z for z in labels])
 print(t,len(labels),'valid native discharge pairs')
def trial():
 base=R/'proof_trials'
 summary=[];rows=[];seen=[];notes=[]
 for name,variant,state in (('perm','ctrl','control'),('perm','fixed','layout-trial'),('perm-direct','fixed','source')):
  record(name,variant,[])
  folder=base/name/variant
  root=Path('ac_temp/reader')/name/variant/'locale/ar-classical'
  p=folder/'proofs.pdf'
  with fitz.open(p)as d:
   h=sha(p)
   pixels=[hashlib.sha256(pg.get_pixmap(dpi=108).samples).hexdigest()for pg in d]
   seen.append(pixels)
   labels=list(pairs(d))
   assert len(labels)==10
   odd=[i for i,q in enumerate(labels,1) if q[-1]=='latin']
   assert odd==([6,7]if variant=='ctrl'else [])
   for i,q in enumerate(labels,1):
    rows.append([state,h,i,*q])
    if i not in (6,7):continue
    n,x,z,y=q[:4]
    f=folder/f'pair-{i}.png'
    d[n-1].get_pixmap(dpi=260,clip=fitz.Rect(z-195,y-73,z+18,y+27)).save(f)
    if state=='source':
     assert sha(f)==sha(base/'perm/fixed'/f.name)
     reason='Exact match to the observed layout trial, implication case.' if i==6 else 'Exact match to the observed layout trial, universal case.'
    else:
     assert sha(f)==sha(root.parents[1]/f'label-2-{33 if i==6 else 64}.png')
     if state=='control':reason='The implication branches have Arabic indices but the discharge at the right end uses Latin letters.' if i==6 else 'The same mismatch occurs on the disjunction bar above universal elimination.'
     else:reason='Both Arabic letters on the right of the implication branches now match the bracketed indices.' if i==6 else 'The two indices above universal elimination now use the native mathematical alphabet in order.'
    notes.append([state,h,n,i,f.name,sha(f),reason,'finding' if state=='control' else 'pass'])
   summary.append([state,name+'/'+variant,sha(root/REL),sha(root/PATCH),h,len(labels),len(odd),*pixels])
 assert seen[0]!=seen[1]==seen[2]
 assert summary[0][2]==summary[1][2]!=summary[2][2]==sha(Path('work/locale/ar-classical')/REL)
 assert summary[1][3]!=summary[0][3]==summary[2][3]==sha(Path('work/locale/ar-classical')/PATCH)
 dump(base/'PERMUTATION.tsv','state folder content_sha256 layout_input_fixes_sha256 pdf_sha256 pairs non_native rgb108_first rgb108_second',summary)
 dump(base/'PERMUTATION_LABELS.tsv','state pdf_sha256 pair page first_x_pt second_x_pt baseline_y_pt font first_code second_code script',rows)
 dump(base/'PERMUTATION_VIEWS.tsv','state pdf_sha256 page pair image image_sha256 observation verdict',notes)
if __name__=='__main__':
 if len(sys.argv)==1:trial()
 else:
  for t in sys.argv[1:]:linked(t)
