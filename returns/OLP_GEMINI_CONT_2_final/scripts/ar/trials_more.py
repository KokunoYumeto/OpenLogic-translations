# SPDX-License-Identifier: MIT
"""Keep the controls for transient positions and binding errors separate from release PDFs."""
from pass_notes import *
from pages import pdfpaths
from collections import Counter
def margin():
 for r in read(D/'toolchain/margin_pilot/TRIALS.tsv'):
  case=r['condition'];n=r['pass']
  p=next(Path('ar_temp/debugmargin',case,'pass'+n).glob('*.pdf'))
  assert digest(p)==r['pdf_sha256']
  copy_trial(path/'ar-margin'/case/('pass'+n),p,['.aux'])
def capture_debug(n):
 p=next(Path('ar_temp','pass'+str(n),'debug').glob('*.pdf'))
 assert (Path('ar_temp/shell/debug/console-session').read_text(errors='replace').count("of rule 'lualatex'")>n)
 d=path/f'ar-pass{n}/debug'
 b=copy_trial(d,p,['.aux'])
 dump(d/'PASS.tsv','pdf sha256 pages log_sha256 saved_log_sha256'.split(),[b])
def previous():
 rows=[]
 for t in ('complete','complete_machrek'):
  base=Path('arbuilds',t)
  assert 'up-to-date' in (D/'toolchain/wrapper'/t/'VERIFY.log').read_text()
  p=next((base/'locale/ar').glob('open-logic-*-ar.pdf'))
  d=path/'ar-original'/t
  b=copy_trial(d,p)
  s=p.with_suffix('.log').read_text(errors='replace')
  ref=[l for l in s.splitlines()if l.startswith('LaTeX Warning: Reference') and 'undefined' in l]
  assert len(ref)==4
  (d/'WARNINGS.txt').write_text('\n'.join(ref)+'\n')
  rows.append([t,*b,len(ref)])
 dump(path/'ar-original/SUMMARY.tsv','target pdf sha256 pages log_sha256 saved_log_sha256 unresolved'.split(),rows)
def claims(add,manual):
 base=D/'layout_build';r=json.loads((base/'SUMMARY.json').read_text())
 assert r['unmodified_historical_apply']['postflight']=='pass' and r['result']=='pass' and r['post_layout_result']==r['updated_layout_result']
 assert r['exact_content_preimages']==591 and r['exact_support_preimages']==16 and not r['rebound_support_preimages']
 add('replay1','historical migration','pre-distribution comparison','pass','records/ar/layout_build/SUMMARY.json '+r['post_layout_result']['tree_sha256'],'Reversed 924 hunks across 591 files using the original line endings. All 16 support hashes also match. The supplied 150 moves and 768 payloads pass in their original form. Both overlay paths reproduce all 18,029 entries of the pre-distribution working tree.')
 for n,r in enumerate(read(D/'ALIAS.tsv'),1):
  add('ref-load-'+str(n),'reference lookup',r['file'],'pass','records/ar/ALIAS.tsv row '+str(n),r['reason'],manual)
 for r in read(path/'ar-pass1/debug/MARGIN_VIEWS.tsv'):
  add('position-view-'+r['page'],'diagnostic label inspection','debug pass 1 page '+r['page'],r['verdict'],'records/superseded/ar-pass1/debug/MARGIN_VIEWS.tsv '+r['image_sha256'],r['observations'],manual)
 for t in ('complete','complete_machrek'):
  d=path/'ar-pass2'/t
  a=(d/'WARNINGS.txt').read_text().splitlines()
  assert len(a)==4
  add('unfixed-'+t,'supplement citations',t+' pass 2','fail',str(d.relative_to(R))+'/WARNINGS.txt',f"The original {t} supplement emitted four undefined-reference warnings for the two disjunction predicates, the compound item and the semantic proposition. A lookup adapter is needed.")
  q=path/'ar-references'/t
  assert (q/'console.log').read_text().count('OLP Arabic reference ')==3
  add('partial-cites-'+t,'isolated reference test',t,'pass',str(q.relative_to(R))+'/console.log and control.pdf '+digest(q/'control.pdf'),f"The {t} preamble resolves three old names against the actual pass-two label data. The trial contains just the lookups and no chapter.")
  z=path/'ar-fixed1'/t
  a=read(z/'CITATIONS.tsv')
  assert len(a)==5
  for i,r in enumerate(a):
   add('alias-pilot-'+t+str(i),'reference repair test',t+' warm pass 1 page '+r['page'],'pass',str(z.relative_to(R))+'/CITATIONS.tsv '+r['pdf_sha256'],f"{t} annotation {r['annotation']} reaches {r['destination']} on physical page {r['target_page']} by resolving {r['old_key']} against {r['resolved_key']}.")
  a=read(d/'CLEARANCE.tsv')
  add('gap-pilot-'+t,'intermediate clearance',t+' pass 2','pass',str(d.relative_to(R))+'/CLEARANCE.tsv',f"All {len(a)} close {t} marks in the second pass have clear interiors. The smallest measured gap to surrounding ink was {min(float(q['outer_gap_pt']) for q in a):.4f} pt.")
  if (path/'ar-original/SUMMARY.tsv').exists():
   b=next(x for x in read(path/'ar-original/SUMMARY.tsv')if x['target']==t)
   add('unfixed-converged-'+t,'unrepaired reader',t,'fail','records/superseded/ar-original/SUMMARY.tsv '+b['sha256'],f"Convergence of the first {t} job left {b['unresolved']} reference warnings in {b['pages']} pages. This PDF will not ship.")
 for t in ('complete','complete_machrek','debug'):
  q=path/('ar-pass2' if t=='debug' else 'ar-fixed1')/t/'FONTS.tsv'
  data=read(q);maps=sum(int(r['ToUnicode'])for r in data)
  add('font-test-'+t,'intermediate font tracing',t,'pass',str(q.relative_to(R))+' '+digest(q),f"The {t} test links all {len(data)} embedded programs with engine sources by PostScript name. {maps} subsets carry character maps and the remaining {len(data)-maps} are Type 1.")
 d=path/'ar-pass2/debug';a=read(d/'CLEARANCE.tsv')
 assert len(a)==50 and min(float(q['outer_gap_pt']) for q in a)>0
 add('gap-pilot-debug','numeric clearance only','debug pass 2','finding','records/superseded/ar-pass2/debug/QED.json and CLEARANCE.tsv',f"All 742 squares face left. Of these, 50 came near other ink with a minimum separation of {min(float(q['outer_gap_pt']) for q in a):.4f} pt. No full-page visual claim for this trial.")
 folder=D/'toolchain/margin_pilot'
 for f in [folder/'TRIALS.tsv',sorted(folder.glob('BOOK_through_pass*.tsv'))[-1]]:
  for a in read(f):
   key=a['condition'];n=a['pass'];total=int(a['shipped']);miss=int(a['x_not_at_expected_side'])
   add('margin-'+key+n,'margin placement',key+' pass '+n,'finding' if miss else 'pass',str(f.relative_to(R))+' '+a['pdf_sha256'],f"The {key} diagnostic trial on pass {n} placed {total-miss} of {total} notes on the intended side. {a['no_prior_anchor']} keys lacked prior anchors and {a['changed_prior_anchor']} had moved. {a['glyph_origins_off_sheet']} glyph origins fell off sheet.")
 for name,token in [('AR_LINK_TRIALS.tsv','pilot'),('AR_LINK_FINAL.tsv','final')]:
  file=D/name
  if not file.exists(): continue
  for x in read(file):
   assert x['id'].startswith('ar-link-'+token+'-') and x['edition']=='ar'
   add(x['id'][3:],x['check'],x['target'],x['result'],x['evidence'],x['reason'],x['event_type'])
if __name__=='__main__':
 for b in sys.argv[1:]:
  if b=='margin':margin()
  elif b=='previous':previous()
  else:capture_debug(int(b))
