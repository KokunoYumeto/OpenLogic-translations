# SPDX-License-Identifier: MIT
from repair_follow import *
f='proof-theory/normalization/permutations'
en=(E/('content/'+f+'.tex')).read_text().splitlines()
def wrap(t):
 for v in 'xy':t=t.replace('{'+v+'}',r'{{\OLId{latin-ordinary}{'+v+'}}}')
 return t
new='\n'.join(map(wrap,en[246:278]))
splice('permutation',f,238,238,247,278,new,'The active table jumps from conjunction to universal elimination. The two implication derivations only survive in commented code. Restore both active trees, the conversion arrow and the intervening spacing from English.','missing pair of proof figures',r'\\[10ex]')
