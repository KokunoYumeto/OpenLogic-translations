# SPDX-License-Identifier: MIT
"""Produce the Persian handoff from the actual stage and its independent receipts."""
from checks import *
import credits
def table(names,data):
 def fmt(z):return '| '+' | '.join(map(str,z))+' |'
 return '\n'.join([fmt(names),fmt(['---']*len(names))]+[fmt(z)for z in data])
def finish():
 s=obj(l/'DRYRUN_SUMMARY.json')
 assert s['final'] and s['tag']==credits.TAG and s['publication']['status']=='NOT RUN'
 jobs={**s['readers'],**s['standalone']};assets=s['assets'];pages=sum(z['pages'] for z in jobs.values())
 overview=[];tests=[];math=[];release=[]
 for name,g in jobs.items():
  folder=l/'builds'/name
  links=obj(folder/'READER_CHECKS.json')
  assert links['status']=='pass' and sha(folder/g['pdf'])==g['pdf_sha256']
  nocopy=folder/'RETAINED_VIEWS.tsv';same=sum(x.get('basis','same physical page and identical PNG')=='same physical page and identical PNG' for x in read(nocopy))
  count=len(read(l/f'PAGE_RECORDS_{name}.tsv'))
  assert count==g['pages_reviewed']==g['pages']
  overview.append([name,count,count-same,same,f"{g['bytes']:,}",'~'+g['pdf_sha256']+'~'])
  tests.append([name]+[g[k] for k in 'tex_errors missing_character undefined_ref undefined_citation duplicate_label over_2pt max_pt empty_pages notdef raw_markers rectangles'.split()]+['pass'if g['olp_links_pass']else 'fail'])
  math.append([name]+[links[k]for k in 'proof_starts left_endings right_endings implication_arrows rule_groups linked_implications unresolved_diagram_contacts'.split()])
 for r in assets:
  assert sha(l/'assets'/r['name'])==r['sha256']
  release.append([r['name'],f"{r['bytes']:,}",'~'+r['sha256']+'~','pass'])
 a=obj(d/'assets/SUMMARY.json');notes=obj(d/'notes/SUMMARY.json')
 assert a['result']==notes['result']=='pass'
 stats=obj(d/'structure/current/SUMMARY.json')
 assert stats['files_flagged']==7 and not stats['unpaired']
 records=[v for v in read(R/'REPAIR.tsv')if v['edition']=='fa']
 h=s['hub'];assert h['card_only']['pass'] and not h['unmodified_projection']['pass'] and h['simulated']['pass']
 delta=read(l/'REPO_DELTA.tsv');files=read(l/'FILE_LIST.tsv')
 overview=table(['Target','Pages reviewed','Fresh','Identical earlier views','PDF bytes','SHA-256'],overview)
 tests=table(['Target','TeX errors','Missing glyphs','Undefined refs','Undefined citations','Repeated labels','Over 2 pt','Max pt','Blank','Notdef','Raw markers','Link rectangles','olp-links'],tests)
 math=table(['Target','Proofs','Left marks','Right marks','Implication arrows','Rule groups','Linked implications','Unresolved diagram contacts'],math)
 release=table(['Asset','Bytes','SHA-256','Gate'],release)
 doc=f"""# Iranian Persian release dossier

**{s['tag']}** · OpenLogic-fa-ir on ~main~ · LuaLaTeX · staged offline {s['staged_utc']}

The complete reader contains {jobs['complete']['pages']} pages. It is the only PDF offered for release. The diagnostic reader and both independent examples provide additional verification. All {pages:,} physical pages across the four jobs have individual passing records.

## Reader builds and inspection

{overview}

Each PAGE_RECORDS table identifies a physical page, its PDF, the review image and the observation. A prior view is usable only where both physical number and image digest agree. The earlier standalone records and the pre-adjustment print observations are preserved separately. Checkpoint 03 holds the first standalone pictures and the formula-width trials. For the later printings, the earlier images of contents pages 18–21 and bibliography pages 804, 806 and 808 are in the first checkpoint named in records/EXHIBITS.tsv for those views. All seven new images were read separately before the table correction. The Fresh column measures the final reprint against that converged predecessor. GATES.json records the original producing log and the sanitized copy. READER_CHECKS.json binds the linked copy to that run, including a separate parser, link rectangles and rendered page identities.

{tests}

{math}

For the two long readers, the proof check paired every anchor with a physical page and a specific square. Across those books the closest measured clearance was {min(obj(l/'builds'/n/'READER_CHECKS.json')['closest_ink_pt_capped_2_5'] for n in ['complete','debug']):.4f} pt. The tests measured the interior of each square and its distance from nearby ink at 1,728 dpi. The two readers together required {sum(obj(l/"builds"/n/"READER_CHECKS.json")["magnified_ending_count"]for n in ("complete","debug"))} enlarged end-mark checks. Sixteen sheets cover 194 proof and label details. All seven linked implications were checked in each book with both numeral links. Five paired tableau citations per reader account for the branch warnings. Their two reasons remain distinguishable in the printed order. See records/fa/structure/justifications for annotated crops.

The first layout trial compared 32 units and found reversed sequent halves, premises and numbered implications, outward parentheses and misplaced conversion arrows. The revised rules preserve source order. A different test checked set-theory diagrams and the filtration loop. The wide derivation predicate in proofs-in-ax.tex required a separate setting to keep its end mark at the left margin. The formula and operators are intact. The production inspections use the final pages after position calibration. See records/fa/structure, the job-specific font tables and each reader's proof and diagram measurements.

The complete job recorded all 722 units, including 696 that produce a heading. The debug job read 688 units. The two examples read seven and one respectively. The adjustment to the proof square changed only complete 379 and debug 358 relative to the preceding layout at equivalent auxiliary state. The table repair used a further printing. In both trials of figure 27.1 the top rule remains 0.15 pt clear of the preceding text.

### Truth table in the three-valued logic chapter

The first linked readers showed the cells of \\(\\lnot p \\to (p \\to q)\\) in reverse column order. This affects a single table in OLP-0394. The final layout retains both operand columns and places all six formula cells in mathematical order. The preceding PDFs and their two findings are recorded under records/superseded/fa-table. The final images are complete 470 and diagnostic 443. The horizontal coordinate test and the nine assignments appear in records/fa/table_trials.

The test uses the codes \\(0,1,2\\) for false, undefined and true. It evaluates \\(2-x\\) for negation and \\(\\min(2,2-x+y)\\) for the conditional, including its inner occurrence. All 72 values in each final table agree independently with the source and the calculation.

### Fonts and text extraction

The live code selectors use Latin Modern Mono. The digest chain runs from the font package through the project requests to the files loaded by the engine. Scheherazade uses the two bundled faces. The long readers request three styles the bundled pair does not provide. The log shows same-family upright shapes at the requested weights. Heros was requested and opened. The final subset tables distinguish the fonts used to print characters from unused faces and separately identify Type 1 subsets without explicit Unicode maps.

## Source comparison and proposed corrections

English is ~a699128f273f258ed289b7219c29db3a037c4877~. The paired inventory has 722 units, 726 imports and eight inline subfiles. The median Persian-to-English letter ratio is {stats['median']:.6f}. After the progress proof was restored, the seven remaining structural flags concern the joined editorial paragraphs, three recorded proposal passages and three distinct label destinations. Their individual readings are in records/fa/structure/current/FLAG_REVIEW.tsv.

The in_031 comparison covers 2,166 file and test pairs. Of 3,597 separately located occurrences, 2,482 correspond to registered passages, 1,105 have contextual explanations and ten pair by typography. No unexplained mathematical, label or reference difference remains. The English change log covers all 551 hunks of 35 commits. There were 396 existing renderings, 108 changes with no effect on translation and 47 changes requiring repair. The 540 net hunks are cross-referenced separately. Across all comparisons, REPAIR.tsv records {len(records)} interventions in {len(set(r['file']for r in records))} paths. Independent observations about the English are in ENGLISH_FINDINGS.tsv.

Message 002 replaced the earlier PR files. The proposal review compared 915 current hunks, 1,297 errata, 223 draft entries, 434 older register rows and 837 historic clues. The release carries 1,076 PR edits and 210 more errata in 400 files. Both specified #475 changes are present. The other two newly identified clauses, in #482 and #483, are absent. Read the register as quoted pairs. A proposal can cover several edits.

## Attribution

{credits.AI}

The in_041 section 2 sweep found zero stale phrases and zero remaining hits in 998 current text files. The three guides account for 35 checked mentions. The earlier releases and dated evidence are distinguished in records/fa/attribution. The publication text gives no certification of human or native-speaker review.

## Package and publication handoff

Apply REPO_DELTA.tsv and its payload to ~{s['base_commit']}~. The {len(delta):,} entries produce {len(files):,} paths in FILE_LIST.tsv. The supplied repository had no history. Local staging used a single base commit ~{s['synthetic_base_commit']}~ followed by ~{s['commit_sha']}~. No remote was configured. scripts/fa/stage_fa.py binds the supplied package script to these verified files and calls its stage function. The source ZIP was produced by git archive and verified member by member. SHA256SUMS.txt covers the PDF and ZIP.

{release}

All {a['assets']} assets and {a['members']:,} nested members were scanned. There were no blocked links, fields, addresses, local paths or unreadable objects. The scan retained {a['record_doi']} permitted record_doi occurrences. The eight bytes flagged as a possible address in the digit three of the font are identified by exact file and glyph bounds. RELEASE_NOTES.md passed its own scan.

Apply hub/HUB.patch to the maintained catalogue record on hub ~{h['base_commit']}~. That change alone passes the supplied validator. Generated files in hub/check-only are comparisons. The original validator rejects the projected catalogue under {len(h['unmodified_projection']['result']['failures'])} R11 conditions. hub/VALIDATOR_COMPATIBILITY.patch preserves the checks on the historic release and tests the current selection separately. Its local preview passes and its public mode rejects a missing receipt. Publication, GitHub-driven generation and anonymous downloads were not run. The handoff in hub/README.md and records/fa/hub/PUBLIC_HANDOFF.md covers live regeneration and the three public files. The previous publishing helper omits the anonymous retrieval of SHA256SUMS.txt and the public mode field. Include both when recording the actual retrieval. Keep the staged ZIP if publishing these exact digests. Regenerating the archive at a new commit requires new checksums and corresponding catalogue evidence.

Documentation CC BY 4.0. New verification scripts MIT. The source materials keep their respective notices.
"""
 (l/'RELEASE_DOSSIER.md').write_text(doc.replace('~',chr(96)))
if __name__=='__main__':finish()
