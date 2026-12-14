# SPDX-License-Identifier: MIT
"""Apply the shared recursive checks with a precise TeX-annotation classifier for the historical Pashto EPUB."""
import re,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent.parent))
import asset_gate as a
locate=a.locate
def measured(s):
 for m in locate(s):
  if m[0] in ('x:\\','z:\\') and re.match(r'(?:chi\b|dots\b|psi_1\b)',s[m.end():]):
   if s.rfind('<annotation',0,m.start())>s.rfind('</annotation',0,m.start()) and '</annotation>' in s[m.end():]:
    continue
  yield m
a.locate=measured
if __name__=='__main__':sys.exit(a.main())
