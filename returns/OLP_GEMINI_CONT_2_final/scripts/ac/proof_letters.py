# SPDX-License-Identifier: MIT
from repair_follow import *
f='proof-theory/normalization/permutations'
for a,x in [(266,275),(277,286)]:
 p=T/('content/'+f+'.tex')
 correct=p.read_text().splitlines()[31]
 assert 'latin-ordinary' in correct
 splice('discharge-'+str(a),f,a,a,x,x,correct,'Use the existing two Arabic proof identifiers at the '+('distributed implication elimination' if a==266 else 'universal example before distribution')+' to match the assumptions. The inherited line binding no longer reaches this label after reinsertion of the missing proof pair.','typesetting of restored proof identifiers',r'{x\,y}')
