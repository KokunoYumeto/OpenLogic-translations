# SPDX-License-Identifier: MIT
"""Archive the intermediate second-pass controls, reference diagnostics and warm start provenance."""
from trial_review import *
import gzip,sys
def stage():
 T=path/'ar-pass2'
 a='complete_machrek'
 collect('pass2',a,Path('ar_temp/pass2/complete_machrek/open-logic-complete-machrek-ar.pdf'),Path('ar_temp/diagnostics/pass2')/a)
 rows=[]
 for t in ('complete','complete_machrek'):
  p=next(Path('ar_temp/pass2',t).glob('*.pdf'));b=p.parent;dest=T/t;dest.mkdir(exist_ok=True,parents=True)
  tests=Path('ar_temp/diagnostics/pass2')/t
  for n in ['QED.json','QED.tsv','CLEARANCE.tsv','OTHER_PAIRS.tsv']:shutil.copyfile(tests/n,dest/n)
  shutil.copyfile(p,dest/p.name)
  log=p.with_suffix('.log');s=log.read_text(errors='replace');(dest/log.name).write_text(redact(s))
  refs=[l for l in s.splitlines()if l.startswith('LaTeX Warning: Reference') and 'undefined' in l]
  assert len(refs)==4,refs
  (dest/'WARNINGS.txt').write_text('\n'.join(refs)+'\n')
  aux=Path('arfixed',t,'starting-aux.sha256')
  actual={key:h for h,key in [l.split() for l in aux.read_text().splitlines()]}
  assert len(actual)==3
  for key,h in actual.items():
   assert digest(b/key)==h
   shutil.copyfile(b/key,dest/key)
  ac=read(tests/'CLEARANCE.tsv')
  assert ac and all(float(r['outer_gap_pt'])>1 and int(r['inner_pixels'])==0 for r in ac)
  rows.append([t,p.name,digest(p),digest(log),digest(aux),len(refs),len(ac),min(float(r['outer_gap_pt']) for r in ac)])
  link=Path('ar_temp/links')/(('complete' if t=='complete' else 'machrek')+'-2.log')
  out=dest/'LINK_CHECK.log'
  (out).write_text(redact(link.read_text()))
 dump(T/'SUMMARY.tsv','target pdf hash log_hash starting_aux_manifest_hash unresolved_references close_squares minimum_gap_pt'.split(),rows)
 p=Path('ar_temp/links/check-complete-2.pdf')
 shutil.copyfile(p,T/'complete'/p.name)
 with gzip.open(p.with_suffix('.olp-links.json.gz'),'rt')as f:j=json.load(f)
 assert digest(p)==j['final_pdf_sha256'] and j['source_pdf_sha256']==rows[0][2]
 pg=j.pop('pages')
 dump(T/'complete/LINKS.tsv','page links fragments RGB_sha256 content_sha256'.split(),[[v['physical_page'],v['original_links'],v['added_links'],v['RGB_sha256'],v['stream_sha256']]for v in pg])
 (T/'complete/LINKS.json').write_text(json.dumps(j,indent=2)+'\n')
if __name__=='__main__':stage()
