# SPDX-License-Identifier: MIT
"""Bind every inherited current proposal row to the detailed side-by-side review, then reset the current list."""
from edits import *
def main():
 name='PROPOSED_CORRECTIONS_CARRIED.tsv';initial=read(original/name)
 p=D/'proposals';changes=read(p/'OPEN_PR_HUNKS_ps.tsv')
 assert len(initial)==1112 and len(changes)==921
 decisions={int(x['row']):x for x in read(D/'sync/CARRIED_NON_PR.tsv')}
 assert len(decisions)==19
 rows=[]
 for num,x in enumerate(initial,1):
  f=x['file_and_line'].split(':')[0];key=x['proposal']
  if key.startswith('#'):
   ids=[r['hunk'] for r in changes if r['hunk'].split('-')[0]==key[1:] and r['file']==f]
   assert ids and num not in decisions,(num,key,f)
   rows.append([num,key,f,'OPEN_PR_HUNKS_ps.tsv',' '.join(ids),'hunk'])
  else:
   d=decisions.pop(num)
   assert d['file']==f and d['proposal']==key and d['reason']
   for tree,field in [(EN,'english'),(root,'pashto')]:
    lines=(tree/f).read_text(encoding='utf-8-sig').splitlines()
    a,b=map(int,d[field+'_lines'].split('-'))
    assert '\n'.join(lines[a-1:b])==json.loads(d[field]),(num,f,field,a,b)
   rows.append([num,key,f,'CARRIED_NON_PR.tsv',num,'row'])
 assert not decisions and len(rows)==1112
 dump(p/'PROPOSED_CORRECTIONS_INDEX_ps.tsv','source_row legacy_id file evidence keys key_column'.split(),rows)
 head=(original/name).read_bytes().splitlines(keepends=True)[0]
 assert (root/name).read_bytes() in [head,(original/name).read_bytes()]
 (root/name).write_bytes(head)
 print('1093 linked to specific proposals and paths. 19 bilingual checks rebound. Current entries',len(read(root/name)))
if __name__=='__main__':main()
