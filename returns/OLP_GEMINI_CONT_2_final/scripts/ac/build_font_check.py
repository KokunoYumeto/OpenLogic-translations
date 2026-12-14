# SPDX-License-Identifier: MIT
"""Verify Classical Arabic font provenance from saved receipts, without transient native job directories."""
from build_fonts import *
from build_families import trials
def check(targets):
 shared=read(OUT/'FONTS.tsv')
 src=OUT/'FONTS_ar-classical.tsv'
 bindings={}
 receipt=[]
 if targets==TARGETS:
  rows=read(src)
  assert [{k:v for k,v in z.items()if k!='edition'}for z in shared if z['edition']=='ar-classical']==rows
  summary={x['target']:x for x in read(RECS/'FONT_SUMMARY.tsv')}
  assert set(summary)==set(targets)==set(x['target']for x in rows)
 for t in targets:
  p,_,d=paths(t)
  n=load(d/'GATES.json')
  pdf=d/p.name;log=pdf.with_suffix('.log')
  fpath=RECS/f'FONT_FAMILIES_{t}.json'
  family=load(fpath)
  assert n['automatic_gate'] and n['pdf_sha256']==sha(pdf)==family['pdf_sha256']
  assert n['saved_log_sha256']==sha(log)==family['log_sha256']
  assert family['target']==t and not family['named_family_changes']
  assert family['configuration_sha256']==sha(WORK/'open-logic-config.sty')
  assert family['preamble_sha256']==sha(WORK/'open-logic-layout-preamble.tex')
  assert family['request_sha256']==sha(RECS/f'FONT_REQUESTS_{t}.tsv')
  assert family['files_sha256']==sha(RECS/f'FAMILY_FILES_{t}.tsv')
  evidence=RECS/f'FONT_EVIDENCE_{t}.tsv'
  raw=read(evidence)
  bypass=read(RECS/f'FONT_PASSES_{t}.tsv')
  assert len(bypass)==n['passes']
  assert set(int(r['pass'])for r in raw)==set(range(1,n['passes']+1))
  observed={}
  for i,(a,b)in enumerate(zip(bypass,read(d/'PRINT_RUN.tsv'),strict=True),1):
   assert i==int(a['pass'])==int(b['pass'])
   assert a['native_pdf_sha256']==b['native_sha256']
   assert all(a[q]==b[q] for q in ('log_sha256','recorder_sha256'))
   actual=[x for x in raw if int(x['pass'])==i]
   assert len(actual)==len({x['path']for x in actual})
   assert int(a['input_paths'])==sum(int(x['recorder_reads'])>0 for x in actual)
   emitted={x['path']for x in actual if x['engine_output']=='1'}
   assert len(emitted)==int(a['output_paths'])
   for x in actual:
    key=x['path']
    origin,rel,h,old,why=verified(key)
    assert bindings.setdefault(key,h)==h==x['sha256']==sha(font_file(key))
    assert old==x['cp09_or_member_sha256'] and why==x['comparison']
    observed[origin,rel]=key
  assert a['native_pdf_sha256']==n['source_pdf_sha256'] and a['log_sha256']==n['original_log_sha256']
  assert a['recorder_sha256']==n['recorder_sha256']
  recorder=load(d/'RECORDER.json')
  binding=RECS/f'INPUT_BINDING_{t}.tsv'
  assert recorder['input_binding_sha256']==sha(binding)
  assert {r['project_path_or_font']:r['sha256']for r in read(binding)if FONT.search(r['project_path_or_font'])}=={
    k['path']:k['sha256']for k in actual}
  embedded=read(d/'FONTS.tsv')
  assert [[str(x)for x in r]for r in inventory(pdf,emitted)]==[list(x.values())for x in embedded]
  assert trials(t,log.read_text(),embedded).items()<=family.items()
  count_unmapped=sum(not int(q['ToUnicode'])for q in embedded)
  if targets==TARGETS:
   sx=summary[t]
   assert sx['pdf_sha256']==sha(pdf)
   assert [int(sx[k])for k in ('passes','inputs','final_inputs','embedded_sources','embedded_objects','no_to_unicode')]==[
       i,len(observed),len(actual),len(emitted),len(embedded),count_unmapped]
   scoped=[r for r in rows if r['target']==t]
   assert len(scoped)==len(observed)
   assert {(r['source'],r['path'])for r in scoped}==set(observed)
   for r in scoped:
    k=observed[r['source'],r['path']]
    assert bindings[k]==r['sha256'] and font_file(k).stat().st_size==int(r['bytes'])
    entries=[x for x in embedded if x['input_file']==k]
    assert r['pdf_objects']==','.join(x['object']for x in entries)
    assert r['pdf_names']==','.join(x['full_name']for x in entries)
  receipt.append([t,n['pdf_sha256'],n['saved_log_sha256'],n['passes'],len(observed),len(emitted),len(embedded),
    count_unmapped,len(family['shape_warnings']),sha(evidence),sha(d/'FONTS.tsv'),sha(fpath)])
  print(t,'rechecked',len(observed),'font paths and',len(embedded),'objects')
 if targets==TARGETS:
  dump(RECS/'FONT_CHECK.tsv','target pdf_sha256 log_sha256 passes font_paths final_outputs objects type1_without_unicode_map same_family_shape_warnings evidence_sha256 object_inventory_sha256 family_report_sha256',receipt)
  save(RECS/'FONT_CHECK.json',dict(targets=list(targets),unique_paths=len(bindings),font_rows=len(rows),
    origins=Counter(origins(k)[0]for k in bindings),edition_inventory_sha256=sha(src),check_sha256=sha(RECS/'FONT_CHECK.tsv'),
    combined_rows_matched=len(rows),embedded_objects=sum(r[6]for r in receipt)))
  print(len(bindings),'distinct Classical Arabic font paths,',len(rows),'combined rows matched')
if __name__=='__main__':
 assert __debug__
 check(tuple(sys.argv[1:])or TARGETS)
