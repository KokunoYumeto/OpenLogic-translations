# SPDX-License-Identifier: MIT
from pathlib import Path
import sys
sys.path.append('run/scripts')
from events import *
ed='ar-classical'
s=D/ed/'structure/base'
b=Path('trees')/ed
def log(i,check,t,file,why,kind=auto,state='pass'):
 add(i,ed,check,t,str(file.relative_to(R))+' '+sha(file),why,state,kind)
j=obj(s/'SUMMARY.json')
a=read(s/'INVENTORY.tsv')
assert len(a)==j['english']==j['classical Arabic']==j['metadata']==722
assert not read(s/'UNPAIRED.tsv')
for r in a:
 assert r['ar_sha256']==sha(b/r['file'])and r['en_sha256']==sha(Path('trees/en')/r['file'])
log('pairs','unmodified snapshot','content and coverage',s/'INVENTORY.tsv','The 722 classical texts match the supplied inventory and each has an English counterpart and a coverage identifier. The English digests are bound to the matching paths.')
links=read(s/'IMPORTS.tsv')
assert all(x['ar_exists']==x['en_exists']=='1' for x in links) and [x['unit'] for x in links if x['ar_count']!=x['en_count']]==['OLP-0685']
assert j['imports']=={'olimport':726,'subfile':8}
log('edges','unmodified reachability','734 uses',s/'IMPORTS.tsv','All 726 imports and eight subfiles have targets in both trees. Only the root proof-theory call is absent. The chapter exists, but the contents list skips from set theory to methods.',state='finding')
assert len(read(s/'IN031.tsv'))==2166
log('first-gaps','source comparison','input before repairs',s/'IN031.tsv','The initial pass isolated 353 formula groups, six label groups and 41 reference groups for contextual and proposal comparison. These counts measure occurrence differences before adjudication.',state='finding')
norm=read(s/'NORMAL_LETTERS.tsv')
assert len(norm)==722 and sum(bool(x['index'])for x in norm)==136 and j['files_flagged']==149
low=[r['file']for r in norm if float(r['normalized_ratio'])<.72 and int(r['en_letters'])>=300]
assert len(low)==4
log('letters','sensitivity to identifier wrappers','149 initially flagged files',s/'NORMAL_LETTERS.tsv','The median falls from 1.24340 to 0.81749 when the identifier type names and numeral wrappers are taken out of the count. All 136 earlier flags remain in scope. The adjustment adds the BHK interpretation and retains three density outliers.',state='finding')
for n,expected in [('PROPOSED_CORRECTIONS_CARRIED.tsv',603),('PROPOSED_CORRECTIONS_CARRIED_DRAFT.tsv',1139)]:
 p=(b if expected==603 else Path('src')/ed)/n
 rows=read(p)
 print(n,len(rows))
 assert len(rows)==expected
 add('initial-register-'+str(expected),ed,'proposal leads',n,'Supplied '+('repository'if expected==603 else 'work archive')+' member, SHA-256 '+sha(p),('The 603 rows named in the guide differ in both structure and coverage from the 1,139 draft records.' if expected==603 else 'The 1,139 draft entries can repeat a single English passage. Each occurrence requires a witness in the current text.'),'finding')
after=s.parent/'after_import/IMPORTS.tsv'
if after.exists():
 assert sha(after)==sha(s/'IMPORTS.tsv') or len(read(after))==len(links)
 assert all(x['ar_count']==x['en_count'] and x['unit'] and x['ar_exists']==x['en_exists']=='1' for x in read(after))
 log('fixed-edges','restored root call','contents line 45',after,'OLP-0685 has one call from the main contents in both trees. All 734 source and destination counts agree after the restoration.')
