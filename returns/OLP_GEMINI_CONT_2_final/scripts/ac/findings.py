# SPDX-License-Identifier: MIT
import sys
sys.path.insert(0,'run/scripts')
from events import *
f=R/'ENGLISH_FINDINGS.tsv'
def finding(path,a,b,why,correct,pr):
 n='content/'+path+'.tex'
 en='\n'.join((Path('trees/en')/n).read_text().splitlines()[a-1:b])
 item=[n,f'{a}-{b}',en,why,correct,pr]
 key=(n,f'{a}-{b}',why)
 if key in prior:assert prior[key]==item
 else:
  with f.open('a',newline='')as u:csv.writer(u,delimiter='\t').writerow(item)
 add('en-'+Path(n).stem+'-'+str(a),'ar-classical','accepted English',n+' '+item[1],'ENGLISH_FINDINGS.tsv, '+n+' '+item[1]+', '+pr,why+' '+correct,'finding',review)
prior={(r['file'],r['lines'],r['problem']):list(r.values()) for r in read(f)}
finding('set-theory/spine/stagesbasics',31,33,r'When \(\gamma=\beta\), the previous-stage strict induction clause alone does not give the inclusion cited here.',r'Use reflexivity for \(\gamma=\beta\). For \(\gamma<\beta\) use cumulativity at \(\beta\) and transitivity of \(V_\beta\).','No. The two contrapositives in PR 479 are later in the file.')
finding('lambda-calculus/syntax/alpha',236,239,'The words “we there is” combine two grammatical constructions in the abstraction case.',r'Read “By the inductive hypothesis, there is \(N^{\prime}\) such that”.','Yes. PR 484 replaces the entire proof, including this line.')
