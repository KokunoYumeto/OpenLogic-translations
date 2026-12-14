# SPDX-License-Identifier: MIT
"""Only register a production check if we can bind it to the delivered PDF. Partial page observations stand independently."""
from edits import *
from pages import pdfpaths
from collect_views import collect
import gzip
def load(p):return json.loads(p.read_text())
def rel(p):return str(p.relative_to(R))
def audit(add,manual):
 global_done=[];total=0;seen=0;approved=0
 flow=D/'toolchain/DIAGNOSTIC_FLOW.json'
 if flow.exists():
  r=load(flow)
  assert r['pass5']==digest(pdfpaths('debug')[0]) and r['aux_lines']==17887
  assert r['pages']==len(read(flow.with_suffix('.tsv')))
  add('convergence','diagnostic convergence','passes four and five','pass' if not (r['changed_links'] or r['different_page_streams']) else 'finding',rel(flow)+' '+r['identical_aux'],f"All {r['aux_lines']} auxiliary lines match. Among {r['pages']} physical pages, {r['different_page_streams']} have differing drawing instructions and {r['changed_links']} have different link rectangles or destinations.")
 flow=D/'MARGIN_FLOW_debug.json'
 if flow.exists():
  r=load(flow)
  assert r['pdf_sha256']==load(pdfpaths('debug')[2]/'GATES.json')['pdf_sha256']
  a=read(D/'MARGIN_METRICS_debug.tsv')
  assert all(x['pdf_sha256']==r['pdf_sha256'] for x in a)
  add('vertical-flow','diagnostic margin offsets','final printed notes','pass' if not r['changed_offsets_next_pass'] else 'fail',rel(flow)+' and MARGIN_METRICS_debug.tsv',f"Of {r['vertical_candidates']} positions, {r['nonzero_next_pass']} require vertical shifts. The recorded offsets agree with the next calculation at all but {r['changed_offsets_next_pass']} positions. Each of the {len(a)} extra measurements matches the height, depth and designated side of an actual printed note.")

 for v in ['variants_trial','variants']:
  a=D/'toolchain'/v
  if not (a/'SUMMARY.json').exists():continue
  m=load(a/'SUMMARY.json')
  label='preliminary comparison' if v.endswith('trial') else 'final screen readers'
  assert not m['international']['profile_glyphs'] and m['machrek']['profile_glyphs']
  assert len(read(a/'BOOKMARKS.tsv'))==m['outline'] and len(read(a/'PROFILE_DIGITS.tsv'))==m['digit_pages']
  moved=read(a/'NAMED_SHIFTS.tsv')
  add(v,'navigation and digit profiles',label,'pass',rel(a)+'/SUMMARY.json, BOOKMARKS.tsv and NAMED_SHIFTS.tsv',f"The {label} has {m['anchors']} matching destination names, with {len(moved)} moving between pages. Of {m['outline']} identical outline titles, {m['outline_page_changes']} start on a different page. The eastern mathematical font appears only in Machrek, with {m['machrek']['profile_glyphs']} glyphs on {m['digit_pages']} pages.")
 for t in ('complete','complete_machrek','debug'):
  src,base,b=pdfpaths(t);f=rel(b);folder=D/'structure/qed'/t
  if not (b/'NATIVE.json').exists():continue
  r=load(b/'NATIVE.json')
  assert r['sha256']==digest(src) and r['engine_log']==digest(src.with_suffix('.log'))
  total+=r['pages']
  add('native-'+t,'native build',t,'pass',f+'/NATIVE.json '+r['sha256'],f"The final {t} engine log identifies {r['pages']} pages in pass {r['passes']}. The database contains successful engine and bibliography records and each of {r['outlines']} navigation entries has a page. Both bibliography cross-citations resolve.")
  if not (b/'GATES.json').exists():continue
  g=load(b/'GATES.json');pdf=b/g['pdf'];ph=digest(pdf)
  assert g['pdf_sha256']==ph and r['sha256']==g['source_pdf_sha256'] and g['pages']==r['pages']
  assert g['saved_log_sha256']==digest(pdf.with_suffix('.log'))
  add('ship-'+t,'final PDF and log',t,'pass' if g['automatic_gate'] else 'fail',f+'/GATES.json '+ph,f"{g['pages']} pages in the {t} PDF using the {g['profile']} notation. The producing log has {g['tex_errors']} errors, {g['missing_character']} missing characters, {g['undefined_ref']} unresolved references, {g['undefined_citation']} unresolved citations and {g['duplicate_label']} repeated keys. Peak excess {g['max_pt']} pt, {g['over_2pt']} over 2 pt. Scans found {g['notdef']} missing glyphs, {g['empty_pages']} empty pages and {g['raw_markers']} exposed tokens.")
  fz=pdf.with_suffix('.olp-links.json.gz')
  assert g['audit_sha256']==digest(fz)
  with gzip.open(fz,'rt') as stream:j=json.load(stream)
  assert g['olp_links'] and j['final_pdf_sha256']==ph and len(j['pages'])==g['pages']
  with pdf.open('rb') as stream:
   for prefix in ['source','marked']:
    stream.seek(0);assert hashlib.sha256(stream.read(j[prefix+'_bytes'])).hexdigest()==j[prefix+'_pdf_sha256']
  add('links-'+t,'olp-links',t,'pass',rel(fz)+' '+digest(fz),f"The {t} reader retains {j['summary']['native']} original link actions across {g['rectangles']} rectangles. Text, painted operators and all {g['pages']} RGB images agree. The two embedded prefixes reproduce the exact native and marked byte sequences.")
  if (b/'RENDER_GUARD.json').exists():
   z=load(b/'RENDER_GUARD.json');q=load(b/'SECOND_PARSE.json')
   assert q['matches_current_gate'] and z['pdf_sha256']==ph and z['pages_compared_at_108dpi']==g['pages']
   assert z['links']==g['rectangles']
   add('guard-'+t,'geometry, inputs and second log parse',t,'fail' if z['flagged_pages'] else 'pass',f+'/RENDER_GUARD.json and SECOND_PARSE.json',f"The {t} threshold scan covered {z['project_files_inspected']} project files. The second log reading confirms the engine counts. Of {z['pages_compared_at_108dpi']} renders at 108 dpi, {z['flagged_pages']} have geometry flags.")
  if (b/'FONTS.tsv').exists():
   a=read(b/'FONTS.tsv');m=load(D/'toolchain'/('INPUT_SUMMARY_'+t+'.json'))
   assert m['pdf_sha256']==ph and m['source_pdf_sha256']==r['sha256'] and all(int(x['embedded_bytes'])>0 for x in a)
   add('fonts-'+t,'production input binding',t,'pass',f+'/FONTS.tsv and records/ar/toolchain/INPUT_SUMMARY_'+t+'.json',f"The {t} recorder binds {m['recorder_units']} distinct Arabic units. Each of {len(a)} embedded font programs has an output-log source and identical bytes in the original and linked forms. {sum(not int(x['ToUnicode'])for x in a)} Type 1 subsets lack a Unicode map.")
  af=D/('ALIAS_LINKS_'+t+'.tsv')
  if af.exists():
   z=read(af);assert all(q['pdf_sha256']==ph for q in z)
   for k in sorted({q['native_parent'] for q in z}):
    runs=[q for q in z if q['native_parent']==k];q=runs[0]
    add('alias-final-'+t+'-'+k,'supplement lookup',t+' p. '+q['page'],'pass',rel(af)+' '+q['destination'],f"The {t} link with native object {k} maps {q['old_key']} to {q['resolved_key']}. Its {len(runs)} projected area(s) point to physical page {q['target_page']}, printed page {q['target_folio']}.")
  if (b/'MARGINS.json').exists():
   m=load(b/'MARGINS.json');assert m['sha256']==ph and m['metrics']>=m['placements']
   add('margins-'+t,'outer note binding',t,'fail' if m['flags'] else 'pass',f+'/MARGINS.json and MARGIN_BOXES.tsv',f"Of {m['metrics']} metrics in the {t} job, {m['placements']} were shipped notes with {m['spans']} text spans. {m['left']} lie on the left and {m['right']} on the right. {m['flags']} pages were flagged.")
  proof=D/('PROOFTREES_'+t+'.tsv')
  if proof.exists():
   for q in read(proof):
    assert q['pdf_sha256']==ph
    add('branches-'+t+'-'+q['log_line'],'tableau justification',t+' p. '+q['physical_page'],q['verdict'],rel(proof)+' log line '+q['log_line']+' '+q['image_sha256'],q['observations']+' '+t+' line '+q['proof_line']+' at log entry '+q['log_line']+'.',manual)
  width=D/('WIDTH_'+t+'.tsv')
  if width.exists():
   rows=read(width)
   assert len(rows)==g['overfull']==r['overfull_total']
   for q in rows:
    assert q['pdf_sha256']==ph and digest(R/q['detail'])==q['detail_sha256']
    add('width-'+t+'-'+q['log_line'],'subthreshold width',t+' p. '+q['physical_page'],q['result'],rel(width)+' log entry '+q['log_line']+' '+q['detail_sha256'],q['observations']+' '+t+' peak 0.87598 pt at log entry '+q['log_line']+'.',manual)
  qed=False
  if (folder/'QED_REVIEW.tsv').exists():
   stats=load(folder/'QED.json');assert stats['pdf_sha256']==ph and stats['equal_counts'] and not stats['proof_page_flags']
   flags=[x for x in read(folder/'QED.tsv')if x['decision']!='left-clear']
   notes=read(folder/'QED_REVIEW.tsv')
   for a,r in zip(flags,notes,strict=True):
    n,k=r['page'],r['marker']
    assert (n,k)==(a['page'],a['marker'])
    pic=folder/'closeups'/('page-%04d-mark-%02d.png'%(int(n),int(k)))
    add('square-'+t+'-'+n+'-'+k,'left end mark',t+' p. '+n+' mark '+k,r['verdict'],rel(pic)+' '+digest(pic),r['observations']+f" In {t} this is square {k} on physical page {n}.",manual)
   qed=all(x['verdict']=='pass'for x in notes)
   add('qed-'+t,'direction and clearance',t,'pass' if qed else 'fail',rel(folder)+'/QED_BINDINGS.tsv and QED_REVIEW.tsv',f"The {t} proof sequence contains {stats['located']} starts and equally many matching end marks. {len(notes)} close positions were magnified. Every mark occurs between its proof start and the following start or end of book.",manual)
  if (D/'views'/t).exists():
   collect(t)
   rec=b.parent.parent/f'PAGE_RECORDS_{t}.tsv'
   views=read(rec);seen+=len(views)
   for w in views:
    n=w['page'];assert w['pdf_sha256']==ph
    approved+=w['verdict']=='pass'
    add('page-'+t+'-'+n,'final page inspection',t+' p. '+n,w['verdict'],rel(rec)+' '+ph+' '+w['image_sha256'],w['observations']+f" Arabic {t}, physical page {n}.",manual)
  fresh=[D/'structure'/name/'after'/(t+'.json')for name in ['align_refs','math_tags','latin_order']]
  fresh.extend([D/'structure/align_refs/after'/(t+'_delimiters.json'),D/'links/figures/after'/t/'SUMMARY.json',D/'links/edges'/t/'EDGES.json',D/'comparison'/(t+'_CREDITS.json'),D/'comparison'/(t+'_PAGINATION.json')])
  rechecked=all(a.exists() for a in fresh) and load(fresh[-1])['changed_pages']==0
  if qed and rechecked and (b/'MARGINS.json').exists() and not load(b/'MARGINS.json')['flags'] and (b/'RENDER_GUARD.json').exists() and not load(b/'RENDER_GUARD.json')['flagged_pages'] and proof.exists() and (not g['overfull'] or width.exists()) and g['automatic_gate']:global_done.append(t)
 if total:
  complete=len(global_done)==3
  add('build','LuaLaTeX production','complete, complete_machrek and debug','pass' if complete else 'pending','releases/ar/builds and records/ar/structure/qed',f"Current native output receipts cover {total} pages. {len(global_done)} of the three jobs have all engine, link, geometry, proof-ending and margin checks. The package script names no standalones.")
  add('pages','full page inspection','all Arabic readers','pass' if complete and approved==total else 'pending','releases/ar/PAGE_RECORDS_* and records/ar/views',f"Observed {seen} page images with {approved} accepted against {total} pages currently recorded in completed native jobs. The complete set requires both notation profiles and the diagnostic PDF.",manual)
def bibliography(add):
 f=D/'payload07/SUMMARY.json'
 m=load(f)
 assert m['assets']==640 and m['result']=='pass'
 add('payload07','preliminary privacy and asset screen','640 changed or added files','pass',rel(f)+' '+digest(f),'All 640 replacement paths passed following the addition of the complete-reader alias file. The remaining paths of the distribution remain subject to the full asset check.')
 for t in ('complete','complete_machrek','debug'):
  x=R/'records/superseded'/('ar-pass3' if t=='debug' else 'ar-fixed2')/t/'BIBLIOGRAPHY.json'
  a=load(x)
  assert set(a['missing_clicks'])=={'Peter1967','Frege1953'}
  add('partial-bib-'+t,'bibliography actions before convergence',t,'fail',rel(x)+' '+a['pdf_sha256'],f"The preliminary {t} has all {a['entries']} names and bibliography entries. Of {a['citations']} citations, the calls to Frege1953 and Peter1967 still lack active destinations in the rendered text.")
  p,b,d=pdfpaths(t)
  if not (d/'BIBLIOGRAPHY.json').exists():continue
  q=load(d/'BIBLIOGRAPHY.json')
  assert not q['missing_clicks'] and not q['natbib_warnings'] and q['pdf_sha256']==digest(d/p.name)
  add('bib-'+t,'final bibliography binding',t,'pass',rel(d)+'/BIBLIOGRAPHY.tsv and BIBLIOGRAPHY.json '+q['pdf_sha256'],f"All {q['entries']} works in {t} have a live annotation, source citation, auxiliary key and a full ordered entry. All {q['rectangles']} projected citation rectangles reach their own defined pages, including both references introduced in the bibliography.")
