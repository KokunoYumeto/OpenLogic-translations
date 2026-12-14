# SPDX-License-Identifier: MIT
"""Cross-check every recorded proof end against its source anchor, page, left position and visual evidence."""
from checks import *
import re
def scans(t):
 b=l/'builds'/t
 ref='builds/'+t+'/'
 g=obj(b/'GATES.json');audit=obj(b/'READER_CHECKS.json')
 name=g['pdf'];h=g['pdf_sha256']
 assert sha(b/name)==h==audit['pdf_sha256']
 n=g['pages']
 assert all(sha(R/k)==v for k,v in audit['reports'].items())
 health=read(b/'PAGE_HEALTH.tsv')
 words=read(b/'ASCII_UDF.tsv')
 assert n==len(words)==len(health)
 for i,(q,u)in enumerate(zip(health,words,strict=True),1):
  assert int(q['page'])==int(u['page'])==i and u['pdf_sha256']==h
  assert int(q['ink_pixels'])>0 and q['notdef']==q['raw_markers']==u['ascii_udf']=='0'
 assert g['words_scanned']==sum(int(q['words'])for q in words)
 glyphs=sum(int(q['glyphs'])for q in health)
 assert not read(b/'POSITION_FLAGS.tsv') and not read(b/'OUTLINE_FLAGS.tsv')
 log('scan-health-'+t,'page health and visible placeholders',name,ref+'PAGE_HEALTH.tsv and ASCII_UDF.tsv, PDF '+h,f"The {n} numbered images carry ink. The trace includes {glyphs:,} character positions and the ASCII boundary check covers {g['words_scanned']:,} extracted words. There are no missing glyphs, unresolved markers, off-page origins or invalid outlines.",kind=auto)
 geom=audit['ink_geometry'];m=geom['summary'];f=b/Path(name).with_suffix('.olp-links.json.gz')
 assert sha(f)==g['audit_sha256'] and geom['all_glyphs_covered_and_foreign_ink_disjoint'] and geom['both_complete_byte_inverses_verified']
 assert m['native']==g['native_rectangles'] and geom['link_count']==g['rectangles']==sum(int(q['links'])for q in health)
 loc=read(b/'SOURCE_URLS.tsv')
 assert all(z['path_ok']=='True' for z in loc) and len(loc)==g['source_rectangles']
 why=f"The {m['native']:,} original annotations yield {g['rectangles']:,} rectangles with {m['owned_glyph']:,} linked glyphs covered and all foreign ink excluded. Both byte inversions verified."
 if loc:why+=f" The {len(loc):,} upstream source rectangles refer to content paths outside the locale subtree."
 else:why+=" The shipped reader has no diagnostic source rectangles."
 log('scan-links-'+t,'link coverage and byte inverses',name,ref+f.name+' '+sha(f)+', SOURCE_URLS.tsv',why,kind=auto)
 k=obj(b/'RENDER_GUARD.json')
 assert k['pdf_sha256']==h and k['pages_compared_at_108dpi']==n and not k['overflow_threshold_commands'] and not read(b/'OVERFLOW_CONTROLS.tsv')
 assert k['bound_inputs_sha256']==sha(d/'toolchain'/('INPUT_BINDING_'+t+'.tsv'))
 log('scan-controls-'+t,'overflow reporting and independent render identity',name,ref+'RENDER_GUARD.json and IDENTITY.tsv, input table '+k['bound_inputs_sha256'],f"All {k['project_files_inspected']} project inputs in the control scan are free of overflow threshold overrides. The 108 dpi samples agree on all {n} pages after annotation.",kind=auto)
 tab=d/'structure/latin_order'/(t+'.tsv')
 lat=obj(tab.with_suffix('.json'));z=read(tab)
 assert sha(tab)==lat['evidence_sha256'] and h==lat['pdf_sha256'] and len(z)==lat['flagged']
 assert lat['latin_runs']==audit['accents_and_latin_runs'] and not lat['reverse'] and not any('reverse'in x['features']for x in z)
 log('scan-latin-'+t,'visual order of Latin runs',name,str(tab.relative_to(R))+' '+sha(tab)+', PDF '+h,f"In the {t} output {len(z)} of {lat['latin_runs']:,} Latin runs have an accent or change of font. Their glyph order across the page agrees with the progression of the painted runs.",kind=auto)
 if t in ('complete','debug'):
  kept=read(b/'RETAINED_VIEWS.tsv')
  old=obj(D/'superseded/ar-classical-warm'/t/'1/COMPARE.json')
  assert len(kept)==n and all(z['linked_pdf_sha256']==h and z['prior_pdf_sha256']==old['prior_sha256'] for z in kept)
  same=[z for z in kept if z['decision']=='retained']
  assert len(same)==old['reused'] and all(z['prior_image_sha256']==z['linked_image_sha256']and z['prior_rgb108_sha256']==z['linked_rgb108_sha256']for z in same)
  assert [int(z['page'])for z in kept if z['decision']=='new view']==old['fresh'] and len(same)+len(old['fresh'])==n
  log('scan-identity-'+t,'physical page transfer after reprint',name,ref+'RETAINED_VIEWS.tsv '+sha(b/'RETAINED_VIEWS.tsv')+', former PDF '+old['prior_sha256'],f"{len(same)} observations retain both hashes at the same physical page. The {len(old['fresh'])} fresh readings cover pages "+', '.join(map(str,old['fresh']))+'.',kind=auto)
def proofs(t):
 b=l/'builds'/t;v=d/'structure';q=v/'qed'/t
 g=obj(b/'GATES.json')
 h=g['pdf_sha256'];src=g['source_pdf_sha256']
 r=obj(b/'READER_CHECKS.json')
 assert src==r['source_pdf_sha256'] and h==r['pdf_sha256']
 details(t,g)
 close={(x['page'],x['marker']):x for x in read(q/'QED_REVIEW.tsv')}
 count=0
 for binding,ink,measure in zip(read(q/'QED_BINDINGS.tsv'),read(q/'QED.tsv'),read(q/'CLEARANCE.tsv'),strict=True):
  j=binding['proof'];page=ink['page'];marker=ink['marker']
  assert page==measure['page']==binding['physical_end']and marker==measure['marker']==binding['page_marker']
  assert h==ink['sha256'] and measure['result']=='pass' and measure['inner_pixels']=='0'and measure['in_first_fifth']=='True'
  assert int(binding['physical_start'])<=int(page)<=int(binding['next_proof_or_last_page']) and binding['start_end_order']=='within'
  direct=close.pop((page,marker),None)
  assert bool(direct)==(ink['decision']!='left-clear')
  pos=measure['outer_gap_capped_2.5pt']
  why=f"Proof {j}, anchor {binding['anchor']}, begins at physical page {binding['physical_start']}. Its end is marker {marker} at {ink['x0_pt']} pt from the left on {page}. Rim clearance {pos} pt"+(' or greater' if float(pos)==2.5 else '')+'.'
  basis=f"records/ar-classical/structure/qed/{t}/QED_BINDINGS.tsv, QED.tsv and CLEARANCE.tsv, entry {j}"
  if direct:
   assert direct['verdict']=='pass'
   why+=' '+direct['observations'];basis+=', QED_REVIEW.tsv'
  log('end-'+t+'-'+j,'end mark and proof binding',g['pdf']+' physical '+page,basis,why,kind=review if direct else auto)
  count+=1
 assert not close and count==r['left_endings']
 if audit:=obj(q/'CLEARANCE.json').get('narrow',0):
  views=read(q/'NARROW.tsv')
  assert len(views)==audit
  for z in views:
   k=z['page']+'-'+z['marker']
   assert z['pdf_sha256']==h and z['verdict']=='clear' and float(z['verified_clear_band_pt'])>=.070
   assert sha(q/z['file'])==z['image_sha256']
   note=f"At marker {z['marker']}, a raster clearance of {z['raster_pt']} PDF points triggers an outline comparison. The four flat-ended sides lie inside the padded marker. The outline at glyph index {z['adjacent_indices']} stays outside a further {float(z['verified_clear_band_pt']):.3f}-point band on every side."
   log('outline-band-'+t+'-'+k,'terminal contour separation',g['pdf']+' p. '+z['page'],f"records/ar-classical/structure/qed/{t}/NARROW.tsv and {z['file']} "+z['image_sha256'],note,kind=auto)
 for i,row in enumerate(read(v/'proof_order'/f'{t}_VISUAL.tsv'),1):
  assert row['verdict']=='pass'
  pagelist=', '.join(dict.fromkeys(row['physical_pages'].split(',')))
  log('detail-'+t+'-'+str(i),row['group']+' detail sheet',g['pdf']+' pages '+pagelist,'records/ar-classical/structure/proof_order/'+t+'_VISUAL.tsv, '+row['sheet']+' '+row['image_sha256'],row['observations'])
 if t not in ['complete','debug']:return
 pairs=read(b/'ITEM_ARROWS.tsv')
 assert len(pairs)==7
 for j,x in enumerate(pairs,1):
  assert x['pdf_sha256']==h and x['source_pdf_sha256']==src and x['verdict']=='pass'
  assert float(x['left_numeral_x_pt'])<float(x['arrow_x_pt'])<float(x['right_numeral_x_pt'])
  a=x['left_anchor'];c=x['right_anchor']
  why=f"At baseline {x['baseline_pt']} pt the left numeral at {x['left_numeral_x_pt']} pt links to {a} on {x['left_page']}, the right numeral at {x['right_numeral_x_pt']} pt to {c} on {x['right_page']}. The intervening arrow starts at {x['arrow_x_pt']} pt."
  log('linked-'+t+'-'+str(j),'numbered implication order',g['pdf']+' p. '+x['page'],f'builds/{t}/ITEM_ARROWS.tsv, entry {j}, PDF '+h,why,kind=auto)
 if t=='debug':
  m=obj(b/'MARGINS.json');stats=read(b/'MARGINS.tsv')
  assert m['sha256']==h and m['source_pdf_sha256']==src and not m['flags'] and m['pages']==len(stats)==g['pages']
  assert sum(int(x['placements'])for x in stats)==m['placements']
  log('margin-ledger','final diagnostic margins',g['pdf'],'builds/debug/MARGINS.tsv '+sha(b/'MARGINS.tsv')+' and MARGIN_BOXES.tsv',f"All {m['placements']:,} placed notes are accounted for over {len(stats)} pages. No boxed note falls outside the sheet or in the body. All {m['metrics']-m['placements']} preliminary measurements are paired with placed notes.",kind=auto)
def warnings():
 folder=d/'structure/justifications'
 views={x['crop']:x for x in read(folder/'VIEWS.tsv')}
 assert len(views)==10
 for x in read(folder/'WARNINGS.tsv'):
  t=x['target'];g=obj(l/'builds'/t/'GATES.json')
  assert g['pdf_sha256']==x['pdf_sha256'] and g['saved_log_sha256']==x['saved_log_sha256']
  n=x['crop'];v=views.pop(n)
  assert v['verdict']=='clear' and sha(folder/n)==x['crop_sha256']==v['crop_sha256']
  assert float(x['left_reference_x'])<float(x['right_reference_x'])
  log('fork-'+n[:-4],'tableau branch reasons',g['pdf']+' p. '+x['page']+' row '+x['proof_row'],'records/ar-classical/structure/justifications/WARNINGS.tsv, log line '+x['engine_log_line']+', '+n+' '+x['crop_sha256'],v['observation'])
 assert not views
def trials():
 base=d/'proof_trials'
 origin='records/ar-classical/proof_trials/'
 maps=read(base/'CMAP.tsv')
 pages=read(base/'CMAP_BY_PAGE.tsv')
 assert len(maps)==3 and len(pages)==129
 for j,r in enumerate(maps):
  label=r['trial']+'/'+r['version']
  assert sha(base/label/'proofs.pdf')==r['pdf_sha256']
  block=pages[j*43:(j+1)*43]
  assert [z['lowercase_font_origins_sha256']for z in block]==[z['lowercase_font_origins_sha256']for z in pages[:43]]
  assert sum(int(z['traces'])for z in block)==int(r['traces'])==50479
  m=int(r['missing_symbol_maps'])
  log('glyph-names-'+str(j+1),'legacy font mapping trial',label,origin+'CMAP.tsv, CMAP_BY_PAGE.tsv and '+r['pdf_sha256'],f"The 43 trial pages have identical font and origin sequences across all three runs. The native traces contain {m} unmapped symbol positions and {r['left_double_arrows']} leftward double arrows. The other 46 continuations are components of native ligatures.",'finding' if m else 'pass',auto)
 views=base/'probe3/fixed/DETAILS.tsv'
 assert len(read(views))==10
 for j,r in enumerate(read(views),1):
  assert r['pdf_sha256']==maps[-1]['pdf_sha256'] and sha(views.parent/r['file'])==r['image_sha256'] and r['verdict']=='pass'
  log('order-trial-'+str(j),'isolated order and geometry trial',r['file'],origin+'probe3/fixed/DETAILS.tsv, '+r['image_sha256'],r['observations'])
 perms={r['state']:r for r in read(base/'PERMUTATION.tsv')}
 for j,r in enumerate(read(base/'PERMUTATION_VIEWS.tsv'),1):
  f=perms[r['state']];folder=base/f['folder']
  assert f['pdf_sha256']==r['pdf_sha256']==sha(folder/'proofs.pdf') and sha(folder/r['image'])==r['image_sha256']
  log('perm-trial-'+str(j),'restored permutation discharge',f["folder"]+' page '+r['page']+' pair '+r['pair'],origin+'PERMUTATION_VIEWS.tsv, '+r['image_sha256'],r['observation'],r['verdict'])
 a,b,c=(perms[k]for k in ('control','layout-trial','source'))
 assert a['non_native']=='2' and b['non_native']==c['non_native']=='0'
 assert all(b[k]==c[k]for k in ('rgb108_first','rgb108_second')) and a['layout_input_fixes_sha256']==c['layout_input_fixes_sha256']
 log('perm-choice','normalization discharge alphabets','OLP-0675, permutations.tex',origin+'PERMUTATION.tsv and PERMUTATION_LABELS.tsv','Both restored discharges now carry typed Arabic identifiers. All ten pairs use native glyphs. Matching rasters on both printed pages confirm that the direct source change reproduces the experimental layout substitution with the original Lua loader.',kind=auto)
def overlays():
 base=d/'proof_trials/overlay'
 root='records/ar-classical/proof_trials/overlay/'
 for t,n,reason in [
  ('complete',333,'The original complete printing placed every combining negation away from its intended relation. On page 347 the strokes landed on a parenthesis and on the barred zero.'),
  ('debug',309,'The same ink-to-relation comparison fails throughout the original diagnostic. Its barred numeral is on page 334, independently of the diagnostic margin layout.'),
  ('sets',8,'All eight example overlays missed their relations. The displayed set of rationals on page 2 also grouped two CMSY relation slots like a left-to-right decimal.'),
  ('basics',0,'The separate introductory section has no combining negations. Its precomposed nonmembership glyphs are outside this scan.')]:
  folder=base/'original'/t
  m=obj(folder/'SUMMARY.json')
  archived=D/'superseded'/('ar-classical-discharge' if t in ('complete','debug') else 'ar-classical-slash/builds')/t
  pdf=next(archived.glob('*-ar-classical.pdf'))
  assert sha(pdf)==m['pdf_sha256']and sha(folder/'PAIRS.tsv')==m['pairs_sha256']
  assert m['negations']==m['found']==n
  log('pre-relation-'+t,'initial transverse-stroke screen',pdf.name,root+'original/'+t+'/PAIRS.tsv, PDF '+sha(pdf),reason,'finding' if n else 'pass',auto)
 for trial in read(base/'INSPECTIONS.tsv'):
  name=trial['stage']
  folder=base/name;m=obj(folder/'SUMMARY.json')
  assert sha(folder/'proofs.pdf')==m['pdf_sha256']==trial['pdf_sha256']
  assert m['negations']==21 and m['intersections']==int(trial['filled'])and sha(folder/'PAIRS.tsv')==m['pairs_sha256']
  assert sha(folder/'sheet-01.png')==trial['image_sha256']
  log('pilot-relation-'+name,'isolated negation rendering',name+' in seven units',root+name+'/sheet-01.png and PAIRS.tsv, PDF '+m['pdf_sha256'],trial['observation'],trial['verdict'])
 extras=base/'extras'
 m=obj(extras/'TRIAL.json')
 blocks=collections.defaultdict(list)
 for r in read(extras/'OBSERVATIONS.tsv'):
  assert sha(extras/r['image'])==r['image_sha256']
  blocks[r['physical_page']].append(r)
 assert sum(map(len,blocks.values()))==m['images']==11
 for page,rows in blocks.items():
  assert len(set(r['result']for r in rows))==1
  reason=' '.join(dict.fromkeys(r['observation']for r in rows))
  log('isolated-signs-'+page,'nearby signs in the first printing',m['pdf_file']+' page '+page,root+'extras/OBSERVATIONS.tsv and '+str(len(rows))+' crops, PDF '+m['pdf_sha256'],reason,'finding' if rows[0]['result']=='fail' else 'pass')
def details(t,g):
 h=g['pdf_sha256'];pdf=g['pdf'];folder=d/'structure'
 root='records/ar-classical/structure/'
 f=folder/'relations'/t
 a=obj(f/'SUMMARY.json');pairs=read(f/'PAIRS.tsv')
 assert a['pdf_sha256']==h and a['negations']==len(pairs)==a['intersections'] and a['found']==0
 if t=='basics':why='The section reader still uses precomposed nonmembership. There is no combining negation to offset.'
 elif t=='sets':why='All eight former misses now have common ink, including the separately checked rational-number condition and the ordered pair examples.'
 else:
  pages={x['page']for x in pairs}
  why=f"{len(pairs)} combining negations on {len(pages)} pages have a coordinate strictly inside both contours. The horizontal stroke is used for each composite semantic tack."
 log('joined-relation-'+t,'final mathematical negation screen',pdf,root+'relations/'+t+'/PAIRS.tsv '+sha(f/'PAIRS.tsv')+', PDF '+h,why,kind=auto)
 for j,row in enumerate(read(f/'VISUAL.tsv'),1):
  assert row['pdf_sha256']==h and row['verdict']=='pass' and row['image_sha256']==sha(f/row['file'])
  log('sign-sheet-'+t+'-'+str(j),'magnified relation signs',pdf+' signs '+row['first']+'–'+row['last'],root+'relations/'+t+'/'+row['file']+' '+row['image_sha256'],row['observations'])
 fig=d/'figures'/t
 if (fig/'VISUAL.tsv').exists():
  for row in read(fig/'VISUAL.tsv'):
   assert row['pdf_sha256']==h and row['image_sha256']==sha(fig/row['image']) and row['verdict']=='pass'
   log('contact-'+t+'-'+row['index'],'diagram path and glyph',pdf+' p. '+row['page']+', path '+row['path'],'records/ar-classical/figures/'+t+'/'+row['image']+' '+row['image_sha256'],row['observation'])
 if t not in ['complete','debug']:return
 bars=folder/'bars'/t
 for row in read(bars/'VISUAL.tsv'):
  name=row['page'].zfill(4)+'.png'
  assert row['verdict']=='pass' and sha(bars/name)==row['image_sha256']
  log('bar-'+t+'-'+row['page'],'proof or table baselines',pdf+' p. '+row['page'],root+'bars/'+t+'/'+name+' '+row['image_sha256'],row['observation'])
 o=obj(folder/'proof_order'/(t+'.json'));assert o['sha256']==h
 z=o['categories']
 assert z['parallel-beta']==62 and z['parallel-beta-eta']==43
 why=f"Among {o['arrows']} arrows, {z['mathematical']} have a following mathematical glyph on the same baseline and to the left. All 62 parallel beta and 43 parallel beta-eta composites have heads to the left of both shaft components and labels in the expected order. The remaining transitions include seven linked pairs, two literal implications and {z['text-transition']+z['end-or-other-baseline']} prose or baseline changes."
 if t=='debug':
  why=why.replace('have a following mathematical glyph','have a following non-Scheherazade mathematical glyph').replace('prose or baseline changes','Scheherazade or baseline changes. The separate neighboring-glyph check distinguishes the typed mathematical initials')
 log('arrows-'+t,'all left double arrows',pdf,root+'proof_order/'+t+'_ARROWS.tsv and '+t+'.json, PDF '+h,why,kind=auto)
 tc=o['tag_classes']
 assert o['tag_findings']==0
 log('display-tags-'+t,'physical tag delimiters',pdf,root+'math_tags/'+t+'.tsv '+sha(folder/'math_tags'/(t+'.tsv')),f"Scheherazade glyph 12 opens the physical left and glyph 13 closes the physical right on {tc['automatic']} automatic tags, {tc['manual-symbol']} manual symbol candidates and {tc['manual-prose']} prose candidates. These paired outlines are checked independently of the CMap assignment.",kind=auto)
def table(t):
 f=d/'table_trials/release'/t
 a=obj(f/'TEST.json');g=obj(l/'builds'/t/'GATES.json')
 assert a['job']==t and a['pdf_sha256']==g['pdf_sha256']
 assert a['physical_header_matches'] and a['physical_rows_match']and a['numeric_source_check']
 assert a['crop_sha256']==sha(f/'TABLE.png')and a['values_sha256']==sha(f/'VALUES.tsv')
 rows=read(f/'VALUES.tsv')
 assert len(rows)==9 and all(x['matches']=='1'for x in rows)
 log('truth-grid-'+t,'split truth grid order',g['pdf']+' p. '+str(a['page']),'records/ar-classical/table_trials/release/'+t+'/TEST.json, VALUES.tsv '+a['values_sha256'],f"Right-to-left header glyphs run from {a['header_x_pt'][0]} to {a['header_x_pt'][-1]} PDF points. All nine rows of eight cells agree with the calculated and source values.",kind=auto)
def boxed():
 folder=d/'proof_trials/overlay'
 change,=read(folder/'BOXED_CHANGES.tsv')
 root='records/ar-classical/proof_trials/overlay/boxed/'
 base=folder/'boxed'
 assert sha(base/'ctrl'/change['file'])==change['before_sha256']
 edition=l/'repo'/change['file']
 if not edition.is_file():edition=Path('work/locale/ar-classical')/change['file']
 assert sha(edition)==change['after_sha256']
 for x in read(base/'VIEWS.tsv'):
  k=x['trial'];a=base/k;m=obj(a/'SUMMARY.json')
  assert sha(a/'proofs.pdf')==x['pdf_sha256']==m['pdf_sha256']
  assert sha(a/'sheet-01.png')==x['sheet_sha256'] and sha(a/'PAIRS.tsv')==m['pairs_sha256']
  assert m['negations']==3 and m['found']==int(k=='ctrl') and m['intersections']==3-m['found']
  log('boxed-'+k,'boxed entailment sign',m['target']+' reduced '+k,root+k+'/PAIRS.tsv and sheet-01.png '+x['sheet_sha256'],x['observation'],x['verdict'])
def endings():
 b=d/'toolchain/ending_trials'
 root='records/ar-classical/toolchain/ending_trials/'
 verified={}
 trials=read(b/'TRIALS.tsv')
 assert len(trials)==4
 for x in trials:
  ctx,k=x['context'],x['version']
  folder=b/ctx/k
  p=folder/'proofs.pdf'
  a=obj(folder/'QED.json')
  assert sha(p)==x['pdf_sha256']==a['pdf_sha256'] and sha(folder/'proofs.aux')==a['aux_sha256']
  assert sha(folder/'open-logic-remaining-layout.sty')==x['test_style_sha256'] and sha(folder/'ENDINGS.txt')==x['trace_sha256']
  assert a['numbered_proofs']==int(x['proof_starts']) and a['located']==int(x['squares'])==int(x['left_clear'])
  assert int(x['vertical_additions'])==(0 if k=='ctrl'else 7)
  assert (a['numbered_proofs']-a['located'])==(7 if k=='ctrl'else 0)
  if k=='fixed':
   assert a['equal_counts'] and not a['proof_page_flags']
   verified[ctx]=read(folder/'QED.tsv')
  why=f"The {a['pages']} pages have {a['numbered_proofs']} proof starts and {a['located']} unobstructed left squares. "
  why+=("Seven endings in vertical material lack a visible terminal." if k=='ctrl'else "Seven explicit terminals restore exact correspondence with the numbered anchors.")
  log('reduced-ends-'+ctx+'-'+k,'terminal in vertical material',ctx+' '+k,root+ctx+'/'+k+'/QED.json, PDF '+a['pdf_sha256'],why,'finding' if k=='ctrl' else 'pass',auto)
 seen=set()
 for x in read(b/'VIEWS.tsv'):
  ctx,j=x['context'],x['proof'];m=verified[ctx][int(j)-1]
  assert m['decision']=='left-clear' and all(x[v]==m[v]for v in ('page','x0_pt','y0_pt'))
  assert sha(b/x['crop'])==x['crop_sha256'] and x['verdict']=='clear'
  assert (ctx,j) not in seen
  seen.add((ctx,j))
  log('reduced-view-'+ctx+'-'+j,'repaired terminal detail',ctx+' trial proof '+j+', physical '+x['page'],root+x['crop']+' '+x['crop_sha256'],x['observation'])
 assert len(seen)==14
def mark():
 for t in ('complete','debug'):
  folder=D/'superseded/ar-classical-mark'/t/'reader'
  root='records/superseded/ar-classical-mark/'+t+'/reader/'
  g=obj(folder/'SUMMARY.json');q=obj(folder/'marks/QED.json');a=obj(folder/'rel/SUMMARY.json')
  pdf=q['pdf']
  h=sha(folder.parent/pdf)
  assert g['sha256']==h==q['pdf_sha256']==a['pdf_sha256']
  assert not g['flagged_pages'] and g['sequent_reversals']==g['reversed_rules']==g['reversed_pairs']==g['misplaced_numbers']==0
  assert len(read(folder/(t+'_ARROWS.tsv')))==g['arrows'] and len(read(folder/'HEALTH.tsv'))==0
  log('interim-order-'+t,'preliminary rule and implication scan',pdf,root+'SUMMARY.json and '+t+'_ARROWS.tsv, PDF '+h,f"Of {g['arrows']} arrows, the seven linked pairs and two literal pairs have native order. All {g['rule_groups']} sequent groups and both numbered rules pass the interim orientation screen.",kind=auto)
  assert not q['equal_counts'] and len(read(folder/'marks/QED.tsv'))==q['located']<q['numbered_proofs']
  log('interim-terminal-'+t,'earlier book proof counts',pdf,root+'marks/QED.json and QED.tsv, PDF '+h,f"The auxiliary file lists {q['numbered_proofs']} numbered proofs but the PDF has {q['located']} left squares. Proof-to-page bindings in this printing are unusable after the first mismatch.",'finding',auto)
  failed,=[x for x in read(folder/'rel/PAIRS.tsv')if x['verdict']=='finding']
  m=obj(folder/'rel/MISS.json')
  assert failed['relation_code']=='U+22A8' and m['screen_index']==failed['index'] and m['page']==failed['page']
  assert m['pdf_sha256']==h and m['crop_sha256']==sha(folder/'rel/MISS.png')and a['pairs_sha256']==sha(folder/'rel/PAIRS.tsv')
  log('interim-slash-'+t,'semantic tack with adjacent box',pdf+' p. '+m['page'],root+'rel/PAIRS.tsv, MISS.png '+m['crop_sha256'],f"Of {a['negations']} combining negations, {a['intersections']} share ink with the expected sign. The remaining transverse stroke lies over the Arabic word immediately to the right of the two-bar tack. Both bars are unmarked.",'finding')
  e=obj(folder/'fig/EDGES.json');images=read(folder/'fig/VISUAL.tsv')
  assert e['pdf_sha256']==h and len(e['exception_details'])==len(images)
  for x in images:
   assert h==x['pdf_sha256'] and sha(folder/'fig'/x['image'])==x['image_sha256'] and x['verdict']=='pass'
   log('interim-contour-'+t+'-'+x['index'],'interim drawing contour',pdf+' p. '+x['page']+', path '+x['path'],root+'fig/'+x['image']+' '+x['image_sha256'],x['observation'])
def warm(t,k=1,partial=False):
 base=D/'superseded/ar-classical-warm'/t/str(k)
 m=obj(base/'METADATA.json');h=sha(base/m['pdf'])
 assert m['pdf_sha256']==h and m['target']==t and m['printing']==k
 assert sha(base/'SOURCE.tsv')==m['source_sha256']and sha(base/'RGB108.tsv')==m['rgb_sha256']
 root='records/superseded/ar-classical-warm/'+t+'/'+str(k)+'/'
 table='INSPECTED.tsv' if partial else 'READINGS.tsv'
 prepared={int(x['page'])for x in read(base/'INSPECTED.tsv')}if (base/'INSPECTED.tsv').is_file()else set()
 entries=read(base/table)
 assert (partial or len(entries)==m['pages'])and len(set(x['page']for x in entries))==len(entries)
 source=read(base/'SOURCE.tsv');rgb=read(base/'RGB108.tsv')
 for x in entries:
  i=int(x['page']);y=source[i-1];z=rgb[i-1]
  assert str(i)==x['page']==y['page']==z['page']
  assert x['pdf_sha256']==y['native_pdf_sha256']==h and x['image_sha256']==y['image_sha256']==z['image_sha256']
  prior=Path('acrepair'if t=='complete'else'acresolved')/t/'passes'/str(k)/'review/view'/f'{i:04d}.png'
  if prior.is_file():assert sha(prior)==x['image_sha256']
  log('early-'+t+'-'+str(k)+'-'+str(i),'earlier physical page inspection',x['pdf']+' physical '+str(i),root+('INSPECTED.tsv' if (base/'INSPECTED.tsv').is_file()and i in prepared else 'READINGS.tsv')+' and RGB108.tsv, PNG '+x['image_sha256'],x['observations'],x['verdict'])
def resolved_standalones():
 root=D/'superseded/ar-classical-mark'
 for t in ('sets','basics'):
  v=d/'structure'
  q=v/'qed'/t
  r=v/'relations'/t
  g=obj(l/'builds'/t/'GATES.json')
  j=obj(r/'SUMMARY.json')
  h=g['pdf_sha256']
  assert sha(l/'builds'/t/g['pdf'])==h==j['pdf_sha256']==obj(q/'QED.json')['pdf_sha256']
  same=read(l/('PAGE_RECORDS_'+t+'.tsv'))
  earlier=read(root/('PAGE_RECORDS_'+t+'.tsv'))
  assert [x['image_sha256']for x in same]==[x['image_sha256']for x in earlier]
  assert j['found']==0 and obj(q/'QED.json')['equal_counts']
  evidence='records/ar-classical/structure/relations/'+t+'/PAIRS.tsv, PDF '+h
  if t=='sets':
   assert j['intersections']==8
   a,=read(r/'VISUAL.tsv')
   assert a['pdf_sha256']==h and sha(r/a['file'])==a['image_sha256']
   log('new-sets-slashes','latest standalone relation strokes',g['pdf'],evidence+' and '+a['file']+' '+a['image_sha256'],a['observations'])
   assert len(read(q/'QED_BINDINGS.tsv'))==2
   for b,c in zip(read(q/'QED_BINDINGS.tsv'),read(q/'CLEARANCE.tsv'),strict=True):
    n=b['proof']; p=b['physical_end']
    assert p==c['page'] and b['page_marker']==c['marker'] and c['result']=='pass'
    why=f"The amended terminal hook leaves the square of proof {n} at the left. It ends on physical {p}, in the interval anchored by {b['anchor']}. The measured rim separation, capped at 2.5 PDF points, is {c['outer_gap_capped_2.5pt']}."
    log('new-sets-end-'+n,'reprinted chapter ending',g['pdf'],'records/ar-classical/structure/qed/sets/CLEARANCE.tsv and QED_BINDINGS.tsv, PDF '+h,why,kind=auto)
  else:
   assert not j['negations'] and not read(q/'QED_BINDINGS.tsv')
   log('new-basics-shapes','reprinted section symbols',g['pdf'],evidence+' and structure/qed/basics/QED.json','The section still has no numbered proof or combining overlay. Its only page renders exactly as on the preceding standalone print.',kind=auto)
if __name__=='__main__':
 for t in sys.argv[1:]:
  if t=='warnings':warnings()
  elif t.startswith('scan_'):scans(t[5:])
  elif t=='tables':table('complete');table('debug')
  elif t=='overlays':overlays()
  elif t=='resolved_standalones':resolved_standalones()
  elif t in ('mark','boxed','endings'):globals()[t]()
  elif t in ('warm_complete','warm_debug'):warm(t.split('_')[1])
  elif t=='warm_partial':warm('debug',partial=True)
  elif t=='trials':trials()
  else:proofs(t)
