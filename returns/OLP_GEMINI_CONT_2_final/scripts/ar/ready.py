# SPDX-License-Identifier: MIT
"""Gate the final native PDF and its producing engine log before link certification."""
from crosscheck import *
from pages import redact
import fitz
def ready(t):
 p,b,d=pdfpaths(t)
 d.mkdir(exist_ok=True,parents=True)
 src=p.parent
 log=p.with_suffix('.log')
 raw=log.read_text(errors='replace')
 drive=(b/'console').read_text(errors='replace')
 rec=D/'toolchain/wrapper'/t
 if b.parent.name=='arbuilds' and t=='debug' and rec.exists():
  assert t=='debug' and 'up-to-date' in (rec/'VERIFY.log').read_text()
  drive=(rec/'CAPTURE.log').read_text()
 else:assert 'Latexmk: All targets' in drive
 fdb=p.with_suffix('.fdb_latexmk')
 ends=[v for v in fdb.read_text().splitlines()if v.startswith(('["bibtex ','["lualatex"'))]
 assert len(ends)==2 and all(v.endswith(' 0') for v in ends)
 inputs=p.with_suffix('.coverage.csv') if t!='debug' else None
 r=m.parse_log(log,inputs)
 assert not any(r[k] for k in ['tex_errors','missing_glyphs','undefined_references','undefined_citations','multiply_defined_labels','overfull_gt_2pt']),r
 assert not re.search(r'Fatal error|Emergency stop|There were undefined|Rerun to get|multiply-defined labels|Label\(s\) may have changed|Citation .*? undefined',raw)
 assert r['credit_patch_local_pass'] and r['credit_patch_upstream_pass']
 assert r['notation_profile']==('machrek' if 'machrek' in t else 'international')
 if inputs:
  assert r['unique_coverage_units']==722 and r['defIff_tag_set'] and (b/'COVERAGE_AUDIT.json').exists()
  assert raw.count('OLP Arabic reference ')==3
 assert all(float(n)<=2 for n in re.findall(r'Overfull \\[hv]box \(([\d.]+)pt too',raw))
 with fitz.open(p)as doc:
  out=re.search(r'Output written on (\S+) \((\d+) pages, (\d+) bytes',raw)
  assert out and p.name==out[1] and len(doc)==int(out[2]) and p.stat().st_size==int(out[3]) and not doc.is_repaired
  r.update(pages=len(doc),outlines=len(doc.get_toc()),pdf=p.name,sha256=digest(p),engine_log=digest(log),job_status=ends,passes=drive.count("of rule 'lualatex'"),tex_database=digest(fdb))
  assert r['outlines'] and all(x[1].strip() and 0<x[2]<=len(doc) for x in doc.get_toc())
 print(t,r['sha256'],r['pages'],r['outlines'],r['passes'],r['overfull_total'],r['overfull_max_pt'])
 (d/'NATIVE.json').write_text(json.dumps(r,indent=2)+'\n')
if __name__=='__main__':
 for t in sys.argv[1:]:ready(t)
