# SPDX-License-Identifier: MIT
"""Apply the same Arabic link, native log, glyph and page checks to the documented examples."""
import inspect, pages, sys
from pathlib import Path
def paths(t):
 assert t in ('sets','basics')
 base=Path('ar_standalone')/t
 return base/'locale/ar/content/sets-functions-relations/sets'/(t+'-ar.pdf'),base,pages.out/'builds'/t
pages.pdfpaths=paths
# The standalone driver has no edition credits or 722-unit complete-book coverage.
s=inspect.getsource(pages.render)
assert s.count('for k in [\'LOCAL\',\'UPSTREAM\']')==1 and s.count("if t!='debug':")==1
s=s.replace("for k in ['LOCAL','UPSTREAM']","for k in []").replace("if t!='debug':","if t not in ('sets','basics'):")
exec(s,vars(pages))
if sys.argv[1]=='note': pages.observations(sys.argv[2])
else:
 for t in sys.argv[1:]: pages.render(t)
