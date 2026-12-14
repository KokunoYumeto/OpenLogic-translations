# SPDX-License-Identifier: MIT
"""Capture a running job's console before return to a shell that had its file edited. The native TeX log stays separate."""
from pathlib import Path
import time,os
d=Path('arbuilds/debug')
dest=Path('ar_temp/shell/debug/console-session')
with (d/'console').open('rb') as src,dest.open('xb') as out:
 while True:
  b=src.read()
  if b:
   out.write(b);out.flush()
  else:
   if os.fstat(src.fileno()).st_size<src.tell():break
   time.sleep(.02)
print(dest.stat().st_size,dest.read_bytes()[-230:])
