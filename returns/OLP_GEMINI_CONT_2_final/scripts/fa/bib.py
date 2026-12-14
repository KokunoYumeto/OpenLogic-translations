# SPDX-License-Identifier: MIT
"""Match the archived bibliography with the accepted input used by the drivers."""
import sys,shutil
sys.path.insert(0,'run/scripts')
from events import *
f='source/bib/open-logic.bib';en=Path('trees/en/bib/open-logic.bib');base=Path('trees/fa')/f;curr=Path('work/locale/fa')/f
before=base.read_text().splitlines();after=en.read_text().splitlines()
assert len(before)==len(after)
notes=[
(664,668,'140','The Stalnaker chapter now uses the collection entry type and the booktitle field for Studies in Logical Theory.'),
(705,706,'141','The Tarski record now gives 1986 and Collected Papers, preserving the citation key.'),
(885,885,'','The retained DOI in the archived copy differed from the Conway paper link in the bibliography the reader loads.'),
(1006,1006,'142','The published year for the Ramsey article in the accepted bibliography is 1926.'),
(1084,1084,'','The updated mathematics history address was not present in the accepted bibliography. Restore its Real_numbers_2.html address in the vendor copy.'),
(1153,1154,'143','The independence article now has volume 50 and the unabridged range 1143–1148.'),
(1162,1163,'144','The consistency paper citation now gives volume 24 and pages 556–557.'),
(1251,1252,'145','The textbook citation now credits Ted Sundstrom and gives the 2013 date.'),
(1277,1277,'146','The proof-writing book title ends with the word Guide in the accepted record.')]
changed={i for i,(a,b)in enumerate(zip(before,after),1)if a!=b}
assert changed=={i for lo,hi,k,_ in notes for i in range(lo,hi+1)if before[i-1]!=after[i-1]}
assert sha(curr) in [sha(base),sha(en)]
shutil.copyfile(en,curr)
tab=R/'REPAIR.tsv';fam=read(tab);seen={r['id'] for r in fam}
for lo,hi,k,note in notes:
 ident='fa-bib-'+str(lo)
 a='\n'.join(before[lo-1:hi]);b='\n'.join(after[lo-1:hi])
 assert a!=b
 ev='bib/open-logic.bib '+str(lo)+'–'+str(hi)+', '+('2b4f9129 hunk '+k if k else 'a699128f entry')
 if ident not in seen:
  with tab.open('a',newline='')as o:csv.writer(o,delimiter='\t').writerow([ident,'fa',f,lo,b,a,b,'accepted bibliography dependency',note,ev,str(lo)+'–'+str(hi)])
 add(ident,'fa','bibliography copy',f+' '+str(lo),'REPAIR.tsv '+ident+' and '+ev,note)
assert sha(curr)==sha(en)
print(len(notes),len(changed),sha(curr))
