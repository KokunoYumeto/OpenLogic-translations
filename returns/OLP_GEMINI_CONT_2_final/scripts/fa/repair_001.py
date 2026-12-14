# SPDX-License-Identifier: MIT
from eh_ledger import L
from edit_text import *
def adjust(i,n,before,after,why,extra=0):
 h=L.commits[i-1];name=h.f;lo,hi=L.after(h)
 s=(B/name).read_text().splitlines()[n-1]
 assert s.count(before)==1,(i,s)
 replace('accepted-'+str(i)+('-'+str(n)if i in (30,101,132,133) else ''),name[8:-4],n,n,lo,hi+extra,s.replace(before,after),why,'accepted upstream change')
adjust(29,21,'در بخش','در بخش‌های','The discussion of proof types is distributed across several subsequent sections.')
adjust(30,30,'بخش بعد','بخش‌های بعد','The closing direction again refers the reader to more than one following section.')
adjust(30,31,'ارائه می‌کند','ارائه می‌کنند','The verb now agrees with the plural subject of the revised navigation sentence.',1)
adjust(35,118,r'\sim_\Real',r'\Realequiv','The zero-limit comparison uses the named real equivalence relation from the preceding definition. The former subscripted similarity is a different sign.')
adjust(39,26,'دنباله‌ی','دنباله‌های','The comparison with decimal expansions refers to the construction by Cauchy sequences in the plural.')
adjust(81,275,'probIf,probEx','probIf,probIff,probEx','Biconditional exercises are included with both quantifier cases in the first-order mode.')
adjust(82,283,'probIf}','probIf,probIff}','The propositional branch of the model exercise also requires its biconditional switch.')
adjust(101,45,'notprvNot,notprvAnd,notprvOr,notprvIf}{}','defNot,defAnd,defOr,defIf}','Replace the inverted primitive-operator test by the accepted defined-operator guard.')
adjust(101,46,'بگیریم.}','بگیریم.}{}','The rule convention belongs to the positive branch. Supply the empty negative alternative after the translated sentence.')
adjust(106,16,'prfLK','prfSC','The inclusion instruction now names the actual sequent-calculus switch.')
adjust(132,46,'}{}}{}.','}{}.}{}','The full stop belongs to the list of defined connectives and is suppressed when that entire list is absent.')
adjust(132,48,',defEx,defAll}','}','The explanation of defined symbols in the propositional language no longer depends on the quantifier switches.')
adjust(133,129,',defEx,defAll}','}','The abbreviation definition is gated solely by propositional operators.')
adjust(133,133,',defEx,defAll}','}','The enumerated expansions use the same seven propositional conditions as the outer definition.')
if __name__=='__main__':apply()
