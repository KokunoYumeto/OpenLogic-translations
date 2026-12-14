# SPDX-License-Identifier: MIT
from events import *
file=Path('depot/OPEN_PR_DIFFS_20261213.zip')
assert file.stat().st_size==210615 and sha(file)=='b1ddea113ce20ab5d2435899e963d2943641a541323eea7915cd24ef86741e6f'
q=Path('src/updated/open_pr_diffs')
v=read(q/'HEADS.tsv')
assert len(v)==15 and all(r['state']=='OPEN'for r in v)
data=[]
for r in v:
 i=r['pr'][1:]
 p=q/f'PR_{i}.diff'
 oldpath=Path('src/open_pr_diffs')/f'pr_{i}.diff'
 data.append([i,r['head'],r['state'],sha(p),sha(oldpath),p.read_text().count('\n@@ ')])
write(D/'TELEGRAM_002.tsv','pr head state sha256 prior_sha256 hunks',data)
add('inbox-002','shared','replacement proposal sources','OPEN_PR_DIFFS_20261213.zip','records/TELEGRAM_002.tsv and input SHA-256 '+sha(file),'Received 002. All fifteen PRs are open. The new source replaces the earlier snapshot for Persian and classical Arabic. Earlier returns in the two staged editions stand as directed.',kind=carry)
for k,t,why in [('475a','primes.tex 15–17','The positive-divisor condition distinguishes division from the integer-multiple definition.'),('475b','machines-computations/introduction.tex 119','The Berlin workshop wording is distinct from the accepted living-room account.'),('482','proof-search/introduction.tex 103','The finite equality-free restriction narrows the original statement about first-order validity.'),('483','propositions-as-types/normalization.tex 40–45','Principal beta redex and beta-normal are narrower terms than redex and normal.')]:
 add('in002-'+k,'shared','additional proposal eligibility',t,'Message 002 section 2 and PR '+k[:3],why+' Retain the proposed form only if already present.',kind=carry)
print(sum(i[-1]for i in data))
