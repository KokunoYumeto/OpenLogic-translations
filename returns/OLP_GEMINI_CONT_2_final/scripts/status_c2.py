# SPDX-License-Identifier: MIT
from events import *
def checkpoint(num,current,doing,then,pages):
 order=['ps','ar','fa','ar-classical']
 pretty={'ps':'Pashto','ar':'Modern Standard Arabic','fa':'Persian','ar-classical':'classical Arabic'}
 ready=[];entries=[];ledgers={x['id'] for x in read(R/'CHECKS.tsv')}
 for t in order:
  l=R/'releases'/t
  if not (l/'DRYRUN_SUMMARY.json').is_file() or not (l/'RELEASE_DOSSIER.md').is_file() or 'c2-'+t+'-commit' not in ledgers:continue
  s=obj(l/'DRYRUN_SUMMARY.json');assert s['final']
  ready.append(t)
  a='<br>'.join(f"{o['name']} · {o['bytes']:,} bytes · `{o['sha256']}`" for o in s['assets'])
  v='<br>'.join(f"{k} {z['pages_reviewed']}/{z['pages']}" for k,z in {**s['readers'],**s.get('standalone',{})}.items())
  entries.append(f"| {pretty[t]} | {s['tag']} | `{s['base_commit']}` | {a} | {len(read(l/'repo/PROPOSED_CORRECTIONS_CARRIED.tsv'))} | {v} |")
 left=' and '.join(pretty[t] for t in order if t not in ready)
 status=f"{len(ready)} of 4 packages staged"+(' ('+', '.join(pretty[t]for t in ready)+')'if ready else '')+f". Work remains on {left}.  \n{pretty[current]} is in progress. {doing} {then}  \n{pages}"
 table=('''## Staged releases

| Edition | Release tag | Apply to base | Assets and SHA-256 | Carried edits | Page records |
|---|---|---|---|---:|---|
'''+'\n'.join(entries)+'\n\n') if entries else ''
 detail=f"""# Open Logic · Checkpoint {num}

This is a continuation from checkpoint 09. Preparation by Gemini 4 Neon (Google) at extra high effort. Prior and current production credit specified for GPT-6 Astra (OpenAI), ChatGPT Pro mode. The translation credits are specific to each edition. The accepted English is `a699128f273f258ed289b7219c29db3a037c4877`. Nothing was published from this workspace.

{table}## What changed

The previous proposal rule was withdrawn. The Pashto register records 24 surviving edits in 20 files. Its paired evidence is in records/ps/proposals/CARRIED_EDITS.tsv. The ten text repairs are the ps2- entries in REPAIR.tsv. The accepted choice of example reduced both long readers by one page. The final table correction changed three pages per reader without moving any other page. All 1,744 pages across the four Pashto targets have individual passing records. The 904-page complete reader is the sole public Pashto PDF intended for release.

Checkpoint 01 holds the superseded Pashto printing in records/superseded/ps-first. Later volumes retain its receipts. The first view of three table pages per reader was superseded after the proof-cell inspection. Current PAGE_RECORDS files identify the corrected copies. The comparison in each DRAFT_IDENTITY.tsv distinguishes same-page CP09 and new first-printing observations from final direct views.

The Modern Standard Arabic register retains 13 proposed edits in 13 files. These were found in existing text. The previous run's returns stand. The chapter abbreviation was initialized before printing, and the chapter and section templates omit headings for empty credit lists. The two corrected examples have seven checked pages. The first-pass review ledger for the three long targets covers 125 new visual inspections including all 85 earlier findings. The final comparisons bind observations only to verified equal images.

Telegram 001 was incorporated. Use hub a5d32002. Apply only the maintained card patch. The expected generated files support local comparison. The publication team performs live regeneration, public downloads and the post-publication checks.

Message 002 supplied the 13 December PR heads and four passages missing from the erratum index. The replacement archive is identified by its digest in the message ledger. The Persian register cites both PR 475 changes. The finite sequent restriction and the main redex wording from PRs 482 and 483 are absent in this edition. The separate zero term in the maximum belongs to ES-FORM-14-44.

The Persian text review accounts for 551 serial changes, 540 cumulative changes, 722 English and 722 Persian units and 734 import edges. There are 1,286 distinct recorded proposals across 400 files. Review keys, ranges and decisions are under records/fa/proposals. The 2,166 final comparison rows are under records/fa/structure/current. Each remaining unmatched occurrence has a reading, register pointer or a notation match. The first reader had a displaced end mark on page 379. The six settings compared under records/fa/axiom_trials preserve its formula. The layout in setting 3 is applied to all four targets. Checkpoint 03 holds the superseded views and trial readers.

The next enlarged check of ruled tables identified a reversal in the eight-column valuation grid. The first converged Persian pair had exactly two affected pages, complete 470 and diagnostic 443. Position-based checks in records/fa/table_trials distinguish physical order from TeX token order. They also evaluate all nine assignments independently. The previous complete and diagnostic readers appear in records/superseded/fa-table. In the reprinted complete reader only page 470 changed. Its 774 proof endings are at left, and the complete chapter and section examples have eight passing pages between them. Consult each release dossier for the scope of actual publication checks. The Persian validator compatibility patch remains separate from the single maintained catalogue source.

The Classical Arabic register contains 1,391 edits in 404 files. Its final comparison has 722 units, 734 matched import edges and 2,166 rows for labels, references and mathematics. All 4,113 residual occurrences have a reason. The 111 individual repair records affect 70 files, including the import of proof theory, the restored implication derivations and the discharge labels. Read the individual comparisons and rulings in records/ar-classical/proposals and structure. The English findings are separate from the retained proposals. The first working delta, at checkpoint 05, reconstructed 1,692 paths.

The reprinted Classical Arabic chapter has six pages and the standalone section has one. The eight affected negation marks in the chapter now cross the intended relation. See records/ar-classical/structure/sets_relations and the position tests under proof_trials. The Arabic branch has 1,693 paths reconstructed from the supplied 1,692 using 103 changes. The earlier 100-path manifest remains at checkpoint 05, with the corresponding observations. The archive groups earlier printings by the defect under study. The folders ending in discharge, slash and mark retain the successive proofs. The last print changes only two typesetting files, for a scoped negation and for missing proof squares after lists or tableaux. The earlier 103-path overlay and the latest one agree in their other 1,691 files. Both example PDFs were looked at again. Their seven pairs of page images and eight enlarged symbol pairs match.

## Restore this checkpoint

1. Keep the joint extraction of the three supplied CP09 archives in `cp`. Extract the independent checkpoint volumes together in a separate directory called `run`. Use all parts. The last contains the root FILE_LIST.tsv.
2. From their common parent run `python -B run/scripts/restore_c2.py`. This checks the SHA-256 of every available file, restores identical CP09 members and shared bytes, and reassembles any large asset from SPLIT_FILES.tsv. A root manifest cannot include its own checksum. The per-release FILE_LIST.tsv inventories the entire edition independently.
3. Use the named local base for each edition. Apply its REPO_DELTA.tsv from its repo directory and verify every file with that edition's FILE_LIST.tsv. The restore_candidate.py script from the joint CP09 extraction carries out this test. Keep the synthetic Git stage separate from the publisher's own base.
4. For working inputs, follow the supplied input tables and the additional hub receipt in records/TELEGRAM_001.tsv. The installation is described by records/toolchain/RESTORE.md. Persian replay instructions are in records/fa/toolchain/BUILD_REPLAY.md. Recreate local history using scripts/localbase.py before applying the changes. For Persian use the additional inspection commands in records/fa/structure/READER_REPLAY.md. Run scripts/fa/stage_fa.py with source to verify the base plus the assembled candidate, small to verify the examples, check for the full reader preflight, then stage after review. The activity log and decisions are in PROGRESS.md and OPEN_DECISIONS.md.

5. For Classical Arabic the active source can be recovered from the ar-classical release overlay on d2421c37. Consult records/ar-classical/proposals/PROPOSAL_REVIEW.md, records/ar-classical/structure/READER_CHECKS.md and the toolchain inventories. The first-pass auxiliary hashes in WARM_START.tsv are optional. Source and small in scripts/ac/stage_ac.py are preflights. Run check and stage only once all four reader records are complete.

The earlier ledger lines retain their exact bytes. New IDs begin with c2-. A later check records its own evidence and supersedes an older observation only for the stated scope. The ps-close and ar-close entries reconcile the inherited pending items without changing their original rows. The active edition is given at the top of this file.

New scripts are MIT licensed and documentation is CC BY 4.0. The books, figures, fonts and historical materials retain their notices.
"""
 if num=='final':
  assert len(ready)==4
  intro='''Gemini 4 Neon (Google) at extra high effort prepared the editions. The specified production credit for the previous run and this continuation is GPT-6 Astra (OpenAI), ChatGPT Pro mode.

'''
  status='All four local release packages are complete. The publisher performs the live steps. The diagnostic and standalone PDFs accompany their build receipts for verification.'
  detail=intro+table+'## Release packages and verification\n\n'+status+' Each release dossier identifies its base, the separate one-commit history used for staging and the files to publish. The two Arabic editions share one hub card. Follow the branch-order instructions in releases/ar-classical/hub/README.md to retain both entries. For a first patch matching the exact staged digest, records/ar-classical/branch_order supplies the verified second patch in either order.\n\n'+detail.split('## What changed',1)[1].lstrip()
  detail=detail.replace('## Restore this checkpoint','## Restore the complete delivery').replace('The active edition is given at the top of this file.', 'The final package checks are the four c2- entries ending in -commit.')
  detail=detail.replace('the active source can be recovered','the released source can be recovered')
  detail=detail.replace('Source and small in scripts/ac/stage_ac.py','The source and small commands of scripts/ac/stage_ac.py')
  detail=detail.replace('## Restore the complete delivery','''## Final reader checks

The review index in records/FINAL_READERS.tsv covers 6,998 pages in 17 PDFs. Five release readers account for 4,007 of those pages. The Classical Arabic complete and diagnostic books have 763 and 698 passing page records. The 771 and 743 proof endings respectively were matched to their own proof intervals. All repaired squares, reference pairs, negation strokes and 44 revised outline titles have separate checks. The current assets match the inspected PDF bytes.

## Publication notes

Use the supplied English at `a699128f`. The dated brief and archive agree. The live branch tip could not be confirmed independently. No later change was included. For Persian, the unmodified validator pins the older R11 downloads. Before publishing the new catalogue, see releases/fa/hub/README.md for the separate compatibility patch and the public receipt it requires. The offline projection passed with that patch. The other hub changes and each validator result are documented with the corresponding release.

The check history includes earlier trial failures. records/SUCCESSORS.tsv points to the individual checks that resolved them. Use LEFT_OUT.tsv for exclusions, and records/EXHIBITS.tsv to locate earlier media by checkpoint.

## Restore the complete delivery''')
  (R/'README.md').write_text(detail)
 else:
  (R/'README.md').write_text(status+'\n\n'+detail)
 prior=Path('cp/PROGRESS.md').read_text()
 (R/'PROGRESS.md').write_text('## Continuation · '+('four releases' if num=='final' else 'checkpoint '+num)+'\n\n'+status+'\n\n'+table+'Checkpoint 01 contained the Pashto package and the first Arabic reconstruction. The Arabic comparison and reader revisions followed. Individual operations and their UTC times are in records/RESOURCES.tsv. The procedure is in records/HOW_THE_RUN_WORKED.md.\n\n## Earlier run, preserved below\n\n'+prior)
 print(status)
if __name__=='__main__':checkpoint(*sys.argv[1:])
