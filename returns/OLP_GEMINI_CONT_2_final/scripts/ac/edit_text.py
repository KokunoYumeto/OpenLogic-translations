# SPDX-License-Identifier: MIT
"""Splice individually adjudicated passages against the submitted classical Arabic version."""
import sys
sys.path.insert(0,'run/scripts')
from events import *
T=Path('work/locale/ar-classical');B=Path('trees/ar-classical');E=Path('trees/en')
edits=collections.defaultdict(list)
def replace(key,name,lo,hi,enfirst,enlast,new,why,kind='missing accepted passage'):
 edits['content/'+name+'.tex'].append((lo,hi,enfirst,enlast,new,why,kind,'ac-'+key))
def apply():
 tab=R/'REPAIR.tsv'
 known={r['id']:r for r in read(tab)}
 for name,data in edits.items():
  raw=(B/name).read_bytes()
  x=raw.splitlines(keepends=True)
  english=(E/name).read_text().splitlines()
  for lo,hi,enfirst,enlast,new,why,kind,key in sorted(data,reverse=True):
   excerpt='\n'.join(english[enfirst-1:enlast])
   oldtext=b''.join(x[lo-1:hi]).decode()
   eol='\r\n'if oldtext.endswith('\r\n')else'\n'
   before=oldtext.replace('\r\n','\n').rstrip('\n')
   assert before!=new and enlast<=len(english)
   desc='a699128f '+name+' '+str(enfirst)+'–'+str(enlast)+', initial classical Arabic '+str(lo)+'–'+str(hi)
   row=[key,'ar-classical',name,str(lo),excerpt,before,new,kind,why,desc,str(enfirst)+'–'+str(enlast)]
   if key not in known:
    with tab.open('a',newline='')as o:csv.writer(o,delimiter='\t').writerow(row)
   else:assert list(known[key].values())==row
   x[lo-1:hi]=[(new.replace('\n',eol)+eol).encode()]if new else []
   add(key,'ar-classical','accepted text repair',name+' '+str(lo),'REPAIR.tsv '+key+' and '+desc,why,kind=review)
  final=b''.join(x)
  assert (T/name).read_bytes()in [raw,final] or '--extend' in sys.argv
  (T/name).write_bytes(final)
  print(name,len(data),sha(T/name))
def rootpart():
 replace('root-0685','content',45,45,66,66,r'\olimport[proof-theory]{proof-theory}','The main contents went straight from set theory to methods. Explicitly import the existing proof-theory part between them so it is reached by the ordinary contents rather than the remainder mechanism.','missing import')
if __name__=='__main__':
 rootpart()
 apply()
