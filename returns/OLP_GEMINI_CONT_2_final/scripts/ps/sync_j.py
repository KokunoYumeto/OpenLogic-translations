# SPDX-License-Identifier: MIT
"""The injectivity condition survives, but the accepted proposition has no appended proof."""
from sync_extra import *
import sync_extra as z
z.psfile=PS
def entries():
 old=ps(99,43)
 assert old.startswith('د «لوے نۀ دے» اړيکه تعريفوي۔ ') and old.endswith('د تعريف ساحه ناتشه ده۔')
 fix(99,43,43,37,45,old.split('۔')[0]+'۔',
     'The proposition ends with the defined relation. The inherited Pashto continuation about restricting a function, extending an injection and the nonempty domain is absent from the accepted proposition.', 'accepted comparison of sets')
if __name__=='__main__':
 entries()
 write(OUT/'REPAIR_J.tsv',S)
 print(len(S),len(edited))
