# SPDX-License-Identifier: MIT
"""For each printing compare all pages occupied by the generated credit list.
Use the matching native or linked reference for an exact rectangle comparison.
"""
from edits import *
from pages import pdfpaths
import fitz
sup=R/'records/superseded'
names=['Georg Cantor','Alonzo Church','Gerhard Gentzen','Kurt Gödel','Emmy Noether','Rózsa Péter','Julia Robinson','Bertrand Russell','Alfred Tarski','Alan Turing','Ernst Zermelo']
def sha(data):return hashlib.sha256(data).hexdigest()
def links(pg):
 for l in pg.get_links():
  yield (l['kind'],list(l['from']),l.get('nameddest',''),l.get('page',-1)+1,list(l.get('to',[])),l.get('zoom',0),sha(l.get('uri','').encode()))
def verify(t,phase):
 p,b,d=pdfpaths(t)
 ref=sup/'ar-initial/builds'/t
 initial=Path('arbuilds' if t=='debug' else 'arfixed')/t/'locale/ar'/p.name
 if phase=='final':
  prev=ref/p.name;dest=d/p.name
  out=D/'comparison'
  assert digest(dest)==json.loads((d/'GATES.json').read_text())['pdf_sha256']
  assert digest(prev)==json.loads((ref/'GATES.json').read_text())['pdf_sha256']
 else:
  prev=initial
  assert digest(prev)==json.loads((ref/'NATIVE.json').read_text())['sha256']
  if phase=='native':
   dest=p;out=D/'toolchain/print'/t
  else:
   assert int(phase)>1
   out=sup/('ar-reprint'+phase)/t
   dest=out/p.name
  assert digest(dest)==json.loads((out/'PRINT.json').read_text())['sha256']
 new=p.with_suffix('.pcr');old=initial.with_suffix('.pcr')
 assert digest(new)==digest(old) and len(new.read_text().splitlines())==11
 log=dest.with_suffix('.log').read_text(errors='replace')
 assert 'No file '+new.name not in log and new.name in log
 pages=[692,693]if t=='debug' else [759]
 pagechecks=[];actions=[];seen=[]
 with fitz.open(prev)as a,fitz.open(dest)as c:
  assert len(a)==len(c)
  for n in pages:
   u,v=a[n-1],c[n-1]
   texts=[x.get_text()for x in (u,v)]
   ink=[sha(x.get_pixmap(dpi=144,annots=False).samples)for x in (u,v)]
   assert texts[0]==texts[1] and ink[0]==ink[1],(n,texts[0]==texts[1],ink)
   origin=list(links(u));now=list(links(v))
   group=[line.strip() for line in texts[1].splitlines() if line.strip()in names]
   assert len(group)==sum(bool(l[2]) for l in now)
   for i,(x,y) in enumerate(zip(origin,now,strict=True),1):
    assert x==y,(n,i,x,y)
    assert (y[0]==4 and y[2].startswith('figure.') and 0<y[3]<=len(c))or(y[0]==2 and y[6]!=sha(b''))
    actions.append([n,i,'photo' if y[2]else 'external',y[2],y[3]or '',y[6]if not y[2] else '',','.join(map(str,y[1])),sha(json.dumps(y).encode())])
   seen+=group
   pagechecks.append([n,', '.join(group),sha(texts[1].encode()),ink[1],len(now)])
 assert seen==names and len(actions)==(30 if t=='debug'else 26)
 dump(out/(t+'_CREDITS.tsv'),'page subjects text_sha256 rgb144_sha256 links'.split(),pagechecks)
 dump(out/(t+'_CREDIT_ACTIONS.tsv'),'page ordinal kind figure target_page uri_sha256 rectangle exact_action_sha256'.split(),actions)
 info=dict(target=t,phase=phase,previous=digest(prev),current=digest(dest),credit_list_sha256=digest(new),credit_entries=len(seen),pages=pages,links=len(actions),photo_page_links=11,identical_text=True,identical_pixels_144=True,identical_rectangles_and_actions=True)
 (out/(t+'_CREDITS.json')).write_text(json.dumps(info,indent=2)+'\n')
 print(t,phase,'credits and annotations verified',len(seen),len(actions))
if __name__=='__main__':verify(*sys.argv[1:3])
