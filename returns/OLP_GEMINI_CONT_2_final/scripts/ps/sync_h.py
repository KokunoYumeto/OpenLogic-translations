# SPDX-License-Identifier: MIT
"""Pashto continuation of the sublogics valuation proposition."""
from sync_e import *
def entries():
 edit('481-52',36,39,r"""  نو هره داسې ارزښت ټاکنه~$\pAssign v$ چې~$V$ ته ځي
  او~$\pAssign v(p) \in \{\True,\False\}$ وي،""",'The English conclusion quantifies over valuations. The additional restriction to formulas built from shared constants and connectives is absent.')
if __name__=='__main__':
 entries()
 write(OUT/'REPAIR_H.tsv',S)
 print(len(S),len(edited))
