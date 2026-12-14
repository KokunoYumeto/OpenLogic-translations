# SPDX-License-Identifier: MIT
"""Match the archived bibliography with the accepted input used by the drivers."""
import sys,shutil
sys.path.insert(0,'run/scripts')
from events import *
f='source/bib/open-logic.bib';en=Path('trees/en/bib/open-logic.bib');base=Path('trees/ar-classical')/f;curr=Path('work/locale/ar-classical')/f
before=base.read_text().splitlines();after=en.read_text().splitlines()
assert len(before)==len(after)
notes=[
(885,885,'','The local chapter DOI replaced the specific Conway document address. The archived classical source must supply the same bibliography as the English tree used by the driver.'),
(1084,1084,'','The copy of the Stevin to Hilbert entry substituted a new host and path for the accepted history address. Restore the address in the English record.')]
changed={i for i,(a,b)in enumerate(zip(before,after),1)if a!=b}
assert changed=={i for lo,hi,k,_ in notes for i in range(lo,hi+1)if before[i-1]!=after[i-1]}
assert sha(curr) in [sha(base),sha(en)]
shutil.copyfile(en,curr)
tab=R/'REPAIR.tsv';fam=read(tab);seen={r['id'] for r in fam}
for lo,hi,k,note in notes:
 ident='ac-bib-'+str(lo)
 a='\n'.join(before[lo-1:hi]);b='\n'.join(after[lo-1:hi])
 assert a!=b
 ev='bib/open-logic.bib '+str(lo)+'–'+str(hi)+', '+('2b4f9129 hunk '+k if k else 'a699128f entry')
 if ident not in seen:
  with tab.open('a',newline='')as o:csv.writer(o,delimiter='\t').writerow([ident,'ar-classical',f,lo,b,a,b,'accepted bibliography dependency',note,ev,str(lo)+'–'+str(hi)])
 add(ident,'ar-classical','bibliography copy',f+' '+str(lo),'REPAIR.tsv '+ident+' and '+ev,note)
assert sha(curr)==sha(en)
print(len(notes),len(changed),sha(curr))
