# SPDX-License-Identifier: MIT
"""Arabic continuation ledger. Preserve checkpoint 09 statements as historical evidence."""
from events import *
from c2_ledger import pages
sys.path.insert(0,'run/scripts/ar')
import final_claims as f
p=D/'ar';l=R/'releases/ar';q=Path('work/locale/ar')
def entry(i,c,t,status,ev,why,kind=auto):add(i,'ar',c,t,ev,why,status,kind)
def source():
 import ar_proposals
 count,files,h=ar_proposals.verify()
 assert count==files==13
 for r in read(p/'proposals/CARRIED_EDITS.tsv'):
  add('proposal-'+r['entry'],'ar','retained '+r['proposal'],r['file']+' '+r['ar_lines'],'records/ar/proposals/CARRIED_EDITS.tsv entry '+r['entry']+', English '+r['en_lines']+', errata '+r['errata_record'],r['reason'],kind=review)
 for j,r in enumerate(read(p/'proposals/REASON_ADDENDUM.tsv'),1):
  add('clarification-'+str(j),'ar','prior classification rechecked',r['ledger']+' '+r['key'],'records/ar/proposals/REASON_ADDENDUM.tsv at '+r['file']+' '+r['ar_lines'],r['clarification'],kind=review)
 add('proposals','ar','final-tree comparison','13 retained edits in 13 files','releases/ar/repo/PROPOSED_CORRECTIONS_CARRIED.tsv '+h+' and records/ar/proposals/ARABIC_REVIEW.md','Reconstructed all 13 pairs from their source intervals. The 955 former rows and 1,138 draft entries were checked against 15 open proposals and 1,297 errata. No previously returned passage was put back.',kind=review)
 add('history','ar','accepted history and November decisions','551 changes, 1,565 propagation decisions and 6 errata rows','ENGLISH_HUNKS_ar.tsv and releases/ar/PROPAGATION.tsv, OPEN_PR_HUNKS_ar.tsv, ENGLISH_ERRATA.tsv','390 accepted changes already rendered, 139 outside the translated reading and 22 repaired earlier. Three November decisions and three PR hunks have partial proposal overlap. All 79 formerly uncertain cases have individual decisions. Other historical dispositions are preserved.',kind=carry)
 for t in ('sets','basics'):
  for r in read(D/'superseded/ar-examples'/f'PAGE_RECORDS_{t}.tsv'):
   add('trial-'+t+'-'+r['page'],'ar','first standalone visual inspection',t+' '+r['page'],f"records/superseded/ar-examples/PAGE_RECORDS_{t}.tsv "+r['image_sha256'],r['observations'],r['verdict'],review)
  pages('ar',t)
  g=obj(l/'builds'/t/'GATES.json')
  add('isolated-'+t,'ar','standalone identity and direction',t+' example',f"releases/ar/builds/{t}/INPUTS.tsv, ASCII_UDF.tsv and PAGE_HEALTH.tsv",f"The {t} build has {g['rectangles']} verified link areas and {g['words_scanned']} words checked independently for the undefined identifier. "+('The chapter identifier is visible. Both squares clear the last line of their proof on the left.' if t=='sets' else 'The section has no proof environment. The two empty lists no longer produce headings.'))
 a=Path('ar_temp/restored')
 if a.exists():
  assert a.read_text().strip()=='1230 delta entries applied. 18013 verified files.'
  (p/'RESTORE_CURRENT.log').write_bytes(a.read_bytes())
  script=Path('scripts/restore_candidate.py')
  write(p/'RESTORE_TEST.tsv','script script_sha256 delta_sha256 files inventory_sha256 verdict',[[script,sha(Path('cp')/script),sha(l/'REPO_DELTA.tsv'),18013,sha(l/'FILE_LIST.tsv'),'pass']])
 inventory=f.manifest(l/'FILE_LIST.tsv')
 f.privacy(entry,inventory)
 f.changes(entry,inventory,obj(p/'layout_ar/SUMMARY.json'))
def finish():
 s=obj(l/'DRYRUN_SUMMARY.json')
 result=f.verify()
 assert s['final'] and s['pdfs_final'] and s['gates_green'] and s['publication']['status']=='NOT RUN'
 bm=p/'asset_review'
 rem=read(bm/'MODIFICATIONS.tsv')
 gone=read(bm/'RETIREMENTS.tsv')
 uses=read(bm/'REFERENCES.tsv')
 inputs=read(bm/'BUILD_INPUTS.tsv')
 assert len(rem)==121 and len(gone)==16 and len(inputs)==5
 add('retirements','ar','separate legacy review dependencies','16 historical files','records/ar/asset_review/RETIREMENTS.tsv, REFERENCES.tsv and REVIEW.md',f"The obsolete six PDFs and ten archives are identified by their own evidence. The current jobs use none of them. There are {sum(int(r['hits']) for r in uses)} dated references across {len(uses)} earlier checks and records. The notes identify the prior tree for the September replay.")
 add('lines','ar','historical source and credit preservation','121 corrected files','records/ar/asset_review/MODIFICATIONS.tsv and ASSET_LOCATIONS.tsv',f"The independent comparison checked {sum(int(r['original_lines']) for r in rem):,} lines, including the six decompressed indexes. It verified the {sum(int(r['touched_positions']) for r in rem):,} preimage and replacement pairs without removing the textbook, credit lines or license terms.")
 for row in inputs:
  t=row['job']
  add('inputs-retired-'+t,'ar','historical dependencies in a production build',t,'records/ar/asset_review/BUILD_INPUTS.tsv '+row['recorder_sha256'],f"The final {t} recorder has {row['recorded_inputs']} input records. No name matches any retired file.")
 f.attribution(entry,review,f.manifest(l/'FILE_LIST.tsv'),s['in041'])
 f.package(entry,s,result)
 for t,r in s['readers'].items():
  pages('ar',t)
  add('arrows-'+t,'ar','QED and mathematical order',t,f'releases/ar/builds/{t} and scripts/ar/prooftrees.py',f"The {t} output passed the ending-position and proof checks. The final page images agree with the checked PDF {r['pdf_sha256']}.",kind=review)
 add('commit','ar','offline distribution','main at '+s['base_commit'],'releases/ar/DRYRUN_SUMMARY.json and FILE_LIST.tsv '+s['file_list_sha256'],f"All {s['tracked_files']:,} paths agree with staged commit {s['commit_sha']}. Apply the {s['delta_entries']:,} delta entries to the original working snapshot. The synthetic parent models that snapshot locally.")
 for name,title,where,why in [
  ('build','three LuaLaTeX jobs plus two examples','DRYRUN_SUMMARY.json','All five final producing logs and linked PDFs passed, including the dual profile and standalone tests.'),
  ('pages','two complete readers and diagnostic reader','PAGE_RECORDS_complete.tsv',f"The two complete and one diagnostic reader account for {result['total_pages']:,} inspections, plus seven standalone pages. All changed images and earlier findings were reopened."),
  ('credits','Arabic attribution','RELEASE_NOTES.md','The two guides, contribution instructions, release notes and shared card now distinguish the original translator and the later contributors.'),
  ('assets','four downloads plus notes','asset_gate/SUMMARY.json','All 141 input flags are resolved. Every staged file and nested member has its own scan row.'),
  ('hub','joint Arabic card','hub/HUB.patch','The maintained card alone is patched against a5d32002. Local checks covered both publication orders and reject a lost sibling.'),
  ('package',s['tag'],'RELEASE_DOSSIER.md','The local stage has two final readers, the complete source archive, checksums, bilingual notes, card, inventory and independent restoration evidence.')]:
  add('close-ar-'+name,'ar','resolve CP09 ar-'+name,title,'releases/ar/'+where+' '+sha(l/where),why)
if __name__=='__main__':
 for t in sys.argv[1:]:globals()[t]()
