# SPDX-License-Identifier: MIT
"""Recheck late diagnostic passes independently of whether latexmk requests an additional pass."""
from trials_more import capture_debug,path
from bibliography import *
def late(n):
 p=next(Path('ar_temp','pass'+str(n),'debug').glob('*.pdf'))
 assert Path('ar_temp/shell/debug/console-session').read_text(errors='replace').count("of rule 'lualatex'")>n
 d=path/('ar-pass'+str(n))/'debug'
 capture_debug(n)
 check(p,p,d,True)
if __name__=='__main__':late(int(sys.argv[1]))
def register(add):
 for n in range(4,10):
  d=path/('ar-pass'+str(n))/'debug'
  if not (d/'BIBLIOGRAPHY.json').exists():continue
  s=json.loads((d/'BIBLIOGRAPHY.json').read_text())
  assert not s['missing_clicks'] and not s['natbib_warnings']
  add('bib-debug-stage'+str(n),'internal bibliography actions',f'diagnostic pass {n}','pass',str(d.relative_to(R))+'/BIBLIOGRAPHY.tsv '+s['pdf_sha256'],f"On pass {n} all {s['entries']} keys gained active references. The {s['rectangles']} native citation areas address the actual bibliography pages.")
  old=next((path/('ar-pass'+str(n-1))/'debug').glob('*.aux'))
  new=next(d.glob('*.aux'))
  a=old.read_text().splitlines();b=new.read_text().splitlines()
  changes=[]
  for i,(x,y) in enumerate(zip(a,b,strict=True),1):
   if x==y:continue
   assert x.split('{')[0]==y.split('{')[0]
   changes.append([i,y.split('{')[0],hashlib.sha256(x.encode()).hexdigest(),hashlib.sha256(y.encode()).hexdigest()])
  assert all(r[1].startswith(('\\zref','\\OLPMarginMetricVTwo')) for r in changes)
  dump(d/'CHANGED_AUX.tsv','line control old_row_sha256 new_row_sha256'.split(),changes)
  add('changes-debug-stage'+str(n),'diagnostic auxiliary changes',f'passes {n-1} and {n}','finding',str(d.relative_to(R))+'/CHANGED_AUX.tsv '+digest(new),f"Between diagnostic passes {n-1} and {n}, {len(changes)} of {len(b)} lines in the auxiliary file changed. They all describe stored positions or margin offsets.")
