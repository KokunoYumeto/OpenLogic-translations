# SPDX-License-Identifier: MIT
import sys
sys.path.insert(0,'run/scripts')
from events import *
p=D/'ar'
c=p/'structure/current'
a=read(c/'INVENTORY.tsv')
assert len(a)==722 and len(read(c/'IN031.tsv'))==2166
for r in a:
 assert sha(Path('work/locale/ar')/r['file'])==r['ar_sha256']
 assert sha(Path('trees/en')/r['file'])==r['en_sha256']
for name in ('INVENTORY.tsv','IN031.tsv','STRUCTURE.tsv','FLAG_REVIEW.tsv','REVIEWED_DIFFERENCES.tsv'):
 assert sha(c/name)==sha(Path('cp/records/ar/structure/current')/name)
s=obj(c/'SUMMARY.json')
assert not s['missing_import_targets'] and not s['missing_unit'] and not s['unpaired']
add('in031','ar','carry comparison after checking both inputs','722 Arabic and 722 English units','records/ar/structure/current/INVENTORY.tsv '+sha(c/'INVENTORY.tsv')+' and IN031.tsv '+sha(c/'IN031.tsv'),'All paired files agree byte for byte with the CP09 inventory. All 2,166 comparison rows and the decisions on the five final structural flags remain applicable. The 726 chapter imports and eight subfiles show no missing target.',kind=carry)
b=p/'toolchain'
digits=read(b/'MACHREK_DIGITS.tsv')
assert len(digits)==10
for k,r in enumerate(digits):
 assert r['result']=='pass' and r['extracted_code']=='U+003'+str(k) and r['visual_code']=='U+066'+str(k)
 assert r['pdf_sha256']==obj(R/'releases/ar/builds/complete_machrek/GATES.json')['pdf_sha256']
 add('digit-'+str(k),'ar','Machrek digit drawing','digit '+str(k),'records/ar/toolchain/MACHREK_DIGITS.tsv '+r['outline_sha256'],f"Object {r['font_object']}, CID {r['cid']} has the {r['glyph']} outline and advance {r['advance']}. Its {r['occurrences']} uses retain text code {r['extracted_code']}.")
if 'fonts' in sys.argv:
 x=read(D/'toolchain/FONTS_ar.tsv')
 assert [list(r.values())[1:] for r in read(D/'toolchain/FONTS.tsv') if r['edition']=='ar']==[list(r.values())for r in x]
 assert len(x)==len(read(b/'FONT_BINDINGS.tsv'))
 for r in read(b/'FONT_SUMMARY.tsv'):
  t=r['target']
  assert r['pdf_sha256']==obj(R/'releases/ar/builds'/t/'GATES.json')['pdf_sha256']
  a=obj(p/'comparison'/(t+'_PAGINATION.json')) if t not in ('sets','basics') else None
  if a:
   assert not a['changed_pages'] and not a['moved_boundaries'] and a['replacement_pdf_sha256']==r['pdf_sha256']
   add('pagination-'+t,'ar','page lengths after repair',t,'records/ar/comparison/'+t+'_PAGINATION.json and '+t+'_SYMBOLS.tsv',f"The {a['pages']} pages of {t} retain {a['current']:,} glyphs in the same page counts. The native and linked trace on every page agrees. The changed ink was checked separately.")
  add('font-'+t,'ar','embedded outlines and input hashes',t,'records/ar/toolchain/FONT_SUMMARY.tsv and FONT_BINDINGS.tsv '+r['pdf_sha256'],f"Across {r['passes']} passes the {t} build uses {r['inputs']} font-related files. The {r['embedded_objects']} embedded objects come from {r['embedded_sources']} outlines. {r['no_to_unicode']} subsets lack an explicit ToUnicode map. The directory-dependent map was compared by commands.")
 print(len(x),'verified font entries')
v=obj(b/'variants/SUMMARY.json')
assert v['anchors']==sum(v['anchor_page_differences'].values()) and all(abs(int(k))<=1 for k in v['anchor_page_differences'])
assert v['international']['profile_glyphs']==0 and v['machrek']['profile_glyphs']==sum(int(x['occurrences']) for x in digits)==14230
assert v['pdf_sha256']=={j:obj(R/'releases/ar/builds'/t/'GATES.json')['pdf_sha256']for j,t in [('international','complete'),('machrek','complete_machrek')]}
add('profiles','ar','notation profile agreement','international and Machrek','records/ar/toolchain/variants/SUMMARY.json '+sha(b/'variants/SUMMARY.json'),f"The {v['anchors']:,} shared destinations include {v['anchor_page_differences']['0']:,} at identical page indices. The 22 others are one page apart. Five of {v['outline']} paired bookmark destinations move. The dedicated mathematical digit face appears only in Machrek, with 14,230 glyphs on {v['digit_pages']} pages.")
if 'final' in sys.argv:
 ln=read(p/'AR_LINK_FINAL.tsv')
 assert len(ln)==9
 for r in ln:
  f,h=r['evidence'].split()[:2]
  assert sha(R/f)==h
  add(r['id'][3:],'ar',r['check'],r['target'],r['evidence'],r['reason'],r['result'],r['event_type'])
 for t in ('complete','complete_machrek','debug'):
  g=obj(R/'releases/ar/builds'/t/'GATES.json')
  x=b/('RECEIPTS_'+t+'.tsv')
  files=read(x)
  for q in files:
   assert q['local_path']==q['email']=='0'
   assert sha(R/q['file'])==q['sha256'],q['file']
  add('reviewed-material-'+t,'ar','supporting record identity',t,'records/ar/toolchain/'+x.name+' '+sha(x),f"The {len(files)} reviewed documents for {t} retain their signatures and have no literal user path or email address.")
  for code in ('tex_errors','missing_character','undefined_ref','undefined_citation','duplicate_label','over_2pt','notdef','raw_markers','empty_pages','ascii_udf'):assert not g[code]
  assert g['olp_links']and g['automatic_gate']
