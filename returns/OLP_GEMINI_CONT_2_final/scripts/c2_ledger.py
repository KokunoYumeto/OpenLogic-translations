# SPDX-License-Identifier: MIT
"""Append the individual receipts as the production results become available."""
from events import *
def tools():
 p=D/'toolchain'
 v=read(p/'VERIFICATION.tsv')
 assert len(v)==63
 for j,r in enumerate(v,1):
  assert r['result']=='pass'
  if r['kind']=='regenerated_format':
   add(f'tool-{j}','shared','local format generation',r['name'],'records/toolchain/VERIFICATION.tsv line '+str(j+1),f"The local TeX format {r['name']} was regenerated from the pinned inputs. Its new digest is {r['actual_sha256']}. The CP09 dump has its own identity.")
   continue
  assert r['actual_sha256']==r['prior_sha256']
  add(f'tool-{j}','shared','pinned '+r['kind'],r['name'],'records/toolchain/VERIFICATION.tsv line '+str(j+1),f"The digest {r['actual_sha256']} identifies {r['name']} in both the restored setup and the pinned comparison.")
 for j,r in enumerate(read(p/'MAP_REPLAY.tsv'),1):
  assert r['active_commands_sha256']==r['second_root_commands_sha256'] and r['result']=='pass'
  add(f'map-{j}','shared','generated commands',r['path'],'records/toolchain/MAP_REPLAY.tsv line '+str(j+1),f"Two fresh locations gave identical bodies with {r['commands']} active commands in {r['path']}. Only comments on lines {r['differing_comment_lines']} differed. CP09 preserved hashes but no map bodies.")
 z=read(p/'FONT_RESTORE_ps.tsv')
 assert len(z)==298 and sum(t['result']=='pass' for t in z)==290
 add('fonts-old','ps','restored source font files','four target inventories','records/toolchain/FONT_RESTORE_ps.tsv '+sha(p/'FONT_RESTORE_ps.tsv'),'290 pinned font and metric rows agree by digest and length. The remaining eight entries are two generated maps per job, separately tested under two roots.')
def registers():
 p=D/'ps';q=p/'proposals'
 a=read(q/'CARRIED_EDITS.tsv')
 b=R/'releases/ps/repo/PROPOSED_CORRECTIONS_CARRIED.tsv'
 assert len(a)==len(read(b))==24 and len({r['file'] for r in a})==20
 for r in a:
  add('proposal-'+r['entry'],'ps','carried '+r['proposal'],r['file']+' '+r['ps_lines'],'records/ps/proposals/CARRIED_EDITS.tsv entry '+r['entry']+', English '+r['en_lines']+', edition '+r['ps_sha256'],r['reason'],kind=review)
 for r in read(q/'REASON_ADDENDUM.tsv'):
  add('amend-'+r['prior_statement'],'ps','prior observation corrected',r['file']+' '+r['ps_lines'],'records/ps/proposals/REASON_ADDENDUM.tsv '+r['prior_statement']+' '+r['passage_sha256'],r['clarification'],'finding',review)
 w=read(q/'SOURCE_WINDOWS.tsv')
 assert len(w)==2511 and len(read(q/'HISTORICAL_ACTIONS.tsv'))==626
 add('proposal-pairs','ps','source and proposal alignment','final register and full historical index','records/ps/proposals/PASHTO_REVIEW.md, SOURCE_WINDOWS.tsv and HISTORICAL_ACTIONS.tsv','2,509 paired source windows match. Hunk 391-02 references an absent file and 392-01 a documentation pointer. The 626 older actions are locators, while the register cites only present readings.',kind=carry)
 add('proposal-scope','ps','proposal classification under revised rule','PR 470 through 484 and errata','releases/ps/repo/PROPOSED_CORRECTIONS_CARRIED.tsv '+sha(b),f"The register preserves {len(a)} passages with {len(set(r['proposal'] for r in a))} distinct proposal references across 20 files. Earlier reversals remain in place.",kind=review)
 c=obj(p/'attribution/SUMMARY.json')
 assert c['residual_hits']==c['unresolved_credit_settings']==0
 add('credit','ps','in_041 section 2 and in_044','Pashto attribution','records/ps/attribution/SUMMARY.json, SETTINGS.tsv, SOURCES.tsv and CURRENT_SWEEP.tsv',f"The {c['provenance_records_checked']} original Pashto records identify the translation stages. All {c['checked_current_document_occurrences']} current occurrences matched, with no stale wording in {c['current_text_files']} current text files or unexplained setting.")
 s=obj(p/'layout_ps/SUMMARY.json')
 t=s['post_layout_result'];assert t==s['updated_layout_result'] and t['mismatches']==0
 add('layout','ps','two layout routes','final overlay and refreshed migration','records/ps/layout_ps/SUMMARY.json '+sha(p/'layout_ps/SUMMARY.json'),f"Both routes produced {t['files']} files and the digest {t['tree_sha256']}. The test of the earlier migration binds 34 missing historical support preimages to supplied versions. The release itself is relative to the complete submitted tree.")
def pages(ed,t):
 l=R/'releases'/ed;b=l/'builds'/t
 g=obj(b/'GATES.json')
 h=read(l/f'PAGE_RECORDS_{t}.tsv')
 assert len(h)==g['pages'] and g['automatic_gate'] and sha(b/g['pdf'])==g['pdf_sha256']
 for n,r in enumerate(h,1):
  assert n==int(r['page']) and g['pdf_sha256']==r['pdf_sha256'] and r['verdict']=='pass'
  assert r['image_sha256']==sha(b/'view'/f'{n:04d}.png')
  add(f'page-{t}-{n}',ed,'image and physical page review',t+' '+str(n),f"releases/{ed}/PAGE_RECORDS_{t}.tsv page {n}, "+r['image_sha256'],r['observations'],kind=carry)
 add('reader-'+t,ed,'production log and final PDF',g['pdf'],f"releases/{ed}/builds/{t}/GATES.json and PAGE_HEALTH.tsv, "+g['pdf_sha256'],f"All {len(h)} pages have ink, defined glyphs, intact link ownership and no raw marker. The largest box excess in the producing log was {g['max_pt']} pt. No TeX error, missing character, reference, citation or label failure.")
def release(ed):
 l=R/'releases'/ed
 s=obj(l/'DRYRUN_SUMMARY.json')
 assert s['local_only'] and s['final'] and s['asset_gate']['result']=='pass' and s['hub']['pass']
 for i,a in enumerate(s['assets']+[s['release_notes']],1):
  f=(l if a==s['release_notes'] else l/'assets')/a['name']
  assert f.stat().st_size==a['bytes'] and sha(f)==a['sha256']
  add(f'asset-{i}',ed,'in_037 recursive scan',a['name'],f"releases/{ed}/asset_gate/ASSETS.tsv, "+a['sha256'],f"The {a['bytes']:,} bytes in {a['name']} match the stage. The scan covers the entire asset and each nested member with no prohibited address, local path, removed record link or active metadata field.")
 add('commit',ed,'offline repository and publication inventory',s['tag'],f"releases/{ed}/DRYRUN_SUMMARY.json, FILE_LIST.tsv "+s['file_list_sha256'],f"The source archive at local child {s['commit_sha']} agreed entry by entry with all {s['tracked_files']:,} paths. Use the delta of {s['delta_entries']} paths on {s['base_commit']} for publication.")
 add('hub',ed,'hub diff and validation','local release preview',f'releases/{ed}/hub and DRYRUN_SUMMARY.json',s['tag']+' passed the local preview against staged asset sizes and hashes. Live retrieval remains a publication step.')
 assert s['publication']['status']=='NOT RUN'
 add('remote',ed,'publication scope',s['tag'],f'releases/{ed}/DRYRUN_SUMMARY.json publication',s['publication']['reason'],'finding')
if __name__=='__main__':
 for name in sys.argv[1:]:
  op,*args=name.split('/')
  globals()[op](*args)
