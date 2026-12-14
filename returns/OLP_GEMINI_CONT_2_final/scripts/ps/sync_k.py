# SPDX-License-Identifier: MIT
"""Keep the exercise and editorial in the accepted multiplication example."""
from sync_extra import *
import sync_extra as z
z.psfile=PS
def entries():
 assert ps(34,135).startswith('د ضرب په حد کښې')
 assert ps(34,146).startswith('د صفر توان په حالت')
 fix(34,134,136,129,132,ps(34,134)+'\n'+ps(34,136),
     'The English exercise asks for an explanation of the definitions without giving a hint about the roles of the two multiplication arguments.', 'accepted multiplication exercise')
 fix(34,145,150,134,142,ps(34,145)+'\n'+ps(34,147,150).replace('د سرچينې ناغځول شوې بڼه','دا'),
     'The editorial gives the base and exponent directly after the display, omitting an inherited two-sentence derivation of the zero case. The final warning is about this term, with no qualifier about the source.', 'accepted exponentiation editorial')
if __name__=='__main__':
 entries()
 write(OUT/'REPAIR_K.tsv',S)
 print(len(S),len(edited))
