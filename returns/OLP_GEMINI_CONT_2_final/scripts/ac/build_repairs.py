# SPDX-License-Identifier: MIT
"""Apply only the Classical Arabic support corrections identified by actual compiler or page failures."""
import csv,hashlib,sys
from pathlib import Path as P
work=P('work/locale/ar-classical')
rec=P('run/records/ar-classical/toolchain')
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
def standalone():
 for typ in ('chapter','section'):
  block=r"""% Standalone drivers inherit a debug source link. The output suffix
% belongs to the PDF job, never to the original section filename.
\edef\olfilename{\oljobname.tex}
\edef\olfilebase{\directlua{
 local dir = lfs.currentdir():gsub(string.char(92),"/")
 local rel = dir:match("/locale/ar[-]classical/(content/.*)$")
 if rel then tex.sprint(-2,rel.."/") end
}}
% Avoid empty end lists. Photo-bearing texts and nonempty bibliographies
% continue through the usual debug commands.
\newif\ifClassicalPhotoUsed
\NewCommandCopy\ClassicalPhotoList\photocredits
\AddToHook{begindocument/end}{%
  \NewCommandCopy\ClassicalActualPhoto\olphoto
  \renewcommand*\olphoto{\global\ClassicalPhotoUsedtrue\ClassicalActualPhoto}}
\renewcommand*\photocredits{\ifClassicalPhotoUsed\ClassicalPhotoList\fi}
\NewCommandCopy\ClassicalActualBiblio\thebibliography
\renewcommand*\thebibliography[1]{%
  \ifstrequal{#1}{0}{\let\bibsection\relax}{}%
  \ClassicalActualBiblio{#1}}
"""
  if typ=='chapter':
   block+=r"""% Assign the supplied identifier before memoir prints the chapter number.
\NewCommandCopy\ClassicalStandaloneChapter\olchapter
\RenewDocumentCommand\olchapter{o m m m}{%
  \olchapterid[ar-classical]{#2}{#3}%
  \IfNoValueTF{#1}{\ClassicalStandaloneChapter{#2}{#3}{#4}}%
                  {\ClassicalStandaloneChapter[#1]{#2}{#3}{#4}}}
"""
  mark=r'\begin{document}'
  if typ=='chapter':
   where='First converged sets, p. 1 shows udf. The chapter ends with a vacant credits heading on p. 7 and a bibliography heading alone on p. 8. Six source links omit the content directory.'
   why='Initialize the existing chapter key before its heading, omit the two empty lists and supply the actual content path for imported sections.'
  else:
   where='First converged basics, p. 1 links to basics-ar-classical.tex and ends with empty photo and reference headings.'
   why='Show the original section filename with its content directory, and admit photo and reference lists only when populated.'
  change('include/open-logic-'+typ+'.tex',mark,block+'\n'+mark,where,why)
if __name__=='__main__':standalone()
