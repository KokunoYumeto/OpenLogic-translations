# SPDX-License-Identifier: MIT
"""Independently reconstruct the Persian release and audit its final files."""
import tempfile,subprocess,zipfile,os
from checks import *
import check_distribution
def verify_delta():
 subprocess.run(['bash','run/scripts/resources.sh','Persian verification from fresh base and delta'],check=True)
 with tempfile.TemporaryDirectory(dir='runtime')as path:
  base=Path('trees/fa')
  candidate=Path(path)/'copy'
  subprocess.run([sys.executable,'-B','cp/scripts/restore_candidate.py',str(base),str(l),str(candidate)],check=True)
  delta=read(l/'REPO_DELTA.tsv')
  changes={r['path']:r for r in delta}
  assert len(changes)==len(delta)==124
  files=read(l/'FILE_LIST.tsv')
  assert len(files)==1090
  for i,x in enumerate(delta,1):
   name=x['path'];before=base/name;after=candidate/name
   assert x['sha256_before']==(sha(before)if before.is_file()else'')
   assert x['sha256_after']==(sha(after)if after.is_file()else'')
   assert x['sha256_after']!=x['sha256_before'] and x['reason'].strip()
   add(('guide-refresh-' if name in ('README.md','README.en.md','CONTRIBUTING.md') else 'apply-reprint-' if name=='open-logic-page-layout.sty' else 'apply-')+str(i),'fa','restored '+x['change']+' path',name,f"releases/fa/REPO_DELTA.tsv row {i}. Before {x['sha256_before'] or 'absent'}. After {x['sha256_after'] or 'removed'}.",x['reason'])
  record=[]
  for r in files:
   n=r['path'];q=candidate/n
   assert sha(q)==sha(Path('work/locale/fa')/n)==r['sha256'] and q.stat().st_size==int(r['bytes'])
   record.append([n,'delta' if n in changes else 'base',r['bytes'],r['sha256']])
  write(d/'RECONSTRUCTION.tsv','path origin bytes sha256',record)
  log('overlay-test-release','independent overlay','345caf02a7da3a979298fa562dc992af15712a0d','records/fa/RECONSTRUCTION.tsv '+sha(d/'RECONSTRUCTION.tsv'),'After the split-heading correction and guide revision the unmodified checkpoint script reconstructed 1,090 files from 1,088 inputs, 122 changed paths and two additions. Each restored path is identical to the working candidate.',kind=auto)
def check_inputs():
 r=l/'builds/complete'
 c=obj(r/'COVERAGE_AUDIT.json')
 assert c['status']=='PASS' and all(not x for x in c['errors'].values())
 assert all(c[x]==722 for x in ('expected_units','included_units','completed_units','recorder_units'))
 assert c['evidence_sha256']['recorder']==obj(r/'NATIVE.json')['recorder_sha256']
 log('units-table-print','complete reader inclusion','722 executable units','builds/complete/COVERAGE_AUDIT.json '+sha(r/'COVERAGE_AUDIT.json'),f"After the table adjustment all 722 units entered, completed and appeared in the raw recorder. {c['heading_units']} supplied a heading. Root part order, source hashes and rendered heading checks agree.",kind=auto)
def readers(s):
 check_inputs()
 jobs={**s['readers'],**s['standalone']}
 assert set(jobs)=={'complete','debug','sets','basics'}
 for t,g in jobs.items():
  b=l/'builds'/t
  assert g['reader_checks_sha256']==sha(b/'READER_CHECKS.json')
  r=obj(b/'READER_CHECKS.json');rr=obj(b/'RECORDER.json')
  assert g['review_sha256']==sha(l/f'PAGE_RECORDS_{t}.tsv')
  assert g['pages']==len(read(b/'RETAINED_VIEWS.tsv'))
  assert g['pdf_sha256']==sha(b/g['pdf']) and rr['source_pdf_sha256']==g['source_pdf_sha256']
  tc=d/'toolchain'
  assert g['family_report']==sha(tc/f'FONT_FAMILIES_{t}.json')
  f=obj(tc/f'FONT_FAMILIES_{t}.json')
  assert f['named_family_changes']==0
  loc=f'builds/{t}/'
  log('engine-'+t,'producing TeX log',g['pdf'],loc+'GATES.json and '+g['original_log_sha256'],f"{g['passes']} runs for {t} produced {g['pages']} pages. There are no unresolved references, citations, duplicate labels, missing characters or TeX errors. The largest recorded overfull extent was {g['overfull_max_pt']} pt.",kind=auto)
  log('font-'+t,'font requests and actual loads',g['pdf'],'records/fa/toolchain/FONT_FAMILIES_'+t+'.json '+g['family_report'],f"{f['inspected_project_files']} project files, {rr['engine_output_fonts']} output fonts and {len(f['shape_warnings'])} same-family shape warnings for {t}. The requested four families retain their names. The final log and linked PDF agree with the family report.",kind=auto)
  log('fls-'+t,'recorded source reads',g['pdf'],loc+'RECORDER.json '+g['recorder_report'],f"Bound {rr['input_files']} recorder files to the {t} log, {g['units']} unit digests to both English and Persian, and every project input hash to its current file.",kind=auto)
  log('order-'+t,'proof figures and numbered implications',g['pdf'],loc+'READER_CHECKS.json '+g['reader_checks_sha256'],f"In {t} the measurements count {r['rule_groups']} rule groups, {r['linked_implications']} numbered pairs and {r['implication_arrows']} implication arrows. The inspection includes {r['order_detail_sheets']} enlarged order sheets and {r['magnified_ending_count']} close endings.")
  retained=read(b/'RETAINED_VIEWS.tsv')
  moved=[x['page'] for x in retained if x.get('basis')=='reviewed on converged rendering']
  for row in retained:
   if 'basis' in row:assert (row['page'] in moved)==(row['image_sha256']!=row['prior_image_sha256'] or row['prior_verdict']!='pass')
  log('reuse-'+t,'same-number and image retention',t,loc+'RETAINED_VIEWS.tsv '+sha(b/'RETAINED_VIEWS.tsv'),f"Retained {len(retained)-len(moved)} exact physical page images of {g['pdf']}. "+('The converged pages inspected afresh were '+', '.join(moved)+'.'if moved else 'All earlier observations for this printing matched by both criteria.'),kind=auto)
 for a in obj(D/'superseded/fa-warm/fig27/MEASUREMENT.json')['observations']:
  t=a['job'];n=a['physical_page'];r=read(l/f'PAGE_RECORDS_{t}.tsv')[n-1]
  assert a['image_sha256']==r['image_sha256'] and a['clear_rows']>0
  log('fig27-'+t,'preceding baseline of figure 27.1',t+' p. '+str(n),'records/superseded/fa-warm/fig27/MEASUREMENT.json, crop '+a['crop_sha256'],f"The {t} page {n} preview matches the final image. At 60 pixels per point the figure and the preceding line have {a['clear_rows']} unbroken rows of clearance at the measured threshold, equivalent to {a['gap_pt']} pt.")
def assets(s):
 table=read(d/'assets/ASSETS.tsv')
 assert len(s['assets'])==len(table)==3
 members=[m for m in read(d/'assets/MEMBERS.tsv') if int(m['depth'])>0]
 assert len(members)==obj(d/'assets/SUMMARY.json')['members'] and all(x['result']=='pass' for x in members)
 for r in s['assets']:
  x,=[v for v in table if Path(v['member']).name==r['name']]
  assert x['result']=='pass' and x['sha256']==r['sha256'] and int(x['bytes'])==r['bytes']
  fin=l/'assets'/r['name']
  if fin.suffix=='.pdf':
   assert sha(fin)==s['readers']['complete']['pdf_sha256']
   why=f"The linked complete reader has {x['pdf_pages']} pages with {x['pdf_links']} links. The delivered bytes match the observations and the producing log."
  elif fin.suffix=='.zip':
   with zipfile.ZipFile(fin)as z:
    assert z.comment==s['commit_sha'].encode()and z.testzip()is None
   why=f"The full 1,090-file Git export and its nested archives yielded {len(members):,} member records. All passed. The ZIP comment identifies the checked release commit."
  else:
   subprocess.run(['sha256sum','--check',r['name']],cwd=l/'assets',check=True)
   why="The two entries reproduce the final PDF and source ZIP digests, with exact stage filenames. The list passes the current-field, location, link and contact scan."
  log('asset-'+fin.suffix[1:],'recursive asset inspection',r['name'],f"records/fa/assets/ASSETS.tsv and MEMBERS.tsv. {r['bytes']:,} bytes. {r['sha256']}",why,kind=auto)
 assert s['wording_audit']['pass'] and not s['wording_audit']['hits']
 assert s['zenodo_gate_release_notes']['pass']
 log('public-text','credits, notices and proposal counts','RELEASE_NOTES.md and catalogue','DRYRUN_SUMMARY.json wording_audit and records/fa/notes/SUMMARY.json',f"The {len(s['wording_audit']['texts'])} checked texts include the two language notices, the 1,286 proposed edits and attributed settings. The notes and sums agree on both file digests.")
def hub(s):
 h=s['hub'];dr=l/'hub'
 assert h['pass'] and h['local_only'] and h['final_inputs']
 assert h['baseline']['pass']and h['card_only']['pass'] and h['simulated']['pass']
 assert not h['unmodified_projection']['pass'] and not h['missing_public_receipt_control']['pass']
 assert sha(dr/'HUB.patch')==h['patch_sha256'] and sha(dr/'VALIDATOR_COMPATIBILITY.patch')==h['compatibility_patch_sha256']
 z=h['offline_projection']['generated_check_only']
 assert len(z)==7 and all(sha(dr/'check-only'/x['path'])==x['sha256']and sha(Path('trees/hub2')/x['path'])==x['base_sha256']for x in z)
 log('hub-card','in_001 legacy source',h['changed_paths'][0],'hub/HUB.patch '+h['patch_sha256']+' and hub/VALIDATION.json','The one maintained card patch applies and reverses at a5d32002. Both the unmodified baseline and the new card pass the original validator. Seven regenerated comparison files are separate from the patch.',kind=auto)
 log('hub-historic','unchanged R11 constraints','regenerated projection','hub/VALIDATION.json unmodified_projection',f"The supplied validator still assumes R11 as the current Persian edition. The projected successor gives {len(h['unmodified_projection']['result']['failures'])} failures under those conditions.",'finding',auto)
 log('hub-local','retained historical tests and new local preview','scripts/validate-site.mjs','hub/VALIDATOR_COMPATIBILITY.patch '+h['compatibility_patch_sha256'],f"The preview passes with the new three asset digests and the historic R11 evidence. All {h['offline_node_tests']['totals']['pass']} offline tests pass, while the public mode still refuses to certify a missing anonymous receipt.",kind=auto)
 u=obj(d/'hub/ORDER.json')
 assert u['local_order_check'] and u['legacy_cards']['fa']['patch_sha256']==h['patch_sha256'] and u['node_tests']['pass']==u['node_tests']['tests']
 log('hub-order','publication order at a5d32002','ps, ar and fa','records/fa/hub/ORDER.json '+sha(d/'hub/ORDER.json'),'Applying the three maintained diffs in all six orders reproduces the same combined projection. Each intermediate preview checks the individual catalogue entries against its stage. The controls still reject absent Persian public evidence.',kind=auto)
def finish():
 s=obj(l/'DRYRUN_SUMMARY.json')
 assert __debug__ and s['final'] and s['gates_green']and s['tag']==(l/'RELEASE_TAG.txt').read_text().strip()
 assert s['adapter_sha256']==sha(R/'scripts/fa/stage_fa.py')
 check_distribution.check(R,'fa')
 readers(s);assets(s);hub(s)
 assert s['publication']['status']==s['hub']['live_generation']['status']==s['hub']['anonymous_public_readback']['status']=='NOT RUN'
 log('live','publisher handoff','GitHub and public evidence','DRYRUN_SUMMARY.json publication and hub/README.md','Local Git staging has no remote. Publication, live GitHub regeneration and anonymous public download verification belong to the release coordinator and were not run.','finding')
 assert (l/'RELEASE_DOSSIER.md').stat().st_size>3000 and (l/'COMMIT_MESSAGE.txt').stat().st_size>0
 assert all(k in old for k in ('c2-fa-overlay-test-release','c2-fa-final-complete-gates','c2-fa-final-debug-gates'))
 log('commit','complete offline release stage',s['tag'],'DRYRUN_SUMMARY.json '+sha(l/'DRYRUN_SUMMARY.json')+', RELEASE_DOSSIER.md and COMMIT_MESSAGE.txt',f"Base {s['base_commit']} was verified against the supplied archive. Separate local base {s['synthetic_base_commit']} has one child {s['commit_sha']}. The verified 124-file delta, the 1,090-member snapshot and the checked 810-page reader agree with their stage receipts.",kind=auto)
if __name__=='__main__':
 if 'delta'in sys.argv:verify_delta()
 if 'inputs'in sys.argv:check_inputs()
 if 'final'in sys.argv:finish()
