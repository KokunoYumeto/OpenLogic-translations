# SPDX-License-Identifier: MIT
"""Additional November comparison outcomes after checking ambiguous and previously restored passages."""
from eh_u_rep import *
if __name__=='__main__':
 out,amend,lines,drop=collect('REPAIR_U2')
 b=lines(528,14,15)
 a=b.replace('تكون~','إذا كان~').replace('إذا وفقط إذا كان~','فإن~')
 assert 'وفقط' not in a and 'إذا كان' in a
 amend(528,12,16,b,a,'The English theorem gives a sufficient condition. The Arabic connective had added a necessary condition.')
 amend(530,71,73,'لأن ال!!{formula}\nالأخيرة','لأن ال!!{sentence}\nالأخيرة','The accepted identity example explicitly calls the last expression a sentence.')
 amend(622,56,63,'ويصح العكس للبنى التي تقسم محمولات أصنافها المجال إلى أصناف\nغير خالية متباينة وتحقق قيود الأنواع على الرموز.','ويصح العكس.','The English converse is stated without limiting it to nonempty disjoint sorts satisfying symbol typing constraints.')
 amend(950,316,320,'فروضه في حالة !!{undischarged} ومنتميةً إلى','فروضه التي في حالة !!{undischarged} منتميةً إلى','Only the undischarged assumptions must belong to the set. The previous formulation required every assumption to remain undischarged as well.')
 amend(966,185,190,rows[965]['new'],get(966,EN,(187,188)),'The newline between the two commands is part of the accepted verbatim example. Preserve the code on two lines.')
 write(OUT/'REPAIR_U2.tsv',out)
 print(len(out),'additional corrections')
