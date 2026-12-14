# SPDX-License-Identifier: MIT
"""Independent recheck with the supplied Modern Standard Arabic build parser, including box widths."""
from pathlib import Path
from st_binding import RELEASE as L, DATA as TOOL, dump, read, sha as digest
D=TOOL.parent
from pages import pdfpaths
import importlib.util,sys,json,re,collections
src=Path('inputs/ar/build_ar.py')
spec=importlib.util.spec_from_file_location('previous',src)
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
def check(t):
 p,base,d=pdfpaths(t)
 gate=json.loads((d/'GATES.json').read_text())
 log=p.with_suffix('.log')
 assert gate['original_log_sha256']==digest(log) and digest((d/p.name).with_suffix('.olp-links.json.gz'))==gate['audit_sha256']
 cov=p.with_suffix('.coverage.csv') if t!='debug' else None
 result=m.parse_log(log,cov)
 # The supplied parser counts horizontal boxes. Capture vertical overflows separately and reconcile the combined gate.
 text=log.read_text(errors='replace')
 vertical=[float(x) for x in re.findall(r'Overfull \\vbox \(([0-9.]+)pt too high\)',text)]
 result['supplied_horizontal_total']=result['overfull_total']
 result['vertical_total']=len(vertical)
 result['overfull_total']+=len(vertical)
 result['overfull_gt_2pt']+=sum(x>2 for x in vertical)
 result['overfull_max_pt']=max([result['overfull_max_pt'],*vertical])
 for theirs,ours in zip('tex_errors missing_glyphs undefined_references undefined_citations multiply_defined_labels overfull_total overfull_gt_2pt overfull_max_pt'.split(),'tex_errors missing_character undefined_ref undefined_citation duplicate_label overfull over_2pt max_pt'.split(),strict=True):
  assert result[theirs]==gate[ours],(t,theirs,result[theirs],gate[ours])
 if cov:
  assert result['unique_coverage_units']==gate['coverage']==722 and result['defIff_tag_set']
 result['olp_links']=m.inspect_olp_links((d/p.name).with_suffix('.olp-links.json.gz'))
 assert result['olp_links']['both_complete_byte_inverses_verified']
 result['supplied_parser_sha256']=digest(src)
 result['original_log_sha256']=digest(log)
 result['other_warnings']=dict(collections.Counter(re.findall(r'^((?:Package [\w-]+|LaTeX(?: Font)?|Class [\w-]+) Warning):',log.read_text(errors='replace'),re.M)))
 result['underfull']=len(re.findall(r'^Underfull ',log.read_text(errors='replace'),re.M))
 result['matches_current_gate']=True
 (d/'SECOND_PARSE.json').write_text(json.dumps(result,indent=2)+'\n')
 print(t,result['other_warnings'],result['underfull'])
if __name__=='__main__':
 for t in sys.argv[1:]:check(t)
