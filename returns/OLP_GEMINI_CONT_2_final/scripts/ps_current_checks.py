# SPDX-License-Identifier: MIT
from events import *
p=D/'ps';l=R/'releases/ps'
s=obj(p/'layout_ps/SUMMARY.json');t=s['post_layout_result']
assert t==s['updated_layout_result'] and not t['mismatches']
for name in ('REPO_DELTA.tsv','FILE_LIST.tsv'):
 assert s['inputs'][str(l/name)]==sha(l/name)
add('final-layout','ps','post-clearance layout comparison','final repository representation','records/ps/layout_ps/SUMMARY.json '+sha(p/'layout_ps/SUMMARY.json'),f"The two regenerated layout paths agree on all {t['files']} files. The driver adjustment gives the tree digest {t['tree_sha256']}.")
a=read(p/'hunks/DRIVER_BINDING.tsv')
assert len(a)==12
for j,r in enumerate(a,1):
 assert r['release_file_sha256']==sha(Path('work/locale/ps')/r['driver'])
 add('driver-new-'+str(j),'ps','final driver reference',r['table']+' '+r['id'],'records/ps/hunks/DRIVER_BINDING.tsv '+r['span_sha256'],r['driver']+' lines '+r['release_lines']+'. '+r['reason'])
add('reconstruction','ps','fresh directory replay','base plus current overlay','records/ps/RESTORE_CURRENT.log and releases/ps/FILE_LIST.tsv '+sha(l/'FILE_LIST.tsv'),(p/'RESTORE_CURRENT.log').read_text().strip()+' The register also matches the active repository byte for byte.')
a=read(p/'attribution/CURRENT_SWEEP.tsv')
assert all(r['final_in041_hits']=='0'for r in a)
add('final-sweep','ps','post-hook attribution sweep','both drivers and all current files','records/ps/attribution/CURRENT_SWEEP.tsv '+sha(p/'attribution/CURRENT_SWEEP.tsv'),f"The second sweep includes the hook in the two drivers. All {len(a)} active text files meet the wording requirement.")
for r in read(D/'superseded/ps-first/records/debug/DRAFT_TABLES.tsv'):
 assert r['verdict']=='finding'
z=obj(l/'builds/complete/INCLUSION.json')
assert z['status']=='PASS' and z['completed_units']==722
add('final-inclusion','ps','unit inclusion and headings','complete','releases/ps/builds/complete/INCLUSION.csv '+sha(l/'builds/complete/INCLUSION.csv'),f"The final coverage recorder reports completion of all 722 units with {z['heading_units']} required heading units. The manifest's root order holds.")
f=read(R/'ENGLISH_FINDINGS.tsv');prior=read(Path('cp/ENGLISH_FINDINGS.tsv'))
for j,r in enumerate(f[len(prior):],1):
 add('en-slip-'+str(j),'ps','English wording preserved',r['file']+' '+r['lines'],'ENGLISH_FINDINGS.tsv record '+str(len(prior)+j),r['problem'],'finding',review)
