# SPDX-License-Identifier: MIT
"""Record the final status of each editorial in the four chapters reviewed for prose skew."""
from pathlib import Path
import re,csv,json
from st_review import read,write
d=Path('run/records/ps/prose')
repairs={x['file']:x for x in read(d/'REPAIR_ST2.tsv') if 'span ed' in x['hunk']}
notes={
'proof-theory':'Both the incompleteness of the material and its experimental status remain explicit.',
'propositions-as-types':'The draft warning, need for motivation and normalization review, missing examples and prerequisite typed calculus all remain.',
'propositional-logic':'The imported proof material, disabled predicate content and planned expansion follow the account of exercises.',
'syntax-and-semantics':'The summary still asks for an accessible formula induction introduction and more examples.',
'sets-functions-relations-complete':'The added Button material on numbers and infinity retains its optional status for logic readers.',
'sets-functions-relations':'The four-chapter selection, filename of the larger version and recommendation of a refresher for beginners are all present.',
'infinite':'The named author and title remain the provenance of the chapter on infinite sets.',
'size-of-sets-complete':'The countability chapter explains both the list approach and bijective definition.',
'size-of-sets-complete-2':'The three Button alternatives remain linked separately to the three elementary sections, followed by the difference in definitions.',
'reduction-alt':'The proof by reduction refers back to the alternative uncountability result and points to the longer version.',
'non-enumerability-alt':'Both the binary sequence set and power set are named after the choice of the bijective definition.',
'equinumerous-sets':'The branch on the elementary section selects the basic definition first and the alternate definition otherwise.',
'size-of-sets':'The current file is distinguished from the file including the advanced versions of the sections.',
'reduction':'The original reduction matches the elementary uncountability result and names the shorter alternative.',
'enumerability':'The listing definition and slower pace remain associated with readers having little mathematical background.',
'comparing-size':'The proof speed still depends on which non-enumerability section is present.',
'non-enumerability':'The intended level of detail is contrasted with the more advanced version in the cross-reference.',
'enumerability-alt':'Both the different definition in set theory and the repeated examples are acknowledged.',
'proofs-about-sets':'The original file comment identifies the superseding methods section.',
'arithmetization':'The short credit names the number systems construction and its source in Button’s text.'}
rows=[]
def scan(p):
 s=p.read_text()
 return [(s.count('\n',0,x.start())+1,s.count('\n',0,x.end())+1,x[0])for x in re.finditer(r'\\begin\{editorial\}.*?\\end\{editorial\}',s,re.S)]
for chapter in ['proof-theory','propositional-logic','intuitionistic-logic','sets-functions-relations']:
 for a in sorted(Path('trees/en/content',chapter).rglob('*.tex')):
  f=str(a.relative_to('trees/en'))
  for n,(en,ps) in enumerate(zip(scan(a),scan(Path('work/locale/ps')/f),strict=True),1):
   if f in repairs:
    assert json.loads(repairs[f]['after']) in ps[2]
    result='restored';note=repairs[f]['reason']
   else:
    result='retained';note=notes[a.stem+('-'+str(n) if n>1 else '')]
   rows.append((f,en[0],ps[0],result,note))
write(d/'EDITORIAL_ST.tsv','file English_line Pashto_line result reason',rows)
print(len(rows),'editorial notes',len(repairs),'restorations')
