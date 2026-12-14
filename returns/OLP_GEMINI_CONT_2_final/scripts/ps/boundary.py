# SPDX-License-Identifier: MIT
from pathlib import Path
for k in ('chapter','section'):
 p=Path('work/locale/ps/include/open-logic-'+k+'.tex')
 b=p.read_bytes()
 a=br'\input{\olpath/sty/open-logic-debug.sty}'
 z=br'\input{\olpath/locale/\ollangid/open-logic-debug-color-boundaries.sty}'
 assert b.count(a)==1 and z not in b
 p.write_bytes(b.replace(a,z+(b'\r\n' if b'\r\n' in b else b'\n')+a))
