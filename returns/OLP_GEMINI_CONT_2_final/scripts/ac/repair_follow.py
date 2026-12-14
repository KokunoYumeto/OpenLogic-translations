# SPDX-License-Identifier: MIT
"""Apply a decision on the current text without regenerating unrelated lines."""
from edit_text import *
def splice(key,f,lo,hi,first,last,new,reason,category='missing accepted text',start=None):
 path='content/'+f+'.tex'
 table=R/'REPAIR.tsv'
 item='ac-next-'+key
 rows=[x for x in read(table) if x['id']==item]
 if rows:
  assert rows[0]['after']==new and rows[0]['reason']==reason
  return
 p=T/path
 data=p.read_bytes().splitlines(keepends=True)
 old=b''.join(data[lo-1:hi]).decode().replace('\r\n','\n').rstrip('\n')
 if start is not None:assert start in old
 assert old!=new
 english='\n'.join((E/path).read_text().splitlines()[first-1:last])
 assert english
 ev='a699128f '+path+' '+str(first)+'–'+str(last)+', candidate '+str(lo)+'–'+str(hi)+' before repair '+sha(p)
 with table.open('a',newline='')as o:csv.writer(o,delimiter='\t').writerow([item,'ar-classical',path,str(lo),english,old,new,category,reason,ev,str(first)+'–'+str(last)])
 eol='\r\n' if data[lo-1].endswith(b'\r\n')else '\n'
 data[lo-1:hi]=[(new.replace('\n',eol)+eol).encode()]if new else []
 p.write_bytes(b''.join(data))
 add(item,'ar-classical','focused textual review',path+' '+str(lo),'REPAIR.tsv '+item+' and '+ev,reason,kind=review)
 print(item,path)
if __name__=='__main__':
 f='sets-functions-relations/arithmetization/reals'
 x=(T/('content/'+f+'.tex')).read_text().splitlines()
 # The unreduced-fraction condition directly follows the choice.
 splice('choice',f,22,23,31,32,(x[21].replace('بحيث يكون','بحيث')+'\n'+x[22]) if 'بحيث يكون' in x[21] else x[21]+'\n'+x[22],'The newly restored least-terms condition inadvertently retained an auxiliary verb from the removed minimum-sum construction. The negative predicate follows the connective directly.','repair to restored clause','بحيث يكون')
 f='sets-functions-relations/arithmetization/checking-details'
 x=(B/('content/'+f+'.tex')).read_text().splitlines()
 splice('sum-cut',f,119,124,159,161,x[119]+'\n'+x[120].split('مجموعة')[0]+r'جزءًا حقيقيًا غير خال من $\Rat$. وإذا كان','The English asserts nonemptiness and proper inclusion from the two cut hypotheses. The inserted choice of two rational bounds and the proof using their sum are outside the recorded arithmetic proposals.','unregistered proof addition','0047-I2')
