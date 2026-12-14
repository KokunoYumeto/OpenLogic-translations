# SPDX-License-Identifier: MIT
from pathlib import Path
import sys,json
r=json.loads((Path(__file__).resolve().parents[2]/'depot/en/REPO.json').read_text())
d=Path(sys.argv[1])/'.git'
d.mkdir(exist_ok=True)
assert not (d/'HEAD').exists()
(d/'gitHeadInfo.gin').write_text(r'''\def\gitAbbrevHash{'''+r['head_commit'][:8]+r'''}
\def\gitHash{'''+r['head_commit']+r'''}
\def\gitAuthorDate{'''+r['head_author_date'][:10]+r'''}
\def\gitDescribe{'''+r['head_commit'][:8]+r'''}
''')
