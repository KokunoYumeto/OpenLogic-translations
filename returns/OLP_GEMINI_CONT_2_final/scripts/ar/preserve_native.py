# SPDX-License-Identifier: MIT
"""Keep the native PDF through the checkpoint before the link stage. Verify both reproductions before dropping a redundant copy."""
from pages import *
def preserve(t):
 p,b,d=pdfpaths(t)
 r=json.loads((d/'NATIVE.json').read_text())
 assert digest(p)==r['sha256'] and digest(p.with_suffix('.log'))==r['engine_log']
 native=d/'native'
 if (d/'GATES.json').exists():
  g=json.loads((d/'GATES.json').read_text())
  assert g['automatic_gate'] and g['source_pdf_sha256']==r['sha256']
  with (d/p.name).open('rb') as f:
   assert hashlib.sha256(f.read(p.stat().st_size)).hexdigest()==r['sha256']
  assert (native/p.with_suffix('.log').name).read_bytes()==(d/p.with_suffix('.log').name).read_bytes()
  assert digest(native/p.name)==r['sha256']
  (native/p.name).unlink(); (native/p.with_suffix('.log').name).unlink();native.rmdir()
 else:
  native.mkdir(exist_ok=True)
  shutil.copyfile(p,native/p.name)
  (native/p.with_suffix('.log').name).write_text(redact(p.with_suffix('.log').read_text(errors='replace')))
  assert digest(native/p.name)==r['sha256']
if __name__=='__main__':preserve('debug')
