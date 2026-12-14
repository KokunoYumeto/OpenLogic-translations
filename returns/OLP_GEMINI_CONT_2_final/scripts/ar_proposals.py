# SPDX-License-Identifier: MIT
"""Produce and verify the Modern Standard Arabic register from the restored candidate and original English."""
from pathlib import Path
from hashlib import sha256
import csv
E,P=Path('trees/en'),Path('work/locale/ar')
O=Path('run/records/ar/proposals')
dest=Path('run/releases/ar/repo/PROPOSED_CORRECTIONS_CARRIED.tsv')
def read(p):
 with Path(p).open(encoding='utf-8-sig',newline='') as f:
  return list(csv.DictReader(f,delimiter='\t'))
def write(p,h,rr):
 with p.open('w',encoding='utf-8',newline='') as f:
  w=csv.writer(f,delimiter='\t',lineterminator='\n')
  w.writerow(h.split())
  w.writerows(rr)
def loc(p,f,l):
 a,*t=map(int,l.split('-'))
 lines=(p/f).read_text('utf-8-sig').splitlines()
 assert 1<=a<=(t or [a])[0]<=len(lines)
 return '\n'.join(lines[a-1:(t or [a])[0]])
D=read('src/ERRATA_FOR_RICHARD.tsv')
U=[r['number']for r in read('src/UPSTREAM_PRS_20261213.tsv')if r['state_13_dec_2026']=='OPEN']
assert U==[f'#{k}'for k in range(470,485)] and len(D)==1297
m=[]; evidence=[]
def excerpt(s,start,end):
 if start:
  s=s[s.index(start):]
 if end:
  s=s[:s.index(end)+len(end)]
 return s
def add(n,el,pl,key,en,ar,why,start_en='',end_en='',start_ar='',end_ar=''):
 r=D[n-1]; f=r['file']
 assert key in r['source_ids'].split(', ') or (key in U and 'yes ('+key+' ' in r['in_open_pr'])
 a,b=excerpt(loc(E,f,el),start_en,end_en),excerpt(loc(P,f,pl),start_ar,end_ar)
 assert en in a and ar in b,(f,el,pl,a,b)
 assert all(t.count('$') % 2 == 0 and t.count('{')==t.count('}') for t in (a,b)), (key,el,pl)
 m.append([f+':'+pl,a,b,key])
 evidence.append([len(m),f,el,pl,key,n,sha256(a.encode()).hexdigest(),sha256(b.encode()).hexdigest(),why])
add(160,'62-65','54-57','GEMINI-TR-EF-015',r'constructs !!a{structure}',r'\iftag{FOL}{!!a{structure}}{!!a{valuation}}','The construction is of a structure with the first-order selector and a valuation otherwise.','For what','satisfies the set).','فالبرهان','ترضي المجموعة).')
add(166,'66-71','62-68','#473','atomic !!{sentence}','نضمن أنه لكل','Condition (b) no longer limits completeness to atomic sentences. The later description still takes the set of added formulas only, so there is no second change for the definition of that set.','','','','وهكذا.')
add(184,'71-72','71','BN-SRC-038',r'\RightLabel{\FalseCl}',r'\DischargeRule{\FalseCl}{1}','The indexed discharge supplies the classical contradiction label once. Its separate unindexed copy is absent.')
add(194,'86-88','83-84','ES-FORM-04-13','can be anything','الحد المغلق','The explanation of existential introduction and universal elimination allows arbitrary choice within the class of closed terms and denies any eigenvariable restriction.','','conditions.','','كيف اتفق.')
add(217,'80-84','81-84','F8-MR-EN-008','no restrictions','من جهة المتغير المميَّز','Partial only. The no-restrictions clause specifies that the term is unrestricted with respect to the eigenvariable condition, compatible with the existing closed-term convention. The following requirement still concerns the upper sequent. No lower-sequent reformulation is present.','','upper sequent.','','التتابعية العليا.')
add(245,'90','86','BN-SRC-089',r'\land !B$)',r'\land !B)$','In the conjunction row, the closing parenthesis is inside the displayed math span.')
add(279,'68-71','65-68','EFR-110','no structure can',r'\iftag{FOL}{بنية}{تقييم}','The third occurrence identified in the erratum distinguishes structures from valuations. The earlier two still refer to a structure, and the proof still uses opposite signs on each closed branch.','A closed','','لكن ال!!{tableau}')
add(354,'41','37-38','ES-FORM-07-08',r'\Gamma)$',r'\Gamma$).','The closing parenthesis of the prose gloss on independence falls outside the math span.','Such !!a{sentence}','','وتسمى',r'(عن~$\Gamma$).')
add(537,'23-25','22-24','#484','etc. $',r'\rep{M}[1]$، وهكذا','The continuation is outside math mode. The two indexed representatives continue to share one math span.')
add(649,'120','108-109','ES-FORM-11-19','only computable model','حتى التشاكل','Tennenbaum’s theorem qualifies uniqueness of the computable model by isomorphism.')
add(775,'154','150','BN-SRC-339','(or?)','الصالحة وغير الصالحة','The caption affirms that both valid and invalid schemas are shown, dropping the editorial question about the conjunction.')
add(859,'395-400','387-393','F9-EN-PT-INTERPOLATION-VARIABLE-TERM','can only','إلا متغيرًا أو','In the absence of function symbols, a variable term retains the induction interpolant. A constant remains the other case.','Now remember','as the interpolant.','ولأننا','فنأخذ\n    $!C_1$ صيغة للاستيفاء.')
add(1276,'254-256','249-251','ES-FORM-18-17','derivation','فعّال','The exercise requires an effective derivation system. It leaves soundness and completeness implicit. The preceding corollary does not add the effectiveness qualification.','Use this','','واستعمل ذلك')
def verify():
 assert len(m)==len(evidence)==len(set(r[1]for r in evidence))==13
 assert all(ln.strip() for row in m for ln in row)
 assert [list(r.values()) for r in read(dest)]==m
 assert dest.read_bytes()==(P/dest.name).read_bytes()
 assert dest.read_bytes().splitlines()[0]==b'file_and_line\tenglish_a699128f\tedition_rendering\tproposal'
 assert [list(r.values())for r in read(O/'CARRIED_EDITS.tsv')]==[list(map(str,row)) for row in evidence]
 return len(m),len(set(r[1]for r in evidence)),sha256(dest.read_bytes()).hexdigest()
if __name__=='__main__':
 import sys
 assert sys.argv[1:] in (['--verify'],[])
 if not sys.argv[1:]:
  write(dest,'file_and_line english_a699128f edition_rendering proposal',m)
  write(O/'CARRIED_EDITS.tsv','entry file en_lines ar_lines proposal errata_record en_sha256 ar_sha256 reason',evidence)
  (P/dest.name).write_bytes(dest.read_bytes())
 print(*verify())
