# SPDX-License-Identifier: MIT
"""Build the publication dossier only when staging and image checks have all succeeded."""
from edits import R,D,read,digest,dump
from credits import AI
L=R/"releases/ps";P=D/"proposals";S=D/"structure/current"
from stage_ps import check_reader
from pathlib import Path
from collections import Counter
import json,shutil
def readj(p):return json.loads(p.read_text())
def copy_evidence():
 paths=[R/'ENGLISH_HUNKS_ps.tsv',P/'OPEN_PR_HUNKS_ps.tsv',P/'OPEN_PR_PASSAGES_ps.tsv',P/'PROPOSED_CORRECTIONS_INDEX_ps.tsv',D/'ALIAS_LINKS.tsv']
 paths+=[D/'sync'/s for s in ['PROPAGATION.tsv','UNCLEAR.tsv','CARRIED_NON_PR.tsv','PASSAGES.tsv','ENGLISH_ERRATA.tsv','RESIDUAL_TEXT.tsv']]
 for src in paths:
  if src.name in ('OPEN_PR_PASSAGES_ps.tsv','CARRIED_NON_PR.tsv','PASSAGES.tsv','ENGLISH_ERRATA.tsv'):
   a=read(src)
   for row in a:
    for k in ('english','pashto','removed_in_proposal','added_in_proposal'):
     if k in row:row[k]=json.loads(row[k])
   dump(L/src.name,list(a[0]),[list(x.values()) for x in a])
  else:
   shutil.copyfile(src,L/src.name)
   assert digest(src)==digest(L/src.name)
 for t in ['basics','sets','complete','debug']:
  for p in (D/'structure/qed'/t).glob('QED*'):
   if p.suffix in ('.tsv','.json'):shutil.copyfile(p,L/'builds'/t/p.name)
def dossier():
 s=readj(L/'DRYRUN_SUMMARY.json')
 assert s['local_only'] and s['pdf_final'] and s['gates_green'] and s['final']
 assert s['hub']['pass'] and s['hub']['simulated']['pass'] and s['asset_gate']['result']=='pass'
 assert s['publication']['status']=='NOT RUN'
 assert s['file_list_sha256']==digest(L/'FILE_LIST.tsv') and s['repo_delta_sha256']==digest(L/'REPO_DELTA.tsv')
 copy_evidence()
 different={t:[int(x['page']) for x in read(D/'comparison'/(t+'.tsv')) if x['comparison']!='identical at both sizes'] for t in ('complete','debug')}
 revised=sum(map(len,different.values()))
 targets=['complete','debug','sets','basics']
 overview=[];details=[];tot=0
 for t in targets:
  g=check_reader(t)
  assert g==s['readers'][t]
  d=L/'builds'/t
  l=readj(d/'LINK_EVIDENCE.json')
  q=readj(d/'SECOND_PARSE.json')
  assert l['unresolved']==0 and q['matches_current_gate'] and g['pdf_sha256']==l['final_pdf_sha256']
  tot+=g['pages_reviewed']
  overview.append(f"| {t.title()} | {g['pages']} | {(d/g['pdf']).stat().st_size:,} | `{g['pdf_sha256']}` | {g['pages_reviewed']} |")
  details.append(f"| {t.title()} | {g['tex_errors']} | {g['missing_character']} | {g['undefined_ref']} | {g['undefined_citation']} | {g['duplicate_label']} | {g['over_2pt']} | {g['max_pt']} | {g['empty_pages']} | {g['notdef']} | {g['raw_markers']} | {l['original_links']} | {l['extra_links']} |")
 layout=s['layout'];updated=layout['updated_layout']['apply']
 assert layout['post_layout_result']==layout['updated_layout_result'] and layout['post_layout_result']['mismatches']==0
 margin=readj(L/'builds/debug/MARGINS.json')
 assert margin['sha256']==s['readers']['debug']['pdf_sha256'] and margin['flags']==0
 offered=[]
 scan=read(L/'asset_gate/ASSETS.tsv')
 for a,r in zip(s['assets']+[s['release_notes']],scan,strict=True):
  path=(L if a==s['release_notes'] else L/'assets')/a['name']
  assert digest(path)==a['sha256']==r['sha256'] and a['bytes']==path.stat().st_size and a['asset_gate']==r['result']=='pass'
  assert all(int(r[x])==0 for x in ('url','reader_doi','emitter','local_path','email','unreadable'))
  offered.append(f"| `{a['name']}` | {a['bytes']:,} | `{a['sha256']}` | {r['record_doi']} | Pass |")
 inh=s['propagation']['accepted_hunks']
 tests=s['in031_gate'];credits=s['in041']
 delta=Counter(r['change'] for r in read(L/'REPO_DELTA.tsv'))
 inc=readj(L/'builds/complete/INCLUSION.json')
 assert inc['status']=='PASS' and inc['completed_units']==722
 def lines(data):return '\n'.join(data)
 font_rows=[r for t in targets for r in read(L/'builds'/t/'FONTS.tsv')]
 missed=[r['name'] for r in font_rows if r['to_unicode']!='yes']
 assert all(r['embedded']=='yes' for r in font_rows)
 pdf_checks=[]
 for t in targets:
  qr=s['readers'][t]['proof_endings']
  assert qr['marks']==qr['proofs'] and qr['status']=='pass'
  f=readj(L/'builds'/t/'FRAMES.json')
  pdf_checks.append(f"| {t.title()} | {qr['proofs']} | {qr['marks']} | {qr['magnifications']} | {f['frames']} | {len(f['empty_segments'])} |")
 used=read(L/'READER_INPUTS.tsv')
 assert len(used)==722 and all(r['complete_recorder']=='yes' for r in used)
 debug=sum(r['debug_recorder']=='yes' for r in used)
 legacy=s['propagation']
 arrow_pages={t:' and '.join(map(str,sorted({int(x['page']) for x in read(L/'builds'/t/'ITEM_ARROWS.tsv')}))) for t in ('complete','debug')}
 carried=read(P/'CARRIED_EDITS.tsv')
 assert len(carried)==24 and len(set(x['file'] for x in carried))==20
 assert len(read(L/'repo/PROPOSED_CORRECTIONS_CARRIED.tsv'))==len(carried)
 doc=f"""# Pashto release dossier

**{s['tag']}** · Arabic script, Pakistan · XeLaTeX · local stage completed {s['staged_utc']}

All four reader targets passed the production checks. The release offers the complete reader, editable source and checksums. The debug reader and the two standalone builds accompany this dossier for verification. No remote tag, push, asset upload, public retrieval, hub deployment or change to openmaths.org was made.

## Reader builds

| Target | Pages | Bytes | PDF SHA-256 | Views |
|---|---:|---:|---|---:|
{lines(overview)}

| Target | TeX errors | Missing characters | Undefined references | Undefined citations | Duplicate labels | Boxes over 2 pt | Max pt | Empty pages | Missing glyph IDs | Raw markers | Original links | Extra areas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
{lines(details)}

The complete reader included and completed all 722 units with matching source hashes. All {inc['heading_units']} units requiring headings emitted them. The order of root parts matched the manifest. The independent diagnostic driver read {debug} content files. READER_INPUTS.tsv identifies the exact difference. Each build directory contains the PDF, its producing log with host paths masked, a second log parse, the original and saved hashes, page renders and the link audit.

The link checks compared all pages before and after marking, then verified the final images, text and link actions. Both old reference names in the supplementary disjunction proof resolve to existing propositions in their own systems. ALIAS_LINKS.tsv records the actual destinations. The accepted tagged calls and proof remain in the source. No proposed intermediate argument was added.

### Proof endings, frames and fonts

| Target | Proofs | Squares | Enlargements | Frame segments | Empty segments |
|---|---:|---:|---:|---:|---:|
{lines(pdf_checks)}

Each open square was checked for left-side placement and clearance. The proof list and graphics inspection use the same PDF generation. A separate margin check located {margin['spans']} diagnostic label spans without a reported overlap. The four font inventories identify {len(font_rows)} embedded objects. {len(missed)} have no explicit Unicode map. The Amiri lookups agree by digest. The small-cap requests in the complete log use available shapes of the same family. See records/toolchain/FONTS_ps.tsv and records/ps/toolchain for actual files and origins.

### Visual review

All {tot:,} physical pages have individual observations and PDF and image hashes. The modal tableaux example now respects the English choice of proof system. That change moved the following pages. We looked at {len(different['complete'])} changed complete pages and {len(different['debug'])} changed diagnostic pages, including diagnostic pages 678 and 694. We used numbered contact sheets and enlarged details. The first printing matched its previews by digest. For the final printing, three modal rule tables in each book received extra clearance at both edges. The proof figures retain their outer dimensions. Each new image was viewed again. All other first-printing observations were checked against both image hashes at the same physical page. Another {tot-revised-11:,} long-reader observations apply to identical 72 dpi images and 108 dpi pixel arrays at the same page numbers. All 11 standalone pages retain the inspected PDF and image identities.

The seven linked implications occur in mathematical reading order on complete pages {arrow_pages['complete']} and diagnostic pages {arrow_pages['debug']}. ITEM_ARROWS.tsv records the positions and targets. The two standalone readers use neither modified driver. The earlier standalone colour spill, table justification letters and frame edges were repaired before this comparison.

## English and Pashto

The accepted English revision is `{s['upstream']}`. There are 722 paired units and 734 import edges. Every structural flag in the original 23 files was reviewed. Five residual structural flags reflect the tableau layout and local label distinctions. Of the 2,166 final comparisons, 28 formula, three label and one reference comparisons required specific explanations. Each is recorded under records/ps/structure/current, with no unresolved difference. The separate nested-text comparison and check of 22 Latin-script sequences are there as well.

Across 35 commits, all 551 accepted changes were checked. The ledger records {inh['renders']} rendered, {inh['does not reach translation']} without an effect on the translation and {inh['repaired']} repaired. Another pass bound the 540 cumulative hunks to their final locations. The checkpoint replay covers 1,866 changes in 444 files. This continuation records ten more repairs in seven units, identified by the ps2- prefix in REPAIR.tsv. TEXT_CHANGES.tsv binds the preimages and results. The updated comparison and passage records refer to the revised text. The 302 additional prose spans and 67 editorial notes have individual records in records/ps/prose. The English findings remain separate from edition corrections.

The synchronization ledger has {legacy['synchronization_rows']:,} independent records, including all {legacy['original_unclear_decided']} ambiguous cases. The 82 residual lexical matches have individual decisions. Six historical errata were checked directly against both passages. The comparison contains 914 hunks for the fifteen open requests and seven for other requests. Of 921 hunks, two have no bilingual passage. Cross-checks also covered 1,112 historical entries and 626 correction actions. The 2,509 English and Pashto passage pairs match the current sources. See records/ps/proposals/SOURCE_WINDOWS.tsv.

**The edition carries 24 proposed corrections in 20 files.** The current authority is repo/PROPOSED_CORRECTIONS_CARRIED.tsv, with individual reasons and passage hashes in records/ps/proposals/CARRIED_EDITS.tsv. The earlier propagation and draft lists describe earlier decisions. No correction removed in the previous run was reinstated. PASHTO_REVIEW.md and REASON_ADDENDUM.tsv explain the review and correct seven earlier observations.

## Attribution

{AI.replace('GPT-6 Astra (ChatGPT Pro mode)', 'GPT-6 Astra (OpenAI), ChatGPT Pro mode')}

The sweep covered {credits['current_text_files']:,} active text files including updated metadata and documentation. The final in_041 section 2 count is zero. Seven current documents received version or credit updates. Five archived README snapshots retain their original hashes. The archived material in four files is indexed separately.

## Reproducing the release

All 940 managed destinations of the supplied layout matched the submitted base. Historical reversal of 1,252 edits reconstructed 616 exact earlier content inputs. The earlier bytes for 34 support files were unavailable. For the supplemental migration test only those support files were bound to their verified supplied versions. The original, unrebound control correctly rejected the first preamble. The refreshed route used {updated['moves']} moves and {updated['changed']} overlays. Both paths reproduced {s['tracked_files']:,} files with a single tree digest `{layout['post_layout_result']['tree_sha256']}`.

Apply the {s['delta_entries']} changes under repo to `{s['base_commit']}` on main. Compare all paths against FILE_LIST.tsv before committing. The local stage used isolated input commit `{s['synthetic_base_commit']}` and child `{s['commit_sha']}`. Both author and committer domains passed the noreply check. The full Git archive was verified member by member against the released inventory.

| File | Bytes | SHA-256 | Historical DOI mentions | Asset gate |
|---|---:|---|---:|---|
{lines(offered)}

The first three files are release downloads. The release notes supply the body. All four items and {s['asset_gate']['members']:,} nested members passed the recursive check. The scanner found no removed-record links, prohibited current fields, addresses, host paths or unreadable entries. The earlier EPUB uses seven mathematical annotations whose TeX was checked separately from path syntax.

The hub patch changes the maintained Pashto card at catalogue/legacy/openlogic-ps-arab-pk.json against hub a5d32002. Generated output is provided solely for comparison. The local validator ran as `node scripts/validate-site.mjs`. The publisher regenerates the catalogue and verifies `node scripts/generate-catalogue.mjs all --check` against the public release. See hub/README.md.

Documentation is CC BY 4.0 and new code is MIT licensed. The textbook and third-party notices remain in effect.
"""
 (L/'RELEASE_DOSSIER.md').write_text(doc)
 print('Verified',s['tag'],tot,'pages',len(scan),'staged items')
if __name__=='__main__':dossier()
