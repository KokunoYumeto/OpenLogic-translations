# SPDX-License-Identifier: MIT
from order_probe import build,LOCALE,D,STYLE
def prepare(src,variant):
 style=src/STYLE
 fix=(D/'split_truth.tex').read_bytes()
 if style.read_bytes().endswith(fix):
  style.write_bytes(style.read_bytes()[:-len(fix)])
 if variant=='fixed':
  with style.open('ab')as f:f.write(fix)
if __name__=='__main__':
 import sys
 build(*sys.argv[1:],prepare,[394])
