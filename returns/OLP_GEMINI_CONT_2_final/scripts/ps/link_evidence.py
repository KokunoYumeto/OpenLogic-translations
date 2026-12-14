# SPDX-License-Identifier: MIT
"""Bind XDV and PDF digests to both independent paint comparisons and every link inverse."""
import csv,json,gzip,sys,shutil,hashlib
from st_binding import L, D as TOOL, dump, read, digest
D=TOOL.parent
from pages import pdfpaths
from pathlib import Path
def audit(t):
 p,base,d=pdfpaths(t)
 g=json.loads((d/'GATES.json').read_text())
 report=p.with_suffix('.olp-links.json.gz')
 assert g['audit_sha256']==digest(report)
 with gzip.open(report,'rt') as f:j=json.load(f)
 assert j['status']=='pass' and j['final_pdf_sha256']==digest(d/p.name)==g['pdf_sha256']
 assert j['source_xdv_sha256']==digest(p.with_suffix('.xdv'))==g['xdv_sha256'] and j['both_complete_byte_inverses_verified']
 assert j['plan']['all_glyphs_covered_and_foreign_ink_disjoint'] and not j['plan']['unresolved']
 assert len(j['plan']['proposed_rectangles'])==g['rectangles']
 assert digest(p)==g['pdf_sha256']
 for k,v in j['helper_files'].items():
  assert digest(Path('work/locale/ps/tools')/k)==v,(t,k)
 rel=j['incremental_rectangle_relation']
 assert rel['all_original_stream_bytes_equal'] and rel['all_unselected_original_object_fields_equal']
 items=[]
 for i,(a,b,r) in enumerate(zip(j['all_marked_page_relations'],rel['all_page_fields'],read(d/'PAGE_HEALTH.tsv'),strict=True),1):
  assert i==a['physical_page']==b['physical_page']==int(r['page'])
  assert a['RGB_sha256']==b['RGB_sha256']==r['plain_rgb108_sha256']
  assert a['every_RGB_byte_equal'] and a['all_original_link_records_equal'] and a['every_text_and_texttrace_field_equal']
  assert b['every_RGB_byte_equal'] and b['every_text_texttrace_and_paint_bbox_field_equal']
  assert all(x['every_other_link_field_equal'] for x in b['original_link_Rect_field_inverses'])
  assert a['original_links']==b['original_links']==len(b['original_link_Rect_field_inverses'])
  assert b['original_links']+b['added_links']==int(r['links'])
  items.append([i,b['original_links'],b['added_links'],b['RGB_sha256'],r['image_sha256']])
 assert len(items)==g['pages']
 dump(d/'LINK_PAGES.tsv','page original_links extra_links identical_rgb_108dpi_sha256 final_png_72dpi_sha256',items)
 q=j['plan']['graphic_paint_relation']
 assert q['all_linked_XObject_enclosures_covered']
 summary={'final_pdf_sha256':g['pdf_sha256'],'link_log_sha256':digest(report),'pages':len(items),'owned_rectangles':g['rectangles'],'original_links':sum(x[1] for x in items),'extra_links':sum(x[2] for x in items),'page_comparisons':['plain to marked','marked to linked'],'graphic_resolutions':len(q['resolved_pending_rows']),'unresolved':len(j['plan']['unresolved']),'equal_rgb_and_text':True,'link_actions_preserved':True,'source_xdv_sha256':g['xdv_sha256'],'dependencies':j['dependencies'],'helper_files':j['helper_files'],'converter_binary_sha256':j['converter_binary_sha256']}
 (d/'LINK_EVIDENCE.json').write_text(json.dumps(summary,indent=2)+'\n')
 if t=='complete':
  shutil.copyfile(report,d/report.name)
  shutil.copyfile(p.with_suffix('.coverage.csv'),d/'INCLUSION.csv')
  shutil.copyfile(D/'COMPLETE_INCLUSION.json',d/'INCLUSION.json')
 print(t,len(items),summary['original_links'],summary['extra_links'],summary['graphic_resolutions'])
if __name__=='__main__':
 for t in sys.argv[1:]:audit(t)
