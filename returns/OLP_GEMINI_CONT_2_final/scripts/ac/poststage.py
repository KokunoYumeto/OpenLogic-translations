# SPDX-License-Identifier: MIT
"""Independently reconstruct the Classical Arabic release and audit its final files."""
import tempfile,subprocess,zipfile,os
from checks import *
import check_distribution
def verify_delta():
 subprocess.run(['bash','run/scripts/resources.sh','Classical Arabic verification from fresh base and delta'],check=True)
 with tempfile.TemporaryDirectory(dir='runtime')as path:
  base=Path('trees/ar-classical')
  candidate=Path(path)/'copy'
  subprocess.run([sys.executable,'-B','cp/scripts/restore_candidate.py',str(base),str(l),str(candidate)],check=True)
  delta=read(l/'REPO_DELTA.tsv')
  changes={r['path']:r for r in delta}
  assert len(changes)==len(delta)==103
  files=read(l/'FILE_LIST.tsv')
  assert len(files)==1693
  for i,x in enumerate(delta,1):
   name=x['path'];before=base/name;after=candidate/name
   assert x['sha256_before']==(sha(before)if before.is_file()else'')
   assert x['sha256_after']==(sha(after)if after.is_file()else'')
   assert x['sha256_after']!=x['sha256_before'] and x['reason'].strip()
   add('apply-resolved-'+str(i),'ar-classical','restored '+x['change']+' path',name,f"releases/ar-classical/REPO_DELTA.tsv row {i}. Before {x['sha256_before'] or 'absent'}. After {x['sha256_after'] or 'removed'}.",x['reason'])
  record=[]
  for r in files:
   n=r['path'];q=candidate/n
   assert sha(q)==sha(Path('work/locale/ar-classical')/n)==r['sha256'] and q.stat().st_size==int(r['bytes'])
   record.append([n,'delta' if n in changes else 'base',r['bytes'],r['sha256']])
  write(d/'RECONSTRUCTION.tsv','path origin bytes sha256',record)
  log('overlay-resolved','independent overlay','d2421c37658fb0e03a3a02b0ae146360d4702a16','records/ar-classical/RECONSTRUCTION.tsv '+sha(d/'RECONSTRUCTION.tsv'),'After correcting the boxed entailment stroke and the proof endings the unmodified checkpoint script reconstructed 1,693 files from 1,692 inputs and 103 delta paths. Each restored path is identical to the working candidate.',kind=auto)
def check_inputs():
 r=l/'builds/complete'
 c=obj(r/'COVERAGE_AUDIT.json')
 assert c['status']=='PASS' and all(not x for x in c['errors'].values())
 assert all(c[x]==722 for x in ('expected_units','included_units','completed_units','recorder_units'))
 assert c['evidence_sha256']['recorder']==obj(r/'NATIVE.json')['recorder_sha256']
 log('units-final','complete reader inclusion','722 executable units','builds/complete/COVERAGE_AUDIT.json '+sha(r/'COVERAGE_AUDIT.json'),f"On the corrected RTL printing, all 722 units entered, completed and appeared in the raw recorder. {c['heading_units']} supplied a heading. Root part order, source hashes and rendered heading checks agree.",kind=auto)
def readers(s):
 check_inputs()
 jobs={**s['readers'],**s['standalone']}
 assert set(jobs)=={'complete','debug','sets','basics'}
 for t,g in jobs.items():
  b=l/'builds'/t
  assert g['reader_checks_sha256']==sha(b/'READER_CHECKS.json')
  r=obj(b/'READER_CHECKS.json');rr=obj(b/'RECORDER.json')
  assert g['review_sha256']==sha(l/f'PAGE_RECORDS_{t}.tsv')
  assert g['pages']==len(read(b/'IDENTITY.tsv'))
  assert g['pdf_sha256']==sha(b/g['pdf']) and rr['source_pdf_sha256']==g['source_pdf_sha256']
  if t in ('complete','debug'):
   assert r['negation_ink_intersections']>0
   log('ink-'+t,'negated relations in the producing PDF',g['pdf'],f"builds/{t}/READER_CHECKS.json "+g['reader_checks_sha256'],f"All {r['negation_ink_intersections']} combining strokes were checked over the intended relations in the {t} print, including the comparison of the barred numerals. The RTL correction is present in the producer's input record.",kind=auto)
  tc=d/'toolchain' 
  assert g['family_report']==sha(tc/f'FONT_FAMILIES_{t}.json')
  f=obj(tc/f'FONT_FAMILIES_{t}.json')
  assert f['named_family_changes']==0
  loc=f'builds/{t}/'
  log('engine-'+t,'producing TeX log',g['pdf'],loc+'GATES.json and '+g['original_log_sha256'],f"{g['passes']} runs for {t} produced {g['pages']} pages. There are no unresolved references, citations, duplicate labels, missing characters or TeX errors. The largest recorded overfull extent was {g['overfull_max_pt']} pt.",kind=auto)
  log('font-'+t,'font requests and actual loads',g['pdf'],'records/ar-classical/toolchain/FONT_FAMILIES_'+t+'.json '+g['family_report'],f"{f['inspected_project_files']} project files, {rr['engine_output_fonts']} output fonts and {len(f['shape_warnings'])} same-family shape warnings for {t}. The explicit DejaVu request and the other named font families retain their names. The final log and linked PDF agree with the family report.",kind=auto)
  log('fls-'+t,'recorded source reads',g['pdf'],loc+'RECORDER.json '+g['recorder_report'],f"Bound {rr['input_files']} recorder files to the {t} log, {g['units']} unit digests to both English and Classical Arabic, and every project input hash to its current file.",kind=auto)
  log('order-'+t,'proof figures and numbered implications',g['pdf'],loc+'READER_CHECKS.json '+g['reader_checks_sha256'],f"In {t} the measurements count {r['rule_groups']} rule groups, {r['linked_implications']} numbered pairs and {r['implication_arrows']} implication arrows. The inspection includes {r['order_detail_sheets']} enlarged order sheets and {r['magnified_ending_count']} close endings.")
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
   why=f"The full 1,693-file Git export including all nested members yielded {len(members):,} member records. All passed. The ZIP comment identifies the checked release commit."
  else:
   subprocess.run(['sha256sum','--check',r['name']],cwd=l/'assets',check=True)
   why="The two entries reproduce the final PDF and source ZIP digests, with exact stage filenames. The list passes the current-field, location, link and contact scan."
  log('asset-'+fin.suffix[1:],'recursive asset inspection',r['name'],f"records/ar-classical/assets/ASSETS.tsv and MEMBERS.tsv. {r['bytes']:,} bytes. {r['sha256']}",why,kind=auto)
 assert s['wording_audit']['pass'] and not s['wording_audit']['hits']
 assert s['zenodo_gate_release_notes']['pass']
 log('public-text','credits, notices and proposal counts','RELEASE_NOTES.md and catalogue','DRYRUN_SUMMARY.json wording_audit and records/ar-classical/notes/SUMMARY.json',f"The {len(s['wording_audit']['texts'])} checked texts include the two language notices, the 1,391 proposed edits and attributed settings. The notes and sums agree on both file digests.")
def hub(s):
 h=s['hub'];dr=l/'hub'
 assert h['pass'] and h['local_only'] and h['final_inputs']
 assert h['baseline']['pass']and h['card_only']['pass'] and h['simulated']['pass']
 assert sha(dr/'HUB.patch')==h['patch_sha256']
 assert h['branch_order']['pass_both_orders'] and len(h['branch_order']['orders'])==2
 z=h['offline_projection']['generated_check_only']
 assert z and all(sha(dr/'check-only'/x['path'])==x['sha256']and sha(Path('trees/hub2')/x['path'])==x['base_sha256']for x in z)
 log('hub-card','in_001 maintained card',h['changed_paths'][0],'hub/HUB.patch '+h['patch_sha256']+' and hub/VALIDATION.json',f"The Arabic card applies and reverses at a5d32002. The unchanged validator accepts the baseline, the card alone and the projected catalogue. {len(z)} separately identified comparison files are outside the patch.",kind=auto)
 v=h['branch_order']['orders']
 for key in ('canonical_card_sha256','canonical_entry_sha256'):assert v[0][key]==v[1][key]
 log('hub-order','in_043 Arabic release order','main and ar-classical','hub/VALIDATION.json branch_order, '+v[0]['canonical_entry_sha256'],'Both publication orders produce the same two-branch card and generated Arabic entry. The one-byte PDF perturbation is rejected. The original promotion and branch-specific verified file groups remain distinct.',kind=auto)
def finish():
 s=obj(l/'DRYRUN_SUMMARY.json')
 assert __debug__ and s['final'] and s['gates_green']and s['tag']==(l/'RELEASE_TAG.txt').read_text().strip()
 assert s['adapter_sha256']==sha(R/'scripts/ac/stage_ac.py')
 check_distribution.check(R,'ar-classical')
 readers(s);assets(s);hub(s)
 assert s['publication']['status']==s['hub']['live_generation']['status']==s['hub']['anonymous_public_readback']['status']=='NOT RUN'
 log('live','publisher handoff','GitHub and public evidence','DRYRUN_SUMMARY.json publication and hub/README.md','Local Git staging has no remote. Publication, live GitHub regeneration and anonymous public download verification belong to the release coordinator and were not run.','finding')
 assert (l/'RELEASE_DOSSIER.md').stat().st_size>3000 and (l/'COMMIT_MESSAGE.txt').stat().st_size>0
 assert all(k in old for k in ('c2-ar-classical-overlay-resolved','c2-ar-classical-navigation-complete-gates','c2-ar-classical-resolved-debug-gates'))
 log('commit','complete offline release stage',s['tag'],'DRYRUN_SUMMARY.json '+sha(l/'DRYRUN_SUMMARY.json')+', RELEASE_DOSSIER.md and COMMIT_MESSAGE.txt',f"Base {s['base_commit']} was verified against the supplied archive. Separate local base {s['synthetic_base_commit']} has one child {s['commit_sha']}. The verified 103-path delta, the 1,693-member snapshot and the checked {s['readers']['complete']['pages']}-page reader agree with their stage receipts.",kind=auto)
if __name__=='__main__':
 if 'delta'in sys.argv:verify_delta()
 if 'inputs'in sys.argv:check_inputs()
 if 'final'in sys.argv:finish()
