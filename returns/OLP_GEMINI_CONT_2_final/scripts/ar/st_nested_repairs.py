# SPDX-License-Identifier: MIT
"""Four mathematical discrepancies inside displays and one separately identified TeX token.
Requires the integrated first structural batch. Reads the after-batch text by replay.
"""
from st_repair import *
def prior(f):
 f=file(f)
 t=after(f)
 for folder in ['structure','hunks']:
  for p in sorted((D.parent/folder).glob('REPAIR*.tsv')):
   if folder=='structure' and p.name!='REPAIR.tsv':continue
   for r in read(p):
    if r['file']!=f:continue
    b,z=map(json.loads,(r['before'],r['after']))
    if t.count(b)==1:t=t.replace(b,z)
 cache[f]=t
 return f
if __name__=='__main__':
 f=prior('content/incompleteness/representability-in-q/minimization-representable.tex')
 def lineof(f,s):
  t=after(f); assert t.count(s)==1,(f,s)
  return t[:t.index(s)].count('\n')+1
 s=r' والبديهية $!Q_5$ ومنطق المساواة'
 sub(f,lineof(f,s),59,s,'','The second justification in the induction step cites only the induction hypothesis. The preceding step still names the fifth axiom.')
 f=prior('content/first-order-logic/tableaux/proof-theoretic-notions.tex')
 s=r'$!D_m \in \Gamma$'
 sub(f,lineof(f,s),105,s,r'$!D_m \subseteq \Gamma$','The list of premises in the intertext ends with the inclusion sign printed in the source.')
 f=prior('content/model-theory/models-of-arithmetic/models-of-q.tex')
 s=r'أو أن يكون $y=a$'
 sub(f,lineof(f,s),105,s,r'أو أن يكون $y=b$','The remaining-case introduction names the second letter from the source even though its following calculation specializes to the first one.')
 f=prior(368)
 s=r'\frac{k^2 + k + 2k +2}{2}'
 sub(f,lineof(f,s),81,s,r'\frac{2k + k + 2k +2}{2}','A translated tag masked the numerator discrepancy. The penultimate line starts with twice the index as printed.')
 emit('_NESTED','ST-N-')
 ed.clear()
 start=lineof(f,r'هما $!!^a$')
 end=lineof(f,r'و$!!^a \land !B$')
 before=ar(f,(start,end))
 assert before.count('!!^a')==6 and src(f).count('!!^a')==0
 rp(f,(start,end),(93,98),before.replace('!!^a','!A'),'The six malformed article shorthands in five math spans consume the next delimiter, comma or connective in the supplied parser. Retain the edition’s original first schematic formula identifier, paired with the second identifier throughout the constructor example.')
 emit('_AR_TOKEN','ST-T-')
