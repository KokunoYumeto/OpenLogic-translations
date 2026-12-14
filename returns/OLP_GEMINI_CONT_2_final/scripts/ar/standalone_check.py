# SPDX-License-Identifier: MIT
"""Bind actual inspection notes to old and new Arabic chapter and section images."""
from pathlib import Path
from pages import digest
import csv,json,fitz,re,gzip
R=Path('run/releases/ar')
D=Path('run/records/superseded/ar-examples')
shared=[
'The nested sets, two subset exercises and the number-system examples occupy separate lines. The marginal section key is outside the definition.',
'Union shading spans both outlines. The wrapped binary strings remain legible, with the section on unions below the horizontal rule.',
'Only the overlap is hatched. The indexed union and intersection follow their respective definitions in separate displays with the subscripts below.',
'Only the gray portion outside the red outline is shaded. The ordered-pair definition and product examples lead into the two-line recurrence for powers.']
notes={
 ('sets',True):['The chapter name sits below a visible udf marker next to the Arabic chapter label. The chapter identifier is missing.',*shared,
 'A grid of ordered pairs and two proof endings on the left are clear. The last explanation before the digression continues on the next sheet.',
 'The final digression occupies the top, followed by an empty photo credits heading for a chapter with no photographs.',
 'The references heading stands alone with no entries. The bibliography file has no items.'],
 ('basics',True):['The first section and the empty-set problem fit on one page. Two extraneous headings below them have no photos or bibliography entries.'],
 ('sets',False):['The Arabic chapter label now has the set identifier above the chapter name. The extensionality examples and the empty-set problem fit below it.',*shared,
 'The product array follows row order. The proof endings after the product argument and the paradox both have clear space at the left. The digression ends above the footer.'],
 ('basics',False):['The section identifier is separate from the text on extensionality. Three displays and one final problem fit between the source rule and the footer. No orphaned heading remains.']}
def rows(p):
 with p.open(newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def verify(t):
 d=R/'builds'/t
 g=json.loads((d/'GATES.json').read_text())
 p=d/g['pdf']
 src=Path('ar_standalone')/t/'locale/ar'
 native=src/'content/sets-functions-relations/sets'/p.name
 assert g['automatic_gate'] and g['olp_links'] and g['pdf_sha256']==digest(p) and g['max_pt']<=2
 assert not any(g[k] for k in ('tex_errors','missing_character','undefined_ref','undefined_citation','duplicate_label','over_2pt','notdef','raw_markers','empty_pages','ascii_udf'))
 assert digest(native)==g['source_pdf_sha256'] and digest(native.with_suffix('.log'))==g['original_log_sha256'] and digest(p.with_suffix('.log'))==g['saved_log_sha256']
 assert digest(p.with_suffix('.olp-links.json.gz'))==g['audit_sha256']
 with gzip.open(p.with_suffix('.olp-links.json.gz'),'rt') as f:a=json.load(f)
 assert a['both_complete_byte_inverses_verified'] and a['all_glyphs_covered_and_foreign_ink_disjoint'] and a['status']=='pass' and not a['unresolved'] and a['final_pdf_sha256']==g['pdf_sha256']
 assert p.read_bytes()[:a['source_bytes']]==native.read_bytes()
 assert 'All targets (' in (d/'console.log').read_text() or 'All targets are up-to-date' in (d/'console.log').read_text()
 readings=R/f'PAGE_RECORDS_{t}.tsv'
 views=rows(readings)
 health=rows(d/'PAGE_HEALTH.tsv')
 assert len(views)==len(health)==g['pages']==g['log_pages']==a['page_count']
 for i,(v,h) in enumerate(zip(views,health,strict=True),1):
  assert int(v['page'])==int(h['page'])==i and v['verdict']=='pass' and v['observations'].strip()
  assert v['edition']=='ar' and v['pdf_sha256']==g['pdf_sha256'] and v['pdf']==p.name and v['image_sha256']==h['image_sha256']==digest(d/f'view/{i:04}.png')
  assert int(h['ink_pixels']) and int(h['glyphs']) and int(h['notdef'])==int(h['raw_markers'])==0
 files={}
 for x in native.with_suffix('.fls').read_text().splitlines():
  if not x.startswith('INPUT '): continue
  f=(native.parent/x[6:]).resolve()
  if not f.is_relative_to(src.resolve()):continue
  name=str(f.relative_to(src.resolve()))
  orig=Path('work/locale/ar')/name
  if not orig.is_file(): continue
  assert digest(f)==digest(orig),name
  files[name]=digest(f)
 assert 'include/open-logic-'+('chapter' if t=='sets' else 'section')+'.tex' in files
 assert 'content/sets-functions-relations/sets/basics.tex' in files
 count=sum((src/n).read_text().count(r'\begin{proof}') for n in files if n.startswith('content/') and n.endswith('.tex'))
 assert count==(2 if t=='sets' else 0)
 with (d/'INPUTS.tsv').open('w',newline='') as f:
  w=csv.writer(f,delimiter='\t');w.writerow(['edition_file','sha256']);w.writerows(sorted(files.items()))
 return dict(g,proof_endings=count,left_clear=count,pages_reviewed=len(views),review_sha256=digest(readings),bound_inputs=len(files),inputs_sha256=digest(d/'INPUTS.tsv'))
def record(t,previous):
 d=D/t if previous else R/'builds'/t
 p=d/(t+'-ar.pdf')
 dest=(D if previous else R)/f'PAGE_RECORDS_{t}.tsv'
 with fitz.open(p) as doc,dest.open('w',newline='') as f:
  w=csv.writer(f,delimiter='\t');w.writerow('edition pdf pdf_sha256 page image_sha256 observations verdict'.split())
  for i,(note,pg) in enumerate(zip(notes[t,previous],doc,strict=True),1):
   bad=previous and (t=='basics' or i in (1,7,8))
   hits=[q for q in pg.get_text('words') if re.search(r'(?a:\budf\b)',q[4],re.I)]
   assert len(hits)==int(previous and t=='sets' and i==1)
   w.writerow(['ar',p.name,digest(p),i,digest(d/f'view/{i:04}.png'),note,'fail' if bad else 'pass'])
if __name__=='__main__':
 for t in ('sets','basics'):
  record(t,True);record(t,False)
  print(t,verify(t)['pages_reviewed'])
