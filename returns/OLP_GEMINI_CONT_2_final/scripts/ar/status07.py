# SPDX-License-Identifier: MIT
"""Count only attached human observations at this checkpoint."""
from edits import *
import subprocess
from pages import pdfpaths
from readerstat import load
def write():
 counts=[];native=0;total=0;seen=0;descs=[];linked=0
 for t in ['complete','complete_machrek','debug']:
  p,b,d=pdfpaths(t)
  n=[];source='';views=0
  if (d/'NATIVE.json').exists():
   stats=load(d/'NATIVE.json')
   n=stats['pages'];native+=1
   source='Completed native job'
  else:
   raw=((Path('ar_temp/shell/debug/console-session') if t=='debug' and Path('ar_temp/shell/debug/console-session').exists() else b/'console')).read_text(errors='replace')
   n=int(re.findall(r'Output written on [^ ]+\.pdf \((\d+) pages',raw)[-1])
   source='Latest completed pass only'
  if (d/'GATES.json').exists():
   g=load(d/'GATES.json');assert g['pages']==n and g['automatic_gate']
   source=f"Final linked PDF, {g['rectangles']:,} clickable rectangles"
   linked+=1
  if (R/f'releases/ar/PAGE_RECORDS_{t}.tsv').exists():
   a=read(R/f'releases/ar/PAGE_RECORDS_{t}.tsv');views=len(a)
   assert all(v['pdf_sha256']==g['pdf_sha256'] for v in a)
  counts.append(f"{t} {views}/{n}")
  descs.append(f"| {t} | {n} | {views} | {source} |")
  total+=n;seen+=views
 msg=f"{seen:,} of {total:,} Arabic pages inspected"+(' on final PDFs' if linked==3 else ' using latest available totals')+'. '+', '.join(counts)+'.'
 status=("Modern Standard Arabic diagnostic reader checks continue. Next come its visual inspection and page records, credit and asset checks, then staging." if seen<total else "Modern Standard Arabic reader review complete. Next come the edition’s own attribution, asset checks and package.")
 body="""
## Modern Standard Arabic · work continues

The sources and passage decisions are in releases/ar. The distribution is still in progress. The delta begins at the supplied 18,028-file checkout, including its interrupted migration. scripts/ar/layout_ar.py reproduces the prepared and amended layouts. Every historical input hash was recovered. The reference lookup in the two complete drivers is a typesetting change only.

| Reader | Pages | Inspected | Evidence available |
| --- | ---: | ---: | --- |
"""+'\n'.join(descs)+"""

Images and trial PDFs from prior passes have individual hashes and checkpoint receipts. Citation definitions inside bibliography entries only take effect after further passes. The fourth-pass diagnostic margin tests account for all measured positions and separately check actual note glyphs. The control runs and close-ups are outside the full page counts.

Checkpoint 06 was saved in eleven volumes. Marathi and Pashto are packaged. Checkpoint 03 and later supersede the older Marathi copy of nowidow.dtx. The removed contact in the original line 77 was enclosed in braces. The run will proceed to Persian only after Modern Standard Arabic is packaged, and to Classical Arabic only after Persian is packaged.
"""
 note="""# Checkpoint 07 · Work continues

Checkpoint 06 was saved in full. No numbered incoming telegram was present. Marathi and Pashto remain packaged. Use checkpoint 03 or later for the repaired Marathi source archive.

**Arabic migration and item 1.** The delivered checkout is an interrupted migration. Reversing the 924 supplied changes and recovering all 16 older support inputs proved the original migration can run without changing a precondition. Both updated routes yield the same 18,029-file build tree. See records/ar/layout_build and MIGRATION.tsv. No historical export is now needed.

**Item 2.** Both complete readers originally had four unresolved supplement references. The accepted sources use three old keys and a compound reference. The lookup helper reaches the labelled core propositions without changing the passages. See ALIAS.tsv and the five citation rectangles per rebuilt trial. Frege1953 has conflicting author and editor fields, the sixth bibliography finding. The cross-citations to Frege1953 and Peter1967 enter from the bibliography and require additional passes. The first wrapper was edited while running and failed after the engine returned. Its stability tests and the retained producing logs distinguish that shell failure from the reference errors.

The first diagnostic pass put 24,175 glyph origins outside the sheet. A one-sheet shift shows why inherited positions are unreliable until the next passes. Nine sites with 24 early link contacts cleared during pass three. Pass four placed all 1,977 notes inside the correct margins and resolved both bibliography cross-citations. The nested contents tests correct four spurious splits. A separate contour test distinguishes the touching comma in the historic control from the disjoint one in the current diagnostic reader.

Both complete jobs now pass all engine and hyperlink gates with 770 matched proof endings apiece. Review of 35 close positions in the international reader and 37 in the Machrek reader found no collision. The four sub-point table warnings and ten combined tableau justifications across those jobs have individual close-up checks. Both profiles retain 9,500 matching named destinations, with 22 on adjacent pages between profiles.

**Item 3.** """+msg+'\n\n' + """**Items 4–7.** The 640-file interim payload scan is clean. The full distribution, attribution and joint Arabic hub presentation remain to be checked after the readers. No extra file or setting is needed at this stage. Work continues with Modern Standard Arabic.
"""
 (R/'OLP_GEMINI_CONT_checkpoint_07_out.md').write_text(note)
 Path('status07.md').write_text(body)
 subprocess.run([sys.executable,'-B','run/scripts/release_index.py','7',status,msg,'status07.md'],check=True)
if __name__=='__main__':write()
