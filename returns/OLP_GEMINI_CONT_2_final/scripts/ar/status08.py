# SPDX-License-Identifier: MIT
"""State the review totals for each replacement PDF separately from the withdrawn set."""
from edits import *
from pages import pdfpaths
from release_index import index
from readerstat import load
def write():
 held=R/'records/superseded/ar-initial'
 summary=[];total=0;views=0;prior=0;blocked=0
 for t in ['complete','complete_machrek','debug']:
  p,b,d=pdfpaths(t)
  old=read(held/('PAGE_RECORDS_'+t+'.tsv'))
  prior+=len(old);bad=sum(a['verdict']!='pass'for a in old);blocked+=bad
  raw=(b/'console').read_text(errors='replace')
  pages=list(map(int,re.findall(r'Output written on [^ ]+\.pdf \((\d+) pages',raw)))
  state='Building, no completed pass' if not pages else 'Running after pass '+str(len(pages))
  n=pages[-1] if pages else len(old)
  rows=[]
  if (d/'NATIVE.json').exists():
   native=load(d/'NATIVE.json')
   assert n==native['pages']
   state=f"Engine complete in {native['passes']} passes. Link and page checks in progress."
  elif 'Latexmk: All targets' in raw:state='Engine finished. Waiting for the separate native gate.'
  if (d/'GATES.json').exists():
   g=load(d/'GATES.json');assert g['pages']==n and g['automatic_gate']
   state=f"Linked, {g['rectangles']:,} clickable rectangles. Further inspection required."
   rec=R/'releases/ar'/('PAGE_RECORDS_'+t+'.tsv')
   if rec.exists():
    rows=read(rec);assert all(r['pdf_sha256']==g['pdf_sha256']for r in rows)
  total+=n;views+=len(rows)
  summary.append(f'| {t} | {len(old)} | {bad} | {n} | {len(rows)} | {state} |')
 assert (prior,blocked)==(2228,90)
 msg=f'Arabic page views cover {views:,} of {total:,} replacement pages using the latest completed counts. The withdrawn set had {prior:,} of {prior:,} inspected and {blocked} pages flagged.'
 status='Modern Standard Arabic is being rebuilt and checked. The new page and proof reviews must finish before attribution, asset checks and staging.'
 detail="""
## Modern Standard Arabic

The source comparison stands. The two print support files in PRINTING.tsv change the visual order and spacing. All 820 content files still replay from the 1,733 decisions in 404 files. The 640 replacement files, together with the 448 removals, reconstruct all 18,029 files at build time. Apply this delta to the complete supplied checkout, including its staged moves. A clean checkout of the public commit alone lacks the supplied local preparation.

| Target | Initial views | Pages flagged | New pages | New views | Current evidence |
| --- | ---: | ---: | ---: | ---: | --- |
"""+'\n'.join(summary)+"""

The three original linked PDFs are superseded, including the two complete profiles in checkpoint 07. Their records, controls and locations are in records/superseded/ar-initial. MOVED.tsv gives the earlier archive paths for the images already saved. The initial diagnostic linked PDF and its review images first enter checkpoint 08. PRINTING_INPUTS.tsv identifies all nine warm-start inputs from those jobs. The original complete and diagnostic evidence remains independent of the new page records.

The two new complete PDFs passed their native and linked machine checks. The diagnostic second pass has restored all 698 pages. Its eleven photograph entries and all 30 actions on pages 692 and 693 agree with the earlier full diagnostic job. A third pass is in progress. All 722 units were read in each profile. The revised outline has 826 entries per profile with 17 corrected title strings. The annotated and unannotated page images agree at 108 dpi. Compare the navigation titles in OUTLINE.tsv with the original panel. The two full comparison registers call for fresh observations on 31 and 32 pages respectively, including all previous concerns. The other pages require fresh visual inspection before an existing description is accepted.

For reproducible progress, the current launch records use arfinal. The earlier arprint jobs were deliberately stopped on the first pass. The margin offsets in the original diagnostic reader had settled by passes four and five. Any final checks will use the log of the replacement PDF. The stand-alone tests of the name, diagram and delimiter changes never count toward full page coverage.

Marathi and Pashto are packaged. Use checkpoint 03 or later for the corrected Marathi source archive. Work continues on Modern Standard Arabic, followed in order by Persian and Classical Arabic.
"""
 note="""# Checkpoint 08 · Work continues

No numbered incoming message was present. Checkpoint 07 was saved in 14 volumes. Marathi and Pashto remain staged. The Modern Standard Arabic readers from that checkpoint have been superseded.

**Arabic items 2 and 3.** The initial diagnostic reader completed with 698 pages, 742 left-facing proof endings and 1,977 margin notes. All 47 close proof positions were reviewed. In that initial run the last two diagnostic passes agreed in their auxiliary records. Inspection of all three original linked jobs is complete. The errors below are printing defects, with no change to the accepted translated passages.

- On diagnostic page 423 the Polish surname Łukasiewicz puts its first letter at the end. Each reader has 28 incorrect occurrences and two split Latin names in the Péter biography. A 24-page test restores all thirty sequences without moving any glyph to a new page or baseline. Check the per-reader latin_order tables.
- Diagnostic page 501 has an outward-facing pair around the lower temporal tag. The margin scan found ten reversed pairs per complete job and nine in the diagnostic job. Another 29 cross-references per reader have reversed delimiters within three aligned proofs. The new scopes account for a hyperlink anchor before a tag and isolate the references within the Arabic explanations. The measurement files are under math_tags and align_refs. The combined five-page trial preserves all 39 link actions.
- An earlier width check missed separate vertical contacts. For each profile, ten table rows and a frame in the two-domain diagram have subpixel clearance or contact. The outline checks measure both sides of the separators. In the filtration diagram on both complete pages 503 the self-loop crosses a bracket. Machrek 504 additionally loses part of two labels under circles. A separate double-figure test shows that widening the adjacent column and increasing the final branch spacing leaves the labels visible. Review the before measurements in links/figures and superseded/ar-loop.
- The first partial reprint stopped when the outward parentheses were confirmed. The full replacement jobs use all the adjustments. The check for diagnostic progress previously reused an old capture. The corrected entry at 09:19:51 UTC uses each job’s own transcript.
- The first replacement pass lacks a photograph list. Pass two of each full reader restores all 11 credits on page 759 with identical text, pixels and 26 link rectangles. Only that page and the contents on page 13 change drawing streams between the two passes. The surname reads correctly in 28 places, the two biography names stay together and all 159 equation tags and 29 citations in aligned explanations have correct parentheses.
- The original PDF navigation panel differs from some printed headings. The omitted Greek letters, literal comma codes, untranslated key and extra spaces affect 17 entries. The new PDF title strings follow the exact headings. In each replacement complete reader all destinations and every rendered page are unchanged by this additional revision. OUTLINE.tsv lists the checks. The smallest measured upper clearance in the first-pass diagram and rule tests is 1.234 PDF points.
- The second diagnostic pass restored all eleven credits and all 30 actions across the two affected pages, including the four bibliography links there. The 734 original bookmark destinations are stable and all 155 tags have inward delimiters. The only different glyph count on pass two is one bold digit on physical page 17. The bibliography entry still reads 691, taken from the shorter first pass. The new contents file gives 692. The third pass is in progress.

"""+msg+"""

**Arabic items 4 through 7.** The revised interim payload passes the restricted-field and privacy checks. The remaining release work follows the replacement readers. No additional source file or decision is needed. Work continues.
"""
 (R/'OLP_GEMINI_CONT_checkpoint_08_out.md').write_text(note)
 index(8,status,msg,detail)
if __name__=='__main__':write()
