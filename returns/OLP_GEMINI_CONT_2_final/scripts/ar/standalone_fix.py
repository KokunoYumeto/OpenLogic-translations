# SPDX-License-Identifier: MIT
from pathlib import Path
import hashlib,csv,shutil,sys
D=Path('run/records/ar');R=Path('run/releases/ar');W=Path('work/locale/ar')
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
V=D/'VENDOR.tsv'
rows=list(csv.DictReader(V.open(),delimiter='\t'))
for t,k in [('sets','chapter'),('basics','section')]:
 old=R/'builds'/t
 first=Path('run/records/superseded/ar-examples')/t
 if not first.exists():
  first.parent.mkdir(parents=True,exist_ok=True);shutil.move(old,first)
 p=Path('include')/('open-logic-'+k+'.tex')
 before=Path('baseline/ar')/p
 r=next(r for r in rows if r['edition_file']==str(p))
 assert r['initial_SHA256']==sha(before)
 raw=before.read_bytes()
 block=r"""
% Standalone examples can have no photograph or bibliography entries.
% Retain the debug bibliography and photo list whenever they have content.
\newif\ifARPhotoUsed
\NewCommandCopy\ARPhotoList\photocredits
\AddToHook{begindocument/end}{%
  \NewCommandCopy\ARPhotoOriginal\olphoto
  \renewcommand*\olphoto{\global\ARPhotoUsedtrue\ARPhotoOriginal}}
\renewcommand*\photocredits{\ifARPhotoUsed\ARPhotoList\fi}
\NewCommandCopy\ARActualBiblio\thebibliography
\renewcommand*\thebibliography[1]{%
  \ifstrequal{#1}{0}{\let\bibsection\relax}{}%
  \ARActualBiblio{#1}}
"""
 reason='Suppress the empty photo and bibliography headings in the standalone '+k+' driver. Keep lists with entries.'
 if k=='chapter':
  block+=r"""
% Initialize the chapter identifier before the standalone title is set.
\NewCommandCopy\ARStandaloneChapter\olchapter
\RenewDocumentCommand\olchapter{o m m m}{%
  \olchapterid[ar]{#2}{#3}%
  \IfNoValueTF{#1}{\ARStandaloneChapter{#2}{#3}{#4}}%
                  {\ARStandaloneChapter[#1]{#2}{#3}{#4}}}
"""
  reason+=' Set the chapter identifier before the heading to avoid an undefined abbreviation.'
 marker=br'\begin{document}'
 assert raw.count(marker)==1
 replacement=raw.replace(marker,block.replace('\n','\r\n' if b'\r\n' in raw else '\n').encode()+marker)
 assert sha(W/p) in (sha(before),r["current_SHA256"])
 (W/p).write_bytes(replacement)
 r.update(current_SHA256=sha(W/p),reason=reason)
 print(p,sha(before),sha(W/p))
with V.open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=list(rows[0]),delimiter='\t');w.writeheader();w.writerows(rows)
