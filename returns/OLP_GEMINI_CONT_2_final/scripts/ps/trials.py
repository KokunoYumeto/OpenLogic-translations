# SPDX-License-Identifier: MIT
"""Keep a durable trial record while excluded build outputs remain regenerable."""
from edits import *
p=D/'TRIALS.tsv'
cases=[
 ('psprobe4','debug','pass','After removing the forced break the first diagnostic pass gave 815 pages and a maximum excess of 0.87598 pt. This trial predates the last textual corrections.'),
 ('psoldref','complete','fail','On the reference pass 16 instances of معادله appeared in the Latin table font. The 96 missing letters occurred where a reference expanded inside a derivation.'),
 ('psoldref','debug','fail','The diagnostic run was interrupted with eight resolved instances of the Pashto equation label in Pagella and 48 missing letters.'),
 ('psbadaux','complete','fail','The unfinished contents entry for proposition 11.18 in the interrupted main pass could not be reused. Discard the incomplete auxiliary data.'),
 ('psbadaux','debug','fail','The diagnostic theorem-list entry ended inside a write command from the interrupted run. Restart the diagnostic job in an empty target directory.')]
rows=read(p)
for branch,t,status,reason in cases:
 i=branch+'-'+t
 f=Path(branch,t,'console')
 if any(x['id']==i for x in rows):continue
 rows.append(dict(id=i,target=t+' trial',result=status,reason=reason+' Console SHA-256 '+digest(f)+'.'))
dump(p,list(rows[0]),[list(x.values()) for x in rows])
