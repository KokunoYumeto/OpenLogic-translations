# SPDX-License-Identifier: MIT
"""Trace the Arabic printing issues back to the specific PDF and compare the production readings."""
from edits import *
from readerstat import rel,load
sup=R/'records/superseded'
def claims(add,manual):
 if not (sup/'ar-initial/MOVED.tsv').exists():return
 for name,tsv in [('ar-loop','REVIEW.tsv'),('ar-tags','VIEWS.tsv'),('ar-figure','REVIEW.tsv')]:
  base=sup/name
  for i,z in enumerate(read(base/tsv),1):
   pic=base/z['image']
   assert digest(pic)==z['image_sha256']
   result=z['verdict']
   add('focus-'+name[3:]+'-'+str(i),'enlarged examination',z['pdf_sha256'][:15]+' p. '+z.get('page',z.get('pages')),result if result!='locator' else 'finding',rel(pic)+' '+digest(pic),z['observations']+' Image '+z['image']+' from '+z['pdf_sha256'][:16]+'.',manual)
 base=sup/'ar-names';r=read(base/'PAGINATION.tsv')
 assert len(r)==24 and sum(int(x['names'])for x in r)==30 and sum(int(x['glyphs_control'])for x in r)==29488
 assert all(x['glyphs_control']==x['glyphs_scoped']and float(x['max_dy_all_pt'])==0 for x in r)
 assert len(read(base/'TRACE.tsv'))==30
 add('names-test','accented Latin names','many-valued logic and biography','pass',rel(base)+'/PAGINATION.tsv and TRACE.tsv','All 30 sequences in the isolated pair of trial documents now have increasing horizontal letter positions. All 29,488 glyphs remain on their previous pages and baselines.')
 base=sup/'ar-align-refs';r=read(base/'PAGINATION.tsv')
 assert len(r)==5 and sum(int(x['links'])for x in r)==39 and sum(int(x['pairs_fixed'])for x in r)==29
 for z in read(base/'PROBES.tsv'):assert digest(base/z['pdf'])==z['pdf_sha256']
 add('comment-test','embedded equation citations','five proof pages','pass',rel(base)+'/PAGINATION.tsv and REFERENCES.tsv','The isolated correction puts the 58 delimiters in order. The combined and reference-only images match at all five positions in the test document. The 39 annotation actions remain, with a maximum rectangle edge change of 2.217 PDF points.')
 for t in ['complete','complete_machrek','debug']:
  base=D/'progress/arprint'/t
  x=load(base/'STOP.json')
  add('early-stop-'+t,'discarded printing run',t,'finding',rel(base)+'/STOP.json '+x['sha256'],f"Stopped {t} before finishing pass one. The last printed bracket is {x['last_bracket']}. The source set did not yet include the display tag or loop adjustments.")
  for phase in ['before','after']:
   w=sup/'ar-initial' if phase=='before' else R/'releases/ar'
   p=w/'builds'/t/'GATES.json'
   if not p.exists():continue
   g=load(p)
   idx='printing-'+phase+'-'+t+'-'
   title=('Initial 'if phase=='before'else 'Rebuilt ')+t
   stat='fail' if phase=='before' else 'pass'
   for family in ['align_refs','math_tags','latin_order']:
    f=D/'structure'/family/phase/(t+'.json')
    if not f.exists():continue
    e=load(f)
    assert e.get('sha256',e.get('pdf_sha256'))==g['pdf_sha256']
    if family=='align_refs':
     assert e['references']==29 and e['outward']==(29 if phase=='before' else 0)
     detail=f"{e['outward']} outward pairs and {e['inward']} inward pairs in the three derivations on pages "+', '.join(e['physical_page_counts'])+'.'
    elif family=='math_tags':
     assert e['outward_or_malformed']==((9 if t=='debug' else 10)if phase=='before' else 0)
     detail=f"Inspected {e['tag_pairs']} aligned tags, including {e['classes']['automatic']} automatically numbered tags. {e['outward_or_malformed']} pairs face the wrong way."
    else:
     assert sum(e['reverse'].values())==(30 if phase=='before' else 0)
     detail=f"Of {e['latin_runs']} measured Latin sequences, {sum(e['reverse'].values())} reverse direction. {e['names']['Łukasiewicz']} occurrences of the Polish surname read continuously from the initial."
    add(idx+family,'printed direction',title,stat,rel(f)+' '+g['pdf_sha256'],title+'. '+detail)
   for f,typ in [(D/'links/figures'/phase/t/'SUMMARY.json','rule'),((sup/'ar-loop' if phase=='before' else D/'links/edges')/t/'EDGES.json','diagram')]:
    if not f.exists():continue
    v=load(f)
    assert v['sha256']==g['pdf_sha256']
    if typ=='rule':
     assert not v['other_near'] and v['identified']==11
     detail=f"Screened {v['paths']} paths. Measurements for ten table rows and the frame above two domains give a minimum upper gap of {v['minimum_rechecked_upper_gap']} PDF pt."
     verdict=stat
    else:
     assert not v['exception_details']
     q=read(f.parent/'MEASURE.tsv')
     detail=f"The self-loop has horizontal clearance {q[0]['signed_gap']} PDF pt. The three gaps between the last four labeled circles are "+', '.join(r['signed_gap']for r in q[1:])+f" pt. Checked {v['screened']} dark paths."
     verdict='fail' if any(r['status']=='overlap' for r in q) else 'pass'
    add(idx+typ,'printed geometry',title,verdict,rel(f)+' and MEASURE.tsv '+g['pdf_sha256'],title+'. '+detail)
 m=load(D/'payload08/SUMMARY.json')
 assert m['assets']==640 and m['result']=='pass'
 add('payload08','preliminary privacy and asset scan','reprint support included','pass','records/ar/payload08/SUMMARY.json', 'Both typesetting files were already among the 640 materialized replacements. The recursive rescan of that delta finds no blocked address, field or local path.')
 for i,r in enumerate(read(D/'PRINTING.tsv'),1):
  assert digest(root/r['file'])==r['after_sha256']
  add('type-fix-'+str(i),'typesetting change',r['file'],'pass','records/ar/PRINTING.tsv '+r['after_sha256'],r['reason'],manual)
if __name__=='__main__':
 claims(lambda *x: print(x[0],x[3]),'manual')
def passes(add,manual):
 for t in ('complete','complete_machrek','debug'):
  old=sup/'ar-initial/builds'/t
  for label in ('before','after'):
   k=D/'structure/align_refs'/label
   u=k/(t+'_delimiters.json')
   if not u.exists():continue
   prior=label=='before'
   h=load((old if prior else R/'releases/ar/builds'/t)/'GATES.json')
   v=load(u)
   assert h['pdf_sha256']==v['pdf_sha256'] and v['pages_scanned']==h['pages']
   z=read(u.with_suffix('.tsv'))
   assert len(z)==v['candidates']
   title=('Original 'if prior else 'Revised ')+t
   add('delimiters-'+label+'-'+t,'context of adjacent brackets',title,'finding' if prior else 'pass',rel(u)+' and '+u.with_suffix('.tsv').name, f"{title} produced {len(z)} candidates among {v['pages_scanned']} pages. There are {v['outward_tags']} reversed tags, {v['outward_aligned_references']} inverted reference pairs and {v['other_readings']} other contexts with individual explanations.",manual)
  for f in sorted(sup.glob('ar-reprint*/'+t+'/PRINT.json'))+[D/'toolchain/print'/t/'PRINT.json']:
   if not f.exists():continue
   z=load(f);n=z['pass_number'];trial=z['role']=='superseded'
   assert not z['reversed_tags'] and not z['reversed_references'] and (not z['outline_title_changes'] or trial and n==1 and not z['bookmarks'])
   assert z['prior_sha256']==load(old/'GATES.json')['pdf_sha256']
   if not trial:assert z['correct_surnames']==28 and not z['reversed_names']
   title=('Intermediate ' if trial else 'Native ')+t+' pass '+str(n)
   toc=(f"The first pass has no outline. All {z['outline_title_changes']} entries await the new auxiliary outline file." if not z['bookmarks']else f"Of {z['bookmarks']} bookmarks, {z['moved_starts']} moved pages and all titles agree with the earlier printing.")
   add('reprint-'+t+'-'+str(n),'typesetting effect',title,'finding' if z['reversed_names'] else 'pass',rel(f)+' '+z['sha256'],f"{title} has {z['pages']} pages, {z['tag_pairs']} correctly enclosed tags and 29 correctly enclosed references. Of the 28 appearances of the surname {z['correct_surnames']} have the proper letter order. The scan found {z['reversed_names']} reversed Latin runs. "+toc)
