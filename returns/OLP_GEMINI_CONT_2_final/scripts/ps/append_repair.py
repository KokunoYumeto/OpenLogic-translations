# SPDX-License-Identifier: MIT
"""Apply a reviewed set of literal edits to each active reader and to the source."""
from edits import *
for batch in sys.argv[1:]:
 p=Path(__file__).with_name('batches.txt')
 assert batch not in p.read_text().splitlines()
 for x in read(D/(batch+'.tsv')):
  for d in ['work','psreaders/debug','psreaders/complete']:
   path=Path(d,'locale/ps',x['file']);b=path.read_bytes()
   s,t=[json.loads(x[k]).replace('\n','\r\n' if b'\r\n' in b else '\n').encode() for k in ['before','after']]
   assert b.count(s)==1;path.write_bytes(b.replace(s,t))
 with p.open('a') as f:f.write(batch+'\n')
replay()
