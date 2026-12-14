# SPDX-License-Identifier: MIT
from pathlib import Path
p=Path('work/locale/ps/include/open-logic-chapter.tex')
s=Path('trees/ps/include/open-logic-chapter.tex').read_bytes();a=br'\def\thechapter{\theolchapter}'
b=br'''% Supply the chapter identifier before memoir typesets the standalone heading.
\NewCommandCopy\PSStandaloneChapter\olchapter
\RenewDocumentCommand\olchapter{o m m m}{%
  \olchapterid[ps]{#2}{#3}%
  \IfNoValueTF{#1}{\PSStandaloneChapter{#2}{#3}{#4}}%
                  {\PSStandaloneChapter[#1]{#2}{#3}{#4}}}
\def\thechapter{\theolchapter}'''
assert s.count(a)==1 and b not in s
p.write_bytes(s.replace(a,b.replace(b'\n',b'\r\n' if b'\r\n' in s else b'\n')))
