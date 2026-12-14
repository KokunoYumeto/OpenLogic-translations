# SPDX-License-Identifier: MIT
"""Publish the bilingual stage's actual gate totals, assets and review scope in the handover dossier."""
from poststage import *
from collections import Counter
def format_table(head,data):
 return '\n'.join('| '+' | '.join(map(str,row))+' |' for row in [head,['---']*len(head),*data])
def build():
 s=obj(L/'DRYRUN_SUMMARY.json')
 assert s['final'] and s['pdfs_final'] and s['gates_green'] and s['local_only']
 assert s['publication']['status']=='NOT RUN' and s['hub']['pass']
 counts,fresh=readers(s)
 long=s['readers']
 names={'complete':'International','complete_machrek':'Machrek','debug':'Diagnostic','sets':'Sets','basics':'Basics'}
 jobs={**long,**s['standalone']}
 total=sum(r['pages'] for r in jobs.values())
 ship=sum(jobs[t]['pages'] for t in ('complete','complete_machrek'))
 table1=[];table2=[];table3=[]
 for t,label in names.items():
  d=L/'builds'/t
  r=jobs[t]; p=d/r['pdf']
  assert r['automatic_gate'] and r['olp_links'] and sha(p)==r['pdf_sha256'] and r['pages']==r['pages_reviewed']
  rec=rows(L/('PAGE_RECORDS_'+t+'.tsv'))
  assert len(rec)==r['pages'] and all(v['verdict']=='pass' for v in rec)
  n=fresh.get(t,r['pages'])
  table1.append([label,r['pages'],n,r['pages']-n,f"{p.stat().st_size:,}",'`'+sha(p)+'`'])
  table2.append([label,*[r[k] for k in ('tex_errors','missing_character','undefined_ref','undefined_citation','duplicate_label','over_2pt','max_pt','empty_pages','notdef','raw_markers')],r['rectangles'],'pass'])
  if t in long:
   pr=r['proof_endings']; design=r['design']
   assert pr['pass'] and design['pass']
   table3.append([label,pr['located'],pr['right_qeds'],design['arrows'],design['rule_groups'],design['linked_pairs'],design['conversion_arrows']])
 views=format_table(['Target','Pages checked','Fresh views','Identical prior views','Bytes','PDF SHA-256'],table1)
 gates=format_table(['Target','TeX errors','Missing characters','Undefined refs','Undefined citations','Duplicate labels','Over 2 pt','Max pt','Blank','Notdef','Raw markers','Link areas','olp-links'],table2)
 shape=format_table(['Target','Proof endings','Wrong side','Double arrows','Rule groups','Linked implications','Conversion arrows'],table3)
 downloads=[]
 for a in s['assets']+[s['release_notes']]:
  p=(L if a['name']=='RELEASE_NOTES.md' else A)/a['name']
  assert identity(p)==key(a) and a['asset_gate']=='pass'
  downloads.append(['`'+p.name+'`',f"{a['bytes']:,}",'`'+a['sha256']+'`',a['asset_gate']])
 assets=format_table(['Staged file','Bytes','SHA-256','in_037'],downloads)
 k=s['in031_gate'];c=s['in041'];z=s['asset_gate'];v=s['variants'];b=s['propagation'];h=s['hub'];layout=s['layout_ar']['post_layout_result']
 assert k['pass'] and b['pass'] and not c['residual_hits'] and not c['preliminary']
 carried=rows(L/'repo/PROPOSED_CORRECTIONS_CARRIED.tsv')
 assert len(carried)==s['carried_proposals']['rows']==13
 hh=Counter(r['result'] for r in rows(L/'ENGLISH_HUNKS_ar.tsv'))
 assert sum(hh.values())==551
 modified=Counter(r['change'] for r in rows(L/'REPO_DELTA.tsv'))
 raw=obj(D/'structure/current/SUMMARY.json')
 roles=rows(D/'attribution/ROLES.tsv')
 att=format_table(['Recorded contributor and setting','Work on this edition'],[[r['setting'],r['work']] for r in roles])
 reason=Counter(r['test'] for r in rows(D/'structure/current/REVIEWED_DIFFERENCES.tsv'))
 counts_text=', '.join(f'{count} {test}' for test,count in sorted(reason.items()))
 body=f"""# Modern Standard Arabic release dossier

**{s['tag']}** · Arabic on `main` · LuaLaTeX · offline stage completed {s['staged_utc']}

The two release readers cover the same 722 units. Their mathematical digits differ. The international and Machrek downloads account for {ship:,} inspected pages. The diagnostic book and standalone chapter and section are verification material. The classical edition has its own branch, `ar-classical`, in the same repository. Publication and live readback remain with the publisher.

## Reader builds and inspection

{views}

{gates}

All {total:,} physical pages have a passing record in the five `PAGE_RECORDS_<target>.tsv` tables. An earlier observation applies only at the same page number with the same review image and independent 108 dpi pixel digest. The changed pages have new observations. For the repaired long readers, the earlier 81 pages with reversed proof material and four with conversion arrows were reopened. For the two examples, the earlier print showed an uninitialized chapter identifier and empty trailing headings. The standalone templates now initialize the identifier and emit list headings only for populated lists. Every final example page was inspected afresh.

Each producing log is bound by digest in the target's `GATES.json`. Saved logs omit machine paths. A second check of individual PDF words catches the undefined chapter identifier even beside Arabic script. Native links were checked against painted glyphs and surrounding ink. The reversible annotation pass preserves the original PDF as a byte prefix and verifies actions and images. All scans report zero unresolved link findings.

{shape}

The ending checks match proof markers to physical pages and inspect crowded positions at higher magnification. The standalone chapter has two more clear left-hand squares on page 6. The section has no proof. The seven numbered implications are in source order in each long reader. The conversion checks cover three permutations and thirteen reductions per target. No reversed sequents, reversed rule groups or misplaced rule numbers remain.

Both readers have {v['anchors']:,} common named destinations and {v['outline']:,} matched bookmarks. In each reader, 17 bookmark titles were repaired after typesetting. The independent PDF object and render comparison found no change to page content or link actions. Of the latter, {v['outline_page_changes']:,} point to different physical pages between profiles. The Machrek reader uses {v['machrek']['profile_glyphs']:,} profile glyphs on {v['digit_pages']} pages. The international reader uses {v['international']['profile_glyphs']}. The custom Machrek digits retain the widths and contours of their XITS originals and map to ASCII digits when copied. Twenty-two legacy Type 1 subsets per profile lack explicit Unicode maps. Other copied symbols can differ from their printed forms. Use the LaTeX source for exact formulas and each reader's own links for navigation. The independent destination audit in `records/ar/navigation` matches internal actions to the local page table. It checks external URI syntax without fetching remote pages.

## Source comparison and retained corrections

The source is `{s['upstream']}`. The file and import inventories pair all {k['units']} units, {raw['imports']['olimport']} imports and {raw['imports']['subfile']} inline subfiles. The Arabic-to-English letter median is {raw['median']:.6f}. The structural comparison covers letters, environments, items, displays, inline formulas, footnotes, labels and paragraphs. The {k['structural_flags_reviewed']} files still crossing a threshold have individual explanations in `records/ar/structure/current/FLAG_REVIEW.tsv`. The {k['tests']:,} formula, label and reference tests and {k['nested_tests']} nested comparisons have {k['unresolved']} unresolved differences. The review table accounts for {counts_text} file-level differences. All {k['verbatim_files_checked']} files were checked for literal examples.

Of 551 changes in `ENGLISH_HUNKS_ar.tsv`, {hh['renders']} were already rendered, {hh['does not reach translation']} did not reach the translation and {hh['repaired']} were repaired. The November ledger records {b['rows']:,} decisions, including {b['unclear']} initially uncertain cases, plus {b['errata']} separate English errata. The renewed comparison used 955 prior claims, 1,138 draft claims, 921 comparison rows including 914 hunks from open proposals, and 1,297 errata. The exact passage checks cover 2,511 text pairs and two documented absences.

The release preserves **{len(carried)} proposed corrections in {s['carried_proposals']['files']} files**. The root `PROPOSED_CORRECTIONS_CARRIED.tsv` has SHA-256 `{s['carried_proposals']['register_sha256']}`. Each row gives the Arabic location, accepted English, Arabic reading and upstream identifier. `records/ar/proposals/CARRIED_EDITS.tsv` adds exact spans and reasons. Three open-request hunks and three November decisions overlap retained changes in part. The distinction is recorded in `REASON_ADDENDUM.tsv`. Changes returned before this run remain returned. The compile and reference exceptions and the retained readings account for departures at the final-tree review.

## Attribution

{att}

The Arabic records support the original translation credit separately from later work. The in_041 section 2 sweep checked {c['current_text_files']:,} current text files with {c['residual_hits']} residual hits. The two guides and contribution instructions contain {c['checked_current_document_occurrences']} model mentions with settings. Three archived guides retain their original bytes. The historical sweep counts {c['archival_lines_in_separate_records']} lines separately in {c['archival_files_with_hits']} dated records. The reader credit pages retain their original content.

## Package and publication handoff

{assets}

The checksum list covers the two PDFs and repository ZIP in that order. The bilingual release notes accompany the downloads. The asset scan inspected {z['assets']} roots and {z['members']:,} descendants, including nested streams, {z['pdf_pages']:,} PDF pages and {z['pdf_links']:,} PDF links. It found zero prohibited links or current fields, local paths, email addresses or unreadable members. It recorded {z['record_doi']} historical identifiers separately. Among the 141 earlier flags, 121 text or compressed records were cleaned, 16 older artifacts were retired and four binary payloads were confirmed byte-for-byte false matches.

The September 2026 manifests and replay programs refer to the files of that review. The archived inputs at `3fb1de48cf72` supply the earlier PDFs and ZIPs, including `90-ARABIC-REVIEW-COMPLETE-SOURCE.zip`. Neither current reader requires the historical bundles.

Use the submitted `{s['base_commit']}` working snapshot, including its 919 unpublished entries. The isolated test history used input commit `{s['synthetic_base_commit']}` and stage commit `{s['commit_sha']}`. These identify the local replay only. Applying the {s['delta_entries']:,} paths in `REPO_DELTA.tsv` ({modified['added']} added, {modified['modified']} modified, {modified['deleted']} deleted) yielded {s['tracked_files']:,} verified files. Both layout replays produced the same {layout['bytes']:,} bytes and inventory digest `{layout['tree_sha256']}`. The archived repository has {s['zip']['files']:,} files with matching hashes and valid CRCs.

Apply only `hub/HUB.patch` against the maintained `catalogue/legacy/openlogic-ar.json` card on hub `{h['base_commit'][:8]}`. The unchanged site validator passed against the base, the changed card and its offline catalogue projection. The seven files under `hub/check-only` are comparison copies. A one-byte discrepancy in a reader was rejected. The two branch updates gave the same card in either order and a missing classical slot was rejected. Run the live generator, publication checks and anonymous readback at publication. The synthetic source archive's commit comment and digest can differ after a new publisher commit.

The local stage and its gates are recorded in `DRYRUN_SUMMARY.json`. The scan manifests, release notes, checksums, tag and commit message accompany this dossier. No public tag, upload, live catalogue generation or deployment took place.

Documentation is CC BY 4.0. New verification programs are MIT licensed. The book, fonts and other assets retain their notices.
"""
 (L/'RELEASE_DOSSIER.md').write_text(body)
 print('Dossier',total,'pages,',len(carried),'retained proposals,',len(downloads),'checked files')
if __name__=='__main__':build()
