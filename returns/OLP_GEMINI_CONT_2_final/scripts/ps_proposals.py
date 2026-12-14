# SPDX-License-Identifier: MIT
"""Produce and verify the Pashto register from the restored candidate and original English."""
from pathlib import Path
from hashlib import sha256
import csv
E,P=Path('trees/en'),Path('work/locale/ps')
O=Path('run/records/ps/proposals')
dest=Path('run/releases/ps/repo/PROPOSED_CORRECTIONS_CARRIED.tsv')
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
def add(n,el,pl,key,en,ps,why,start_en='',end_en='',start_ps='',end_ps=''):
 r=D[n-1]; f=r['file']
 assert key in r['source_ids'].split(', ') or (key in U and 'yes ('+key+' ' in r['in_open_pr'])
 a,b=excerpt(loc(E,f,el),start_en,end_en),excerpt(loc(P,f,pl),start_ps,end_ps)
 assert en in a and ps in b,(f,el,pl,a,b)
 assert all(t.count('$') % 2 == 0 and t.count('{')==t.count('}') for t in (a,b)), (key,el,pl)
 m.append([f+':'+pl,a,b,key])
 evidence.append([len(m),f,el,pl,key,n,sha256(a.encode()).hexdigest(),sha256(b.encode()).hexdigest(),why])
add(54,'47-48','45-47','ES-FORM-02-04','not the index','هر طبيعي عدد','The note accounts for every number in the fixed normal-form enumeration, including an index for a nowhere-defined function.')
add(54,'69-70','67-68','ES-FORM-02-04','not the index','د شاخص','The first enumerated consequence tests undefinedness at the diagonal argument without the extra non-index alternative.')
add(54,'81-84','79-82','ES-FORM-02-04','either','د شاخص','In the zero branch the index already denotes a partial recursive function. The contradiction compares the two values on that index.')
add(54,'86-89','84-87','ES-FORM-02-04','cannot, after all','په دواړو ممکنو حالتونو','The conclusion rejects both possible outputs and preserves the index obtained under the hypothesis.')
add(184,'71-72','72','BN-SRC-038',r'\RightLabel{\FalseCl}',r'\DischargeRule{\FalseCl}{1}','The one indexed discharge rule supplies the classical contradiction label. Its separate unindexed copy is absent.')
add(245,'90','89','BN-SRC-089',r'\land !B$)',r'\land !B)$','The conjunction row closes its parenthesis inside the math span. Only that row is named in the erratum.')
add(354,'39-41','37-40','ES-FORM-07-08',r'\Gamma)$',r'\Gamma$','The parenthetical phrase closes after the localized postposition, outside the mathematical context variable.')
add(537,'23-25','24-26','#484','etc. $',r'\rep{M}[1]$ او داسې نور','Hunk 484-54 places the continuation in prose. Both representatives share a single math span here and the continuation appears after it.')
add(649,'120','116-117','ES-FORM-11-19','only computable model','تر آيزومورفيزم پورې','The theorem qualifies uniqueness of the computable model up to isomorphism.')
add(788,'42-44','41-43','ES-FORM-13-02','every prefix occurring','هر پلي کېدونکي','Only the fourth item is involved. The prefix must be applicable to the modal rule.')
add(805,'29-34','30-36','ES-FORM-13-12','closed branch or a complete branch','ټولې څانګې تړي','The terminating alternatives close every branch or leave an open complete branch. No new finite-premise qualification was added.')
add(1238,'128-131','131-134','GEMINI-TA-EF-006',r'set \{0,1\}',r'$\{0,1\}$','The binary codomain is a set expression in math mode. The surrounding surjectivity condition is retained.')
add(142,'79-80','79-81','BN-SRC-076',r'\Value{t}','د هر تړلي ترم دپاره','The term-model valuation lemma now states the domain of the assertion explicitly, for every closed term.')
add(188,'69-71','67-69','ES-FORM-04-11','any term','هره تړلې اصطلاح','Universal elimination in the example allows any closed term in place of the quantified variable.','Since we can','','ځکه د عمومي')
add(194,'86-88','86-88','ES-FORM-04-13','can be anything','هره تړلې اصطلاح','The explanatory paragraph on existential introduction and universal elimination distinguishes closure of a term from the absence of any other condition.','','conditions.','','اندېښنه نۀ شته۔')
add(275,'80-81','80-81','BN-SRC-045','no\nrestrictions','تړلې اصطلاح','The statement about unrestricted instantiation of the two tableau rules concerns a closed term.','','term~$t$.','','بنديز نشته۔')
add(568,'139-140','141-142','ES-FORM-10-13','same tautologies','په ګډه بياني ژبه کښې','The comparison with classical tautologies is confined to the common language, excluding the additional operation.','','different.','','بېلې دي۔')
add(608,'80-81','81-82','ES-RES-025','we add','نوي او له يو بله بېل','The converse direction introduces constants explicitly new and pairwise distinct.','First, we add',r'$\Lang{L}$.','لومړے نوي','ورزياتوو۔')
add(896,'102-107','102-108','BN-SRC-549','conclusion sequent','لويه مقدمه','The second condition in the caption also excludes the eigenconstant from the major premise of existential elimination. Both mentions of the conclusion remain.')
add(1097,'20-22','19-21','ES-FORM-16-02','Any ball','د مثبتې شعاع هر ډک توپ','The Banach–Tarski statement specifies a solid ball of positive radius in three dimensions.')
add(1108,'43-46','48-53','BN-SRC-817','i.e.,','او په هره','Existence of a witness and exclusion of witnesses at smaller ranks are joined by a conjunction.','Now, if',r'\lnot \phi(x)$.','اوس که')
add(1252,'42-43','38-40','BN-SRC-162','leftmost square','د ننوت تر ټولو کيڼ','The head starts immediately to the right of the end marker, including the empty-input instance of that same position.','At the outset','initial state}.','په پيل کښې','تش مربع لولي۔')
add(1276,'240-242','241-244','ES-FORM-18-17','sound and complete','په اغېزمنه توګه شمېرل','The finite-validity corollary requires proofs enumerable by an effective procedure.')
add(1276,'254-256','257-259','ES-FORM-18-17','derivation','په اغېزمنه توګه شمېرل','The exercise repeats effective enumerability of proofs. The proposed explicit repetition of soundness and completeness is absent.','Use this to argue')
if __name__=='__main__':
 write(dest,'file_and_line english_a699128f edition_rendering proposal',m)
 write(O/'CARRIED_EDITS.tsv','entry file en_lines ps_lines proposal errata_record en_sha256 ps_sha256 reason',evidence)
 assert [list(r.values()) for r in read(dest)]==m
 print(len(m),len(set(r[1] for r in evidence)),sha256(dest.read_bytes()).hexdigest())
