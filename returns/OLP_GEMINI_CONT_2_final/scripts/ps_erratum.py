# SPDX-License-Identifier: MIT
from events import *
r=read(Path('src/ERRATA_FOR_RICHARD.tsv'))[857]
assert 'ES-FORM-13-44' in r['source_ids']
f=r['file']
def passage(lang,i):
 return '\n'.join((lang/f).read_text().splitlines()[i-1:i+3])
e=passage(Path('trees/en'),225)
assert e==passage(Path('work/locale/ps'),223) and r'\RightLabel' not in e and r'\BinaryInf' in e
p=R/'ENGLISH_FINDINGS.tsv'
row=[f,'225-228',e,'The binary step in the first part of the implication case is missing its left implication rule label. The Pashto tree repeats the accepted notation on complete page 770.',r['suggested_fix'],'ES-FORM-13-44. PR 482 concerns other lines.']
if row not in [list(x.values()) for x in read(p)]:
 with p.open('a',newline='') as out:csv.writer(out,delimiter='\t').writerow(row)
add('ES-FORM-13-44','ps','English rule annotation',f+' 225-228','ENGLISH_FINDINGS.tsv and ERRATA_FOR_RICHARD.tsv data row 858. Pashto lines 223-226.',row[3],'finding',review)
