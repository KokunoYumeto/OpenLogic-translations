# SPDX-License-Identifier: MIT
"""Join whole-document symbol comparisons, photographic credit pages and trial geometry to each printing."""
from edits import *
from readerstat import rel,load
from pages import pdfpaths
sup=R/'records/superseded'
def verify(add,manual):
 probe=sup/'ar-reprint1'
 for i,r in enumerate(read(probe/'edges/REVIEW.tsv'),1):
  p=probe/'edges'/r['image']
  assert digest(p)==r['image_sha256'] and r['verdict']=='pass'
  add('reprint-edge-'+str(i),'diagram detail on pass one',r['pdf']+' p. '+r['page'],'pass',rel(p)+' '+digest(p),r['observations']+' Image from the first pass of '+r['pdf']+' at '+r['pdf_sha256']+'.',manual)
 for t in ['complete','complete_machrek','debug']:
  w=probe/t;src,b,d=pdfpaths(t);h=digest(w/src.name)
  fixes=load(probe/'rules'/t/'SUMMARY.json');diag=load(probe/'edges'/t/'EDGES.json')
  assert fixes['sha256']==h==diag['sha256'] and not fixes['other_near'] and not diag['exception_details']
  gaps=read(probe/'edges'/t/'MEASURE.tsv')
  assert len(gaps)==4 and min(float(z['signed_gap'])for z in gaps)>3
  assert fixes['identified']==11 and fixes['minimum_rechecked_upper_gap']>1.2
  add('trial-ink-'+t,'first-pass geometry',t,'pass',rel(probe)+'/rules/'+t+'/SUMMARY.json and edges/'+t+'/MEASURE.tsv',f"In {t} the minimum upper gap among eleven repaired positions is {fixes['minimum_rechecked_upper_gap']} pt. The self-loop clears the bracket by {gaps[0]['signed_gap']} pt. All three vertical separations exceed 3 pt across the last four circles.")
  for phase,out in [('trial',w),('pass2',sup/'ar-reprint2'/t),('final',D/'comparison')]:
   f=out/(t+'_PAGINATION.json')
   if not f.exists():continue
   a=load(f);v=read(f.with_suffix('.tsv'));dif=[int(x['page'])for x in v if x['old_only']!='0' or x['new_only']!='0']
   assert a['previous_pdf_sha256']==digest(sup/'ar-initial/builds'/t/src.name)
   assert a['changed_pages']==len(dif)
   if phase=='trial':
    assert a['replacement_pdf_sha256']==h and 'No file '+src.with_suffix('.pcr').name+'.' in (w/src.with_suffix('.log').name).read_text()
    assert dif==([759] if t!='debug' else list(range(692,699)))
    msg=f"{t} pass one lacks its photograph list. The glyph multiset first differs on page {dif[0]}. Across {len(dif)} changed pages there are {a['previous']-a['current']} fewer nonspace glyphs in total."
   else:
    assert a['replacement_pdf_sha256']==digest((d if phase=='final'else out)/src.name)
    msg=f"In the revised {t} {phase}, {len(dif)} of {a['pages']} pages differ in the counts by font and character. The new reader has {a['current']} nonspace glyphs against {a['previous']} previously. This comparison allows within-page movement."
   if t=='debug' and phase=='pass2':
    assert dif==[17] and a['added']=='Scheherazade-Bold U+0031 count 1' and a['lost']=='Scheherazade-Bold U+0032 count 1'
    msg+=' The contents entry for the bibliography has the first pass number 691. The new contents file has 692. Check this again in the final job.'
   add('glyphs-'+phase+'-'+t,'pagination comparison',t+' '+phase,'finding' if dif else 'pass',rel(f)+' '+a['replacement_pdf_sha256'],msg)
  cases=[(q.name.removeprefix('ar-reprint'),q/t)for q in sorted(sup.glob('ar-reprint*'))]+[('native',D/'toolchain/print'/t),('final',D/'comparison')]
  for phase,out in cases:
   f=out/(t+'_CREDITS.json')
   if not f.exists():continue
   a=load(f)
   assert a['current']==digest((d if phase=='final' else src.parent if phase=='native' else out)/src.name)
   assert a['phase']==phase and a['identical_text'] and a['identical_pixels_144'] and a['identical_rectangles_and_actions']
   assert a['links']==len(read(out/(t+'_CREDIT_ACTIONS.tsv')))==(30 if t=='debug'else 26)
   label={'final':'linked reader','native':'final native PDF'}.get(phase,'pass '+phase)
   add('photographs-'+phase+'-'+t,'photograph list',t+' '+label,'pass',rel(f)+' '+a['current'],f"The {t} {label} restores the eleven entries. The full text, the 144 dpi images and all {a['links']} link rectangles and destinations on "+', '.join(map(str,a['pages']))+" agree with the previous printing of this profile.")
  flow=D/'toolchain/print'/t/'FLOW.json'
  if flow.exists():
   a=load(flow);assert a['final_sha256']==digest(src) and a['pages']==len(read(flow.with_suffix('.tsv')))
   ident=a['prior_aux']==a['final_aux'] and a['different_page_streams']==a['changed_links']==0
   add('flow-revised-'+t,'comparison of final engine passes',t,'pass' if ident else 'finding',rel(flow)+' '+a['final_sha256'],f"The {t} job has {a['changed_lines']} differing auxiliary lines between passes {a['prior_pass']} and {a['final_pass']}. Among {a['pages']} page pairs, {a['different_page_streams']} have different content streams and {a['changed_links']} have different link geometry or actions.")
  if (d/'OUTLINE.json').exists():
   q=load(d/'OUTLINE.json')
   a=read(d/'OUTLINE.tsv')
   assert q['title_count']==len(a)==17 and q['changes_sha256']==digest(d/'OUTLINE.tsv')
   assert q['script_sha256']==digest(Path('run/scripts/ar/outline_apply.py'))
   assert q['final_sha256']==digest(d/src.name) and q['previous_sha256']==digest(sup/'ar-outline-trees'/t/src.name)
   assert q['all_existing_objects_identical_except_listed_titles'] and q['unchanged_link_actions_and_108dpi_images']
   with (d/src.name).open('rb') as stream:assert hashlib.sha256(stream.read(q['previous_bytes'])).hexdigest()==q['previous_sha256']
   add('outline-original-'+t,'native bookmark strings',t,'finding',rel(d/'OUTLINE.tsv')+' '+q['previous_sha256'],f"Among the original {t} bookmarks two titles show a numeric code for the comma, one displays the token key, two retain empty article spaces and twelve omit mathematical characters found in the headings.")
   add('outline-updated-'+t,'rendered bookmark titles',t,'pass',rel(d/'OUTLINE.json')+' '+q['final_sha256'],f"The new {t} navigation layer restores 17 titles from their sections. All {q['pages']} page streams, link actions and 108 dpi images match. All existing PDF objects other than the 17 title entries retain their original fields.")
   for x in a:
    add('outline-entry-'+t+'-'+x['section'],'bookmark identity',t+' '+x['section'],'pass',rel(d/'OUTLINE.tsv')+' bookmark '+x['bookmark']+' at '+x['destination'],f"{t} bookmark {x['bookmark']} on page {x['page']} for section {x['section']}. "+x['reason'],manual)
 num=D/'comparison/DEBUG_BIB_NUMBER.tsv'
 if num.exists():
  for r in read(num):
   key=r['job']
   add('bibliography-folio-'+key,'diagnostic contents number',key+' sheet 17',r['result'],rel(num)+' '+r['pdf_sha256'],f"In {key}, the last entry on physical page 17 gives {r['stated_folio']}. Its destination {r['anchor']} is on physical page {r['physical_target']}, folio {r['target_folio']}, with {r['bookmarks']} matching bookmark(s).")
