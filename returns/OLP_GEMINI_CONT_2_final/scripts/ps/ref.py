# SPDX-License-Identifier: MIT
from pathlib import Path
import re
f=Path('open-logic-reference-ui.sty')
b=(Path('trees/ps')/f).read_bytes()
s,n=re.subn(br'#(?=[123])',b'##',b)
assert n==12
(Path('work/locale/ps')/f).write_bytes(s)
