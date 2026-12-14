# SPDX-License-Identifier: MIT
"""Capture status of active builds. There is no page verdict until an image has been read."""
from edits import *
from pages import pdfpaths,redact
import datetime
def status():
 dest=D/'progress'
 dest.mkdir(exist_ok=True)
 for t in ('complete','complete_machrek','debug'):
  p,b,out=pdfpaths(t)
  if (out/'GATES.json').exists():continue
  aux=(Path('ar_temp/shell/debug/console-session') if b.parent.name=='arbuilds' and t=='debug' and Path('ar_temp/shell/debug/console-session').exists() else b/'console')
  raw=aux.read_bytes()
  tdest=dest/b.parent.name/t
  tdest.mkdir(parents=True,exist_ok=True)
  if (b/'starting-aux.sha256').exists():(tdest/'starting-aux.sha256').write_bytes((b/'starting-aux.sha256').read_bytes())
  (tdest/'console.log').write_text(redact(raw.decode(errors='replace')))
  (tdest/'build-input.tsv').write_bytes((b/'build-input.tsv').read_bytes())
  (tdest/'coverage-input.sha256').write_bytes((b/'coverage-input.sha256').read_bytes())
  (tdest/'provenance.json').write_text(json.dumps(dict(utc=datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds'),console_prefix_bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest(),state='intermediate build only'),indent=2)+'\n')
if __name__=='__main__':status()
