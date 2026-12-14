# SPDX-License-Identifier: MIT
"""Final Classical Arabic reader gate. Hash all source, health, detail and inspection receipts in their target."""
from reader_common import *
import ast,gzip,pathlib
from reader_order import S,P,D
import collections,relations,figures
def auxiliary_parser():
 parser=Path('src/ar-classical/build_ar_classical.py')
 names=['inspect_olp_links']
 funcs=[a for a in ast.parse(parser.read_text()).body if isinstance(a,ast.FunctionDef)and a.name in names]
 assert [a.name for a in funcs]==names
 gl=dict(pathlib=pathlib,gzip=gzip,json=json)
 exec(compile(ast.Module(funcs,[]),'reader-inspection','exec'),gl)
 return gl[names[0]],sha(parser)
def detail_records(t):
 lines=[x.split(' ',2)for x in sys.stdin.read().splitlines()if x.strip()]
 result=[]
 for name,folder in [('VIEWS',D),('IMPLICATIONS',P),('ITEMS',P),('PREMISES',P),('CONVERSIONS',P)]:
  rec=read(folder/(t+'-'+name+'.tsv'))
  sheets=read(folder/(t+'-'+name+'-sheets.tsv'))
  for z in sheets:
   assert sha(folder/t/z['file'])==z['sha256']
   a,b=int(z['first']),int(z['last'])
   assert 0<a<=b<=len(rec)
   assert all(sha(folder/t/q['image'])==q['image_sha256']for q in rec[a-1:b])
   s=lines.pop(0)
   assert s[0]==name and s[1]==str(a)+'-'+str(b) and len(s[2])>20,(s,name,a,b)
   result.append([name,a,b,','.join(x['physical_page']for x in rec[a-1:b]),z['file'],z['sha256'],s[2],'pass'])
 assert not lines
 dump(P/(t+'_VISUAL.tsv'),'group first last physical_pages sheet image_sha256 observations verdict',result)
def gate(t):
 p,b,d=paths(t)
 pdf=d/p.name;h=sha(pdf)
 g=load(d/'GATES.json')
 k=load(d/'RENDER_GUARD.json')
 n=g['pages']
 assert g['automatic_gate'] and g['pdf_sha256']==k['pdf_sha256']==h
 assert sha(d/'NATIVE.json')==g['native_record_sha256'] and sha(d/p.with_suffix('.log').name)==g['saved_log_sha256']
 assert g['source_pdf_sha256']==sha(p) and g['engine_log']==sha(p.with_suffix('.log'))
 assert k['overflow_threshold_commands']==0 and k['pages_compared_at_108dpi']==n
 assert all(g[f]==0 for f in ('notdef','raw_markers','empty_pages','ascii_udf','position_flags','outline_flags','tex_errors','missing_character','undefined_ref','undefined_citation','duplicate_label','over_2pt','need_rerun'))
 assert k['bound_inputs_sha256']==load(d/'RECORDER.json')['input_binding_sha256']==sha(R/'toolchain'/f'INPUT_BINDING_{t}.tsv')
 cert=pdf.with_suffix('.olp-links.json.gz')
 assert sha(cert)==g['audit_sha256']
 parser,ph=auxiliary_parser()
 j=parser(cert)
 assert j['exists'] and j['all_glyphs_covered_and_foreign_ink_disjoint'] and j['both_complete_byte_inverses_verified']
 assert j['page_count']==n and j['link_count']==k['links']==g['rectangles']
 assert g['source_rectangles']==len(read(d/'SOURCE_URLS.tsv')) and all(r['path_ok']=='True' for r in read(d/'SOURCE_URLS.tsv'))
 q=S/'qed'/t
 m=load(q/'QED.json');u=load(q/'CLEARANCE.json')
 qm=dict(left_qeds=m['horizontal_pair_screen'].get('left',0),right_qeds=m['horizontal_pair_screen'].get('right',0))
 assert qm['right_qeds']==0
 assert m['pdf_sha256']==h==u['pdf_sha256'] and m['compiled_pdf_sha256']==g['source_pdf_sha256']
 assert m['aux_sha256']==sha(p.with_suffix('.aux')) and m['equal_counts'] and not m['proof_page_flags'] and not m['other_pairs']
 assert m['numbered_proofs']==m['located']==len(read(q/'QED_BINDINGS.tsv'))==qm['left_qeds']==u['measured']
 assert sha(q/'CLEARANCE.tsv')==u['table_sha256'] and u['outside_first_fifth']==u['inspect']==u['inner_pixels']==0
 near=[z for z in read(q/'QED.tsv')if z['decision']!='left-clear']
 assert len(near)==len(read(q/'QED_REVIEW.tsv'))
 clips=[]
 for z,r in zip(near,read(q/'QED_REVIEW.tsv'),strict=True):
  assert r['page']==z['page'] and r['marker']==z['marker'] and r['verdict']=='pass'
  fn=f"page-{int(r['page']):04d}-mark-{int(r['marker']):02d}.png"
  clips.append([r['page'],r['marker'],fn,sha(q/'closeups'/fn)])
 dump(q/'DETAILS.tsv','page marker file image_sha256',clips)
 fig=R/'figures'/t
 a=load(fig/'EDGES.json')
 assert a['pdf_sha256']==h and a['pages']==n
 fig_receipts=figures.evidence(fig,a)
 l=S/'latin_order'
 latin=load(l/(t+'.json'))
 assert latin['pdf_sha256']==h and latin['reverse']==0 and latin['evidence_sha256']==sha(l/(t+'.tsv'))
 o=load(P/(t+'.json'))
 assert o['sha256']==h and o['pages']==n and not o['flagged_pages']
 assert not any(o[key]for key in ('sequent_reversals','reversed_rules','reversed_pairs','misplaced_numbers','tag_findings','displaced_conversions'))
 for f,hsh in o['files'].items():assert sha(S/f)==hsh
 reviews=read(P/(t+'_VISUAL.tsv'))
 assert all(v['verdict']=='pass'for v in reviews)
 for name,folder in [('VIEWS',D),('IMPLICATIONS',P),('ITEMS',P),('PREMISES',P),('CONVERSIONS',P)]:
  z=[v for v in reviews if v['group']==name]
  s=read(folder/(t+'-'+name+'-sheets.tsv'))
  assert [(v['sheet'],v['image_sha256'])for v in z]==[(w['file'],w['sha256'])for w in s]
  covered=[]
  for v in z:
   assert sha(folder/t/v['sheet'])==v['image_sha256']
   covered.extend(range(int(v['first']),int(v['last'])+1))
  rec=read(folder/(t+'-'+name+'.tsv'))
  assert covered==list(range(1,len(rec)+1))
  assert all(sha(folder/t/q['image'])==q['image_sha256']for q in rec)
 pages=L/f'PAGE_RECORDS_{t}.tsv'
 assert sha(d/'PAGE_HEALTH.tsv')==g['health_sha256']
 assert len(read(pages))==n
 for i,(row,hlt,ident,words) in enumerate(zip(*(read(x) for x in (pages,d/'PAGE_HEALTH.tsv',d/'IDENTITY.tsv',d/'ASCII_UDF.tsv')),strict=True),1):
  assert row['edition']=='ar-classical' and row['pdf']==pdf.name and row['verdict']=='pass' and row['observations'].strip()
  assert row['pdf_sha256']==ident['pdf_sha256']==words['pdf_sha256']==h
  assert row['page']==hlt['page']==ident['page']==words['page']==str(i)
  assert row['image_sha256']==ident['image_sha256']==hlt['image_sha256']==sha(d/'view'/f'{i:04d}.png')
  assert hlt['plain_rgb108_sha256']==ident['rgb108_sha256']
  assert hlt['notdef']==hlt['raw_markers']==words['ascii_udf']=='0' and int(hlt['ink_pixels'])>0
 paths_to_bind=[pages]+[d/f for f in ['GATES.json','NATIVE.json','RECORDER.json','RENDER_GUARD.json','IDENTITY.tsv','PAGE_HEALTH.tsv','ASCII_UDF.tsv','OUTLINE_FLAGS.tsv','POSITION_FLAGS.tsv','SOURCE_URLS.tsv','OVERFLOW_CONTROLS.tsv']]+[q/f for f in ['QED.json','QED.tsv','QED_BINDINGS.tsv','QED_REVIEW.tsv','DETAILS.tsv','CLEARANCE.json','CLEARANCE.tsv']]+[fig/'EDGES.json',fig/'CONTACTS.tsv',l/(t+'.json'),P/(t+'.json'),P/(t+'_VISUAL.tsv')]
 narrow=[r for r in read(q/'CLEARANCE.tsv') if float(r['outer_gap_capped_2.5pt'])<=.22]
 assert len(narrow)==u.get('narrow',0)
 if narrow:
  cert=q/'NARROW.tsv'
  assert sha(cert)==u['narrow_sha256']
  paths_to_bind.append(cert)
  for measure,note in zip(narrow,read(cert),strict=True):
   assert h==note['pdf_sha256'] and note['verdict']=='clear'
   assert (measure['page'],measure['marker'])==(note['page'],note['marker'])
   assert 0<float(note['verified_clear_band_pt'])==float(measure['outer_gap_capped_2.5pt'])
   assert float(note['raster_pt'])<=.22 and sha(q/note['file'])==note['image_sha256']
   assert any((r['page'],r['marker'])==(measure['page'],measure['marker']) for r in near)
 if t in BOOKS:
  from outline_archive import ROOT
  old=ROOT/t/'builds'/pdf.name
  before=old.with_suffix('.olp-links.json.gz')
  titles=load(d/'OUTLINE.json')
  revision={k:v for k,v in titles.items() if k!='final_sha256'}
  assert titles['final_sha256']==h and revision['previous_sha256']==sha(old)
  assert revision['previous_certificate_sha256']==sha(before)
  assert revision['title_count']==len(read(d/'OUTLINE.tsv')) and revision['changes_sha256']==sha(d/'OUTLINE.tsv')
  assert revision['toc_sha256']==sha(p.with_suffix('.toc'))
  assert revision['script_sha256']==sha(Path(__file__).with_name('outline_apply.py'))
  assert revision['title_script_sha256']==sha(Path(__file__).with_name('outline_titles.py'))
  report=json.loads(gzip.decompress(pdf.with_suffix('.olp-links.json.gz').read_bytes()))
  previous=json.loads(gzip.decompress(before.read_bytes()))
  assert report['outline_revision']==revision
  assert all(report[key]==value for key,value in previous.items()if key not in ('inverses','final_bytes','final_pdf_sha256'))
  assert pdf.read_bytes()[:revision['previous_bytes']]==old.read_bytes()
  assert revision['all_existing_objects_identical_except_listed_titles'] and revision['unchanged_link_actions_and_108dpi_images']
  paths_to_bind.extend([d/'OUTLINE.tsv',d/'OUTLINE.json'])
  log=p.with_suffix('.log').read_text(errors='replace')
  assert all(log.count(a)==1 for a in ('OL-CLASSICAL-MATH-CMAP=glyph-names','OL-CLASSICAL-RTL-MATH=native-mathdirection-TRT','OL-LAYOUT-RUNTIME-GUARDS=PASS'))
  bars=S/'bars'/t
  stats=load(bars/'RESULT.json')
  assert h==stats['pdf_sha256'] and stats['baselines_sha256']==sha(bars/'BASELINES.tsv')
  assert stats['details_sha256']==sha(bars/'DETAILS.tsv')
  assert stats['candidates']>1000 and stats['flagged_pages']==len(read(bars/'VISUAL.tsv'))
  flagged={r['page']for r in read(bars/'BASELINES.tsv')if r['disposition'].startswith('inspect-')}
  assert flagged=={r['page']for r in read(bars/'VISUAL.tsv')}
  for bar,ex in zip(read(bars/'DETAILS.tsv'),read(bars/'VISUAL.tsv'),strict=True):
   assert bar['page']==ex['page'] and ex['image_sha256']==bar['image_sha256']==sha(bars/bar['file']) and ex['verdict']=='pass'
  paths_to_bind.extend([bars/'RESULT.json',bars/'VISUAL.tsv'])
  assert len(read(d/'ITEM_ARROWS.tsv'))==o['linked_pairs']==7
  assert all(z['pdf_sha256']==h and z['verdict']=='pass' for z in read(d/'ITEM_ARROWS.tsv'))
  assert len(reviews)>0 and o['rule_groups']==31 and o['conversions']==dict(reduction=6,permutation=3)and o['numbered_rules']==2 and o['implication_views']==9
  assert len(read(d/'DISCHARGE.tsv'))>=10 and all(z['pair']=='native' for z in read(d/'DISCHARGE.tsv'))
  paths_to_bind.extend([d/'ITEM_ARROWS.tsv',d/'DISCHARGE.tsv'])
  prior=sorted(Path('run/records/superseded/ar-classical-warm',t).glob('*/READINGS.tsv'))
  if prior:
   import warm_review
   assert len(prior)==1
   warm_review.finish(t,int(prior[0].parent.name))
   paths_to_bind.append(d/'RETAINED_VIEWS.tsv')
 else:assert not reviews
 nsign,receipts=relations.evidence(t,h)
 paths_to_bind.extend(receipts+fig_receipts)
 paths_to_bind.append(d/'SHEETS.tsv')
 info=dict(target=t,negation_ink_intersections=nsign,status='pass',pdf=pdf.name,pdf_sha256=h,source_pdf_sha256=g['source_pdf_sha256'],pages=n,reviewed_pages=n,
  page_records_sha256=sha(pages),order_detail_sheets=len(reviews),magnified_ending_count=len(near),
  proof_starts=m['numbered_proofs'],left_endings=qm['left_qeds'],right_endings=qm['right_qeds'],closest_ink_pt_capped_2_5=u['minimum_rim_pt'],
  application_parser_sha256=ph,ink_geometry=j,diagram_paths_screened=a.get('screened',0),unresolved_diagram_contacts=0,accents_and_latin_runs=latin['latin_runs'],
  implication_arrows=o['arrows'],numbered_rule_labels=o['numbered_rules'],rule_groups=o['rule_groups'],proof_conversions=o['conversions'],
  linked_implications=o['linked_pairs'],literal_implications=o['categories'].get('literal-implication',0),formula_tags=o['tag_classes'],reports={str(z.relative_to('run')):sha(z) for z in paths_to_bind})
 save(d/'READER_CHECKS.json',info)
 print(t,n,'pages and',info['left_endings'],'proofs checked.',sha(d/'READER_CHECKS.json'))
if __name__=='__main__':
 assert __debug__
 for t in sys.argv[2:]:(detail_records if sys.argv[1]=='details'else gate)(t)
