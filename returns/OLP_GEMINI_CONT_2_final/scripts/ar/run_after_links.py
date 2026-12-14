# SPDX-License-Identifier: MIT
"""Avoid using a half-written certificate. The link writer renames the certified PDF first, then the gzip."""
from pages import *
import subprocess,time
def wait(t):
 p,b,d=pdfpaths(t)
 if (d/'GATES.json').exists():
  assert (d/'RENDER_GUARD.json').exists() and digest(d/p.name)==json.loads((d/'GATES.json').read_text())['pdf_sha256']==json.loads((d/'OUTLINE.json').read_text())['final_sha256']
  return
 while not (d/p.with_suffix('.olp-links.json.gz').name).exists():
  if (d/p.with_suffix('.unresolved.json').name).exists():raise ValueError('Check geometry first')
  time.sleep(2)
 assert (d/'NATIVE.json').exists()
 subprocess.run([sys.executable,'-B','run/scripts/ar/outline_apply.py',t],check=True)
 subprocess.run(['bash','run/scripts/ar/verification.sh',t],check=True)
if __name__=='__main__':wait(sys.argv[1])
