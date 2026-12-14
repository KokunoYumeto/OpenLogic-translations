# SPDX-License-Identifier: MIT
"""Apply only the Persian support corrections identified by actual compiler or page failures."""
import csv,hashlib,sys
from pathlib import Path as P
work=P('work/locale/fa')
rec=P('run/records/fa/toolchain')
def hashbuf(b):return hashlib.sha256(b).hexdigest()
def change(name,old,new,evidence,reason):
 path=work/name
 data=path.read_bytes()
 if b'\r\n'in data:
  old=old.replace('\n','\r\n')
  new=new.replace('\n','\r\n')
 a,b=old.encode(),new.encode()
 if data.count(b)==1:return
 assert data.count(a)==1,name
 fixed=data.replace(a,b)
 path.write_bytes(fixed)
 dest=rec/'TYPESETTING.tsv'
 header=not dest.exists()
 with dest.open('a',newline='')as f:
  w=csv.writer(f,delimiter='\t',lineterminator='\n')
  if header:w.writerow('file before_sha256 after_sha256 evidence reason'.split())
  w.writerow([name,hashbuf(data),hashbuf(fixed),evidence,reason])
 print(name,hashbuf(fixed))
def ui():
 change('open-logic-reference-ui.sty',r'\creflabelformat{equation}{#2\babelsublr{(#1)}#3}',r'\creflabelformat{equation}{##2\babelsublr{(##1)}##3}','First trials for all four jobs, line 53, illegal parameter number 2 in OLPLocaleReferenceNames.','Double the three parameter markers of the equation label inside the enclosing command definition. This passes the original argument numbers unchanged to cleveref.')
def standalone():
 for typ in ('chapter','section'):
  block=r"""% Standalone drivers inherit a debug source link. The output suffix
% belongs to the PDF job, never to the original section filename.
\edef\olfilename{\oljobname.tex}
\edef\olfilebase{\directlua{
 local dir = lfs.currentdir():gsub(string.char(92),"/")
 local rel = dir:match("/locale/fa/(content/.*)$")
 if rel then tex.sprint(-2,rel.."/") end
}}
% Avoid empty end lists. Photo-bearing texts and nonempty bibliographies
% continue through the usual debug commands.
\newif\ifFaPhotoUsed
\NewCommandCopy\FaPhotoList\photocredits
\AddToHook{begindocument/end}{%
  \NewCommandCopy\FaActualPhoto\olphoto
  \renewcommand*\olphoto{\global\FaPhotoUsedtrue\FaActualPhoto}}
\renewcommand*\photocredits{\ifFaPhotoUsed\FaPhotoList\fi}
\NewCommandCopy\FaActualBiblio\thebibliography
\renewcommand*\thebibliography[1]{%
  \ifstrequal{#1}{0}{\let\bibsection\relax}{}%
  \FaActualBiblio{#1}}
"""
  if typ=='chapter':
   block+=r"""% Assign the supplied identifier before memoir prints the chapter number.
\NewCommandCopy\FaStandaloneChapter\olchapter
\RenewDocumentCommand\olchapter{o m m m}{%
  \olchapterid[fa]{#2}{#3}%
  \IfNoValueTF{#1}{\FaStandaloneChapter{#2}{#3}{#4}}%
                  {\FaStandaloneChapter[#1]{#2}{#3}{#4}}}
"""
  mark=r'\begin{document}'
  if typ=='chapter':
   where='First converged sets, p. 1 shows udf. The seven-page chapter ends with a vacant credits heading on p. 7 and a bibliography heading alone on p. 8. Six source links omit the content directory.'
   why='Initialize the existing chapter key before its heading, omit the two empty lists and supply the actual content path for imported sections.'
  else:
   where='First converged basics, p. 1 links to basics-fa.tex and ends with empty photo and reference headings.'
   why='Show the original section filename with its content directory, and admit photo and reference lists only when populated.'
  change('include/open-logic-'+typ+'.tex',mark,block+'\n'+mark,where,why)
def footer():
 change('open-logic-locale.sty',r'  \ifgitinfo\space',r'  \olFaLTR{\ifgitinfo}\space','The footer of the repaired standalone section shows the closing date parenthesis before rev and another opening parenthesis before the date.','Keep the entire revision string including its linked hash and parenthesized date in a left-to-right scope inside the Persian credit line.')
if __name__=='__main__':
 for opt in sys.argv[1:]:globals()[opt]()
