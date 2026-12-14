# SPDX-License-Identifier: MIT
"""Build the branch handoff from final, locally staged and checked objects."""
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
  records=read(l/f'PAGE_RECORDS_{name}.tsv')
  assert len(records)==g['pages_reviewed']==g['pages'] and all(z['verdict']=='pass' for z in records)
  overview.append([name,len(records),g['units'],g['passes'],f"{g['bytes']:,}",'~'+g['pdf_sha256']+'~'])
  tests.append([name]+[g[k] for k in 'tex_errors missing_character undefined_ref undefined_citation duplicate_label over_2pt max_pt empty_pages notdef raw_markers'.split()]+[links['ink_geometry']['link_count'],'pass'if g['olp_links_pass']else 'fail'])
  math.append([name]+[links[k]for k in 'proof_starts left_endings right_endings implication_arrows rule_groups linked_implications negation_ink_intersections unresolved_diagram_contacts'.split()])
 for r in assets:
  assert sha(l/'assets'/r['name'])==r['sha256']
  release.append([r['name'],f"{r['bytes']:,}",'~'+r['sha256']+'~','pass'])
 a=obj(d/'assets/SUMMARY.json');notes=obj(d/'notes/SUMMARY.json')
 assert a['result']==notes['result']=='pass'
 stats=obj(d/'structure/current/SUMMARY.json')
 assert stats['files_flagged']==146 and not stats['unpaired']
 repairs=[v for v in read(R/'REPAIR.tsv')if v['edition']=='ar-classical']
 h=s['hub'];assert h['card_only']['pass'] and h['branch_order']['pass_both_orders'] and h['simulated']['pass']
 delta=read(l/'REPO_DELTA.tsv');files=read(l/'FILE_LIST.tsv')
 overview=table(['Target','Pages inspected','Content units','TeX runs','PDF bytes','SHA-256'],overview)
 tests=table(['Target','TeX errors','Missing glyphs','Undefined refs','Undefined citations','Repeated labels','Over 2 pt','Max pt','Blank','Notdef','Raw markers','Links','olp-links'],tests)
 math=table(['Target','Proofs','Left ends','Right ends','Implication arrows','Rule groups','Linked implications','Crossed relations','Unresolved contacts'],math)
 release=table(['Asset','Bytes','SHA-256','Gate'],release)
 m=obj(d/'attribution/SUMMARY.json')
 hits=collections.Counter(i['result']for i in read(R/'ENGLISH_HUNKS_ar-classical.tsv'))
 assert hits=={'renders':482,'does not reach translation':65,'repaired':4}
 totals=read(d/'structure/current/RESULTS.tsv')
 assert sum(int(x['unexplained'])for x in totals)==0 and len(totals)==2166
 kinds=[sum(int(z[k])for z in totals)for k in ['registered','read_in_context','matched_typography']]
 assert s['carried_proposals']['rows']==1391 and s['carried_proposals']['files']==404
 doc=f"""# Classical Arabic release dossier

**{s['tag']}** · KokunoYumeto/OpenLogic-ar · ~ar-classical~ · LuaLaTeX · offline stage {s['staged_utc']}

The Classical Arabic edition belongs on the ~ar-classical~ branch. Modern Standard Arabic remains on ~main~. The public reader is the {jobs['complete']['pages']}-page complete book. The diagnostic book and the two standalone jobs are verification material. Each of the {pages:,} pages across the four targets has been inspected and recorded.

## Readers and page checks

{overview}

{tests}

{math}

For each target the final PDF, log, page probe and input manifest are in its builds directory. GATES.json identifies the source PDF and the PDF with working links. The recorder binds the run to every input. PAGE_RECORDS files give individual page hashes and observations. The physical-page index and hash must both match for an earlier observation to apply. Paper size, rendered pixels, link geometry and glyph position are tested independently. The complete coverage audit reconciles 722 expected units with 722 entered, completed and recorded.

The classical edition uses Eastern numerals and right-to-left mathematics. Leftward implication arrows, ordered proof components, sequent arguments, physical display tags and end squares were checked against this convention. The nine valuations of the split Łukasiewicz table were also recomputed. Replaced trial prints disclosed misregistered negation marks, including a slash printed on a barred zero, two inconsistent assumption identifiers, and insufficient space beneath two table headings and around tape labels. The corrected negated relation is tested against the painted base symbol. Cases with several strokes are checked against the whole relation. The first eight affected marks in the chapter example have separate before and after observations. One additional negation over a boxed semantic entailment needed its own horizontal adjustment. A further test found 14 proofs with no end square where a list or tableau ended a vertical block. The layout now supplies the missing marks at those endings. The PDF navigation panel needed a separate check. It had hidden some Greek letters and exposed internal font selectors and hexadecimal codes. An incremental title revision covers 23 complete-reader and 21 diagnostic bookmarks. The PDF text strings come from the LaTeX contents entries and the edition’s own token definitions. All page streams, rendered images, link rectangles and destinations stay unchanged. The standalone templates now select the correct abbreviation and source links and omit empty lists.

## English coverage and proposed corrections

English revision ~a699128f273f258ed289b7219c29db3a037c4877~. The structural inventory contains 722 paired content files. All 726 import edges and eight subfile edges match. The prior root skipped proof theory. Its explicit import restores the part order without inserting a second copy. The structural review tested letter counts, environments, list items, displays, inline mathematics, footnotes, labels and paragraphs. The final median letter ratio is {stats['median']:.6f}. The final raw comparison flagged {stats['files_flagged']} files and the wrapper-adjusted measure located one additional case. Consult records/ar-classical/structure/current/FLAG_REVIEW.tsv for the readings.

ENGLISH_HUNKS_ar-classical.tsv accounts for 551 changes in 35 commits, including intermediate changes. The separate net table has 540 hunks. The book renders 482 serial changes in place, 65 have no translation effect, and four required repairs. REPAIR.tsv has {len(repairs)} individual Classical Arabic records across {len(set(x['file'] for x in repairs))} files. They include the proof for one die, two diagonal evaluations, the projection exercise and the implication permutations. Unrecorded extra arguments were removed only within the cited spans. The shared English findings are separate.

All 2,166 in_031 rows have zero unexplained differences. Of the {sum(kinds):,} individual discrepancies, {kinds[0]:,} have a register entry, {kinds[1]:,} are explained by their cited passage and {kinds[2]} match after typographical normalization. All 126 nested sequent-rule arguments in the independent argument check agree.

The register has **1,391 carried edits in 404 files**, with 1,220 supported by the 13 December pull-request texts and 171 by direct errata. All four passages in message 002 occur in this edition. The review covered the 1,139 draft rows, 603 entries in the working repository and 1,297 errata. The release register identifies one edit per location. Its English and Arabic quotations are backed by independent passage hashes. The release notes state the count in both languages.

## Attribution and assets

The September classical driver and the 1 December classical release identify {credits.ONE} as translator. The separate roles of the typesetters, revisers and editors are documented in records/ar-classical/attribution/ROLES.tsv and in the release notes. The in_041 section 2 sweep corrected {m['current_files_changed_for_in041_section_2']} files. The repeat inspection covered {m['current_text_files']} current text files with {m['residual_hits']} residual hits. Historical provenance is indexed separately. The textbook credit pages are untouched. Current guide, release and hub model mentions have settings.

{release}

The in_037 scan includes all {a['members']:,} nested members. No removed-record link, disallowed current field, machine path, unapproved contact or unreadable asset remains. Two apparent contact sequences in font data were traced to glyph programs by offset, table boundary and digest. SHA256SUMS.txt verifies the two release assets. The release notes were scanned separately.

## Local stage and publication

Apply REPO_DELTA.tsv to ~{s['base_commit']}~ on ~ar-classical~. The {len(delta):,} changed paths reproduce all {len(files):,} entries in FILE_LIST.tsv. The unmodified restore script repeated this reconstruction from a clean base. The supplied package script ran its stage function using scripts/ac/stage_ac.py. A single local commit ~{s['synthetic_base_commit']}~ represents the supplied archive. Its staged child is ~{s['commit_sha']}~. The local repository has no remote. The generated source ZIP matches all tracked paths. The local hashes identify the dry run only. Use RELEASE_TAG.txt and COMMIT_MESSAGE.txt for the actual publication.

The hub card patch is based on ~{h['base_commit']}~. The unchanged validate-site.mjs passes on the supplied site, the maintained-card change and the offline projection. Applying the Modern Standard and Classical updates in both orders gives identical Arabic entries. The negative control rejects a one-byte discrepancy in the classical PDF. The two complementary patches in records/ar-classical/branch_order have the same resulting card bytes in both orders. See hub/README.md for rebasing the secondary group onto the current primary selection.

**Not run** · Upload, live regeneration against GitHub, anonymous retrieval, public receipt and deployment require the publisher's real release. These are excluded from the local checks. The projection files and preview receipt are for comparison only.

CC BY 4.0. Code is MIT licensed. Upstream notices remain in force.
"""
 (l/'RELEASE_DOSSIER.md').write_text(doc.replace('~',chr(96)))
if __name__=='__main__':finish()
