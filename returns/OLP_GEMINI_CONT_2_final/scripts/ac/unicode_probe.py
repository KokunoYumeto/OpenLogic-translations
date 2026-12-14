# SPDX-License-Identifier: MIT
"""Verify native symbol extraction by ordered TFM names on the pinned LuaHBTeX engine."""
from order_probe import *
from reader_common import dump,sha,R
import fitz,collections
PRE='open-logic-layout-preamble.tex'
new=r'''% LuaHBTeX before 1.24 reads the compatibility mapping array by TFM
% position. Sparse named overrides must not replace the default map
% from glyph names. Keep these specific corrections on the native map.
\ifnum\luatexversion<124
  \begingroup
  \protected\def\pdfglyphtounicode{\pdfextension glyphtounicode }
  \input{glyphtounicode.tex}
  \pdfglyphtounicode{mapsto}{007C}
  \pdfglyphtounicode{strict}{297D}
  \pdfglyphtounicode{strictinverse}{297C}
  \pdfglyphtounicode{squareright}{25A1 2192}
  \pdfglyphtounicode{squareleft}{2190 25A1}
  \pdfglyphtounicode{notprecedesoreql}{22E0}
  \pdfglyphtounicode{notfollowsoreql}{22E1}
  \pdfglyphtounicode{varolessthan}{29C0}
  \pdfglyphtounicode{varogreaterthan}{29C1}
  \pdfglyphtounicode{parenleftbigg}{0028}
  \pdfglyphtounicode{parenrightbigg}{0029}
  \pdfglyphtounicode{braceleftBigg}{007B}
  \pdfglyphtounicode{braceleftBig}{007B}
  \pdfglyphtounicode{summationdisplay}{2211}
  \pdfglyphtounicode{bracerightBigg}{007D}
  \pdfglyphtounicode{bracerightBig}{007D}
  \pdfglyphtounicode{vextendsingle}{007C}
  \pdfglyphtounicode{vextenddouble}{2016}
  \pdfglyphtounicode{uniontext}{22C3}
  \pdfglyphtounicode{intersectiontext}{22C2}
  \pdfglyphtounicode{uniondisplay}{22C3}
  \pdfglyphtounicode{intersectiondisplay}{22C2}
  \pdfglyphtounicode{productdisplay}{220F}
  \pdfglyphtounicode{producttext}{220F}
  \pdfglyphtounicode{summationtext}{2211}
  \pdfglyphtounicode{tildewide}{0303}
  \pdfglyphtounicode{tildewider}{0303}
  \pdfglyphtounicode{hatwide}{0302}
  \pdfglyphtounicode{hatwider}{0302}
  \pdfglyphtounicode{hatwidest}{0302}
  \pdfglyphtounicode{tildewidest}{0303}
  \endgroup
  \pdfvariable gentounicode=1
  \typeout{OL-CLASSICAL-MATH-CMAP=glyph-names}
\else
'''
def patched():
 d=(HOME/'trees/ar-classical'/PRE).read_text()
 i=d.index('% The inherited')
 j=d.index(r'\usepackage{gitinfo2}')
 return d[:i]+new+d[i:j]+r'\fi'+'\n'+d[j:]
def setup(src,v):
 if v=='ctrl':shutil.copyfile(HOME/'trees/ar-classical'/PRE,src/PRE)
 else:(src/PRE).write_text(patched())
if __name__=='__main__':
 build(sys.argv[1],sys.argv[2],setup,[n for n in UNITS if n!=383])
