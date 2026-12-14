# SPDX-License-Identifier: MIT
"""Keep the Arabic native-PDF trials and a reduced receipt for each pass. Never promote them to final-reader checks."""
from edits import *
from pages import redact
import shutil,gzip
trial=Path('ar_temp/links')
out=R/'records/superseded/ar-links'
def archive():
 out.mkdir(parents=True,exist_ok=True)
 for p in (trial/'trial_scripts').glob('*.py'):shutil.copyfile(p,out/p.name)
 a=trial/'probe/locale/ar/linktest.pdf'
 shutil.copyfile(a,out/a.name)
 (out/'linktest.log').write_text(redact(a.with_suffix('.log').read_text(errors='replace')))
 s=a.with_suffix('.tex').read_text()
 (out/'linktest-body.tex').write_text(s[s.index(r'\begin{document}'):])
 for name,src in [('result',a),('checkc1',out.parent/'ar-pass1/complete/complete-97b961c8.pdf')]:
  p=trial/(name+'.pdf');cert=p.with_suffix('.olp-links.json.gz')
  with gzip.open(cert,'rt') as f:j=json.load(f)
  assert j['source_pdf_sha256']==digest(src) and j['final_pdf_sha256']==digest(p)
  assert j['status']=='pass' and j['all_glyphs_covered_and_foreign_ink_disjoint'] and j['both_complete_byte_inverses_verified']
  for n,h in j['script_hashes'].items():assert digest(out/n)==h,n
  shutil.copyfile(p,out/p.name)
  rows=j.pop('pages')
  dump(out/(name+'.tsv'),'page native_links added_fragments RGB_sha256 content_sha256'.split(),[[v['physical_page'],v['original_links'],v['added_links'],v['RGB_sha256'],v['stream_sha256']]for v in rows])
  j['full_trial_audit_sha256']=digest(cert)
  (out/(name+'.json')).write_text(json.dumps(j,indent=2)+'\n')
 for n in ('debug.log','c1.log'):(out/n).write_text(redact((trial/n).read_text()))
if __name__=='__main__':archive()
