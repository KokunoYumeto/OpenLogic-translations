# SPDX-License-Identifier: MIT
from events import *
p=D/'ps';l=R/'releases/ps'
s=obj(l/'DRYRUN_SUMMARY.json')
assert s['publication']['status']=='NOT RUN' and all(s[k] for k in ('pdf_final','gates_green','final'))
h=s['hub']
assert h['pass'] and h['card_only']['pass'] and h['simulated']['pass']
assert h['base_commit'].startswith('a5d32002')
patch=l/'hub/HUB.patch'
assert sha(patch)==h['patch_sha256']
u=[x for x in patch.read_text().splitlines() if x.startswith('diff --git')]
assert len(u)==1 and u[0].endswith(' b/catalogue/legacy/openlogic-ps-arab-pk.json')
v=read(l/'PAGE_RECORDS_debug.tsv')
assert len(v)==829 and all(r['verdict']=='pass'for r in v)
add('close-ps-reopen-debug','ps','resolve CP09 ps-reopen-debug','diagnostic 678, 694 and changed pages','releases/ps/PAGE_RECORDS_debug.tsv '+sha(l/'PAGE_RECORDS_debug.tsv'),'All 829 physical pages have a passing observation. The two named pages were inspected and the seven numbered implications have verified glyph and link order on their current pages.')
add('close-ps-hub','ps','resolve CP09 ps-hub','legacy card on a5d32002','releases/ps/hub/HUB.patch '+sha(patch),'The only patched file is catalogue/legacy/openlogic-ps-arab-pk.json. The original validator passed on the card and the local projection. The comparison files stay separate. A one-byte size discrepancy was rejected.')
add('close-ps-package','ps','resolve CP09 ps-package',s['tag'],'releases/ps/DRYRUN_SUMMARY.json '+sha(l/'DRYRUN_SUMMARY.json'),'The new offline stage replaces the withdrawn preview. All four readers, the 24-entry register, the verified source inventory and the recursive gate are attached to the new stage commit '+s['commit_sha']+'.')
for t in ('complete','debug'):
 r=read(p/t/'LINK_PLAN_IDENTITY.tsv')
 assert len(r)==2 and r[0]['proposed_rectangles_sha256']==r[1]['proposed_rectangles_sha256']
 add('link-pair-'+t,'ps','serial versus distributed link decisions',t,f'records/ps/{t}/LINK_PLAN_IDENTITY.tsv '+r[0]['proposed_rectangles_sha256'],f"The same {r[1]['link_pieces']} proposals were computed for {r[1]['glyphs']} glyphs. Only content streams {r[1]['pages_with_different_content_streams']} changed with the proof clearance adjustment.")
