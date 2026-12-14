# SPDX-License-Identifier: MIT
"""Catch a complete build and prepare the pre-link receipt only with its final audited log."""
from ready import *
import time
def wait(t):
 p,base,d=pdfpaths(t)
 assert t in ('complete','complete_machrek')
 while not (base/'COVERAGE_AUDIT.json').exists():
  r=(base/'console').read_text(errors='replace')
  if 'Errors, so I did not complete' in r or 'Fatal error occurred' in r:raise ValueError(t)
  time.sleep(2)
 time.sleep(.5)
 ready(t)
if __name__=='__main__':
 for t in sys.argv[1:]:wait(t)
