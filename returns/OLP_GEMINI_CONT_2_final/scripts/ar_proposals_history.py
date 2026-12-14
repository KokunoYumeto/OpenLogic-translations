# SPDX-License-Identifier: MIT
"""Verify the Arabic evidence chain. Re-running this command renews review files only."""
from ar_proposals import E,P,O,D,U,read,write,evidence,dest,loc,sha256,m,verify
from pathlib import Path
import csv,json,re,collections
def digest(f):return sha256(Path(f).read_bytes()).hexdigest()
def window(x):
 z=tuple(map(int,x.split('-')))
 return z[0],z[-1]
def crossing(a,b):
 i,j=window(a);l,h=window(b)
 return i<=h and j>=l
def entries(f,label):
 return [str(i) for i,path,el,pl,*_ in evidence if path==f and (not label or crossing(el,label))]
verify()
inv={v['file']:v for v in read(O.parent/'structure/current/INVENTORY.tsv')}
assert len(inv)==722
markers=(r'\iftag{',r'\tagitem{',r'\RightLabel{',r'\LeftLabel{',r'\olfileid',r'\olref',r'\olimport',r'\includegraphics')
diff=[]
for f,r in inv.items():
 assert r['en_sha256']==digest(E/f) and r['ar_sha256']==digest(P/f),f
 e=(E/f).read_text('utf-8-sig')
 a=(P/f).read_text('utf-8-sig')
 for t in markers:
  if e.count(t)!=a.count(t):diff.append((f,t,e.count(t),a.count(t)))
 ids=lambda s:re.findall(r'\\olfileid(?:\[[^\]]+\])?((?:\{[^}]*\}){3})',s)
 if ids(e)!=ids(a):diff.append((f,'section key',ids(e)[0],ids(a)[0]))
assert len(diff)==15
local=[]
def point(s,el,al,why):
 f='content/'+('first-order-logic/' if s.split('/')[0]in ('axiomatic-deduction','natural-deduction','sequent-calculus','tableaux','completeness')else '')+s+'.tex'
 e,a=loc(E,f,el),loc(P,f,al)
 v=next(t for t in diff if t[0]==f)
 local.append([*v,el,al,sha256(e.encode()).hexdigest(),sha256(a.encode()).hexdigest(),why])
for sub,el,al in [('axiomatic-deduction','19','20'),('natural-deduction','24','24'),('sequent-calculus','24','24'),('tableaux','24','23')]:
 point(sub+'/proof-theoretic-notions',el,al,'In the '+sub.replace('-',' ')+' introduction, the semantic contrast uses structures in first-order logic and the English chapter’s own valuations in propositional logic. No inference changes.')
point('axiomatic-deduction/soundness','22','21','Validity of a theorem is called tautologicity in propositional logic. The accepted proof makes this same distinction at English line 64.')
point('completeness/compactness-direct','140-142','141-144','The two substitutions are paired locally. The single first-order condition contains both ends of the second substitution. No citation is lost or added.')
point('completeness/introduction','63','56','Register 1. The express proposal at this construction names the two contextual alternatives.')
point('completeness/outline','68','64','Condition (b) uses formula in the propositional alternative. Register 2 separately records the removal of the atomic limitation.')
point('completeness/outline','75','73','The propositional reading names the same formulas in the extended set as in the preceding construction.')
point('completeness/outline','76','74','The propositional reading names precisely the members of the original set, which are all sentences in this language.')
point('completeness/outline','78','76','The set defined by (b) ranges over formulas in the propositional reading where no variables can be bound or free by quantification.')
point('natural-deduction/provability-consistency','71-72','71','Register 3. A single indexed discharge label replaces two labels.')
point('tableaux/soundness','70-71','67-68','Register 7. The expressly proposed valuation alternative is present at the third location only.')
for s,reason in [('lambda-calculus/lambda-definability/lambda-definable-recursive','The chapter prefix ldf is used within the Arabic lambda-definability section.'),('lambda-calculus/syntax/beta','Non-PR legacy 401. The section shares the local syn prefix with conversion. The namespace correction also occurs in BN-SRC-289.'),('lambda-calculus/syntax/conversion','The section key uses the same local syn prefix as the beta section.'),('normal-modal-logic/axioms-systems/introduction','The opening section uses the local prf namespace of the modal proof chapter.'),('turing-machines/machines-computations/configuration','The section key follows the tur and mac prefixes of the surrounding machinery chapter.')]:
 f='content/'+s+'.tex'
 line=lambda p:str(next(i for i,t in enumerate((p/f).read_text().splitlines(),1)if r'\olfileid'in t))
 point(s,line(E),line(P),reason)
assert set(t[0]for t in local)==set(t[0]for t in diff)
write(O/'CONTROL_REVIEW.tsv','file control en_file_total_or_key ar_file_total_or_key en_lines ar_lines en_sha256 ar_sha256 reason',local)
draft='src/ar/PROPOSED_CORRECTIONS_CARRIED_DRAFT.tsv'
final='trees/ar/PROPOSED_CORRECTIONS_CARRIED.tsv'
layout='src/ar/layout/ar/files/PROPOSED_CORRECTIONS_CARRIED.tsv'
assert read(final)==read(layout)
sync=O.parent/'sync'
historical=Path('trees/ar/evidence/sync-20261130')
nov=read(historical/'PROPAGATION.tsv')
h=read(O/'OPEN_PR_HUNKS_ar.tsv')
places=read(O/'OPEN_PR_PASSAGES_ar.tsv')
s=read(sync/'PROPAGATION.tsv')
pp=read(sync/'PASSAGES.tsv')
N=read(O/'CARRIED_NON_PR.tsv')
A=read(sync/'ENGLISH_ERRATA.tsv')
assert len(h)==len(places)==921 and len(s)==len(pp)==len(nov)==1565 and (len(N),len(A))==(21,6)
assert len([r for r in h if '#'+r['hunk'].split('-')[0]in U])==914
assert collections.Counter(r['in_open_pr'].split(' (')[0]for r in D)=={'yes':1046,'other lines':206,'no':45}
ids={(r['file'],'#'+r['hunk'].split('-')[0]) for r in h}
for r in D:
 assert r['file']in inv
 if r['in_open_pr'].startswith('yes'):
  pr=re.search(r'#\d+',r['in_open_pr']).group()
  assert pr in U and (r['file'],pr)in ids
for r in N:
 if r['row']=='955':assert r['proposal']=='ERRATA_FOR_RICHARD.tsv' and D[1234]['file']==r['file'] and 'ES-FORM-18-04'in D[1234]['source_ids']
 else:assert any(x['file']==r['file']and r['proposal']in x['source_ids'].split(', ')for x in D)
for source,index,count in [(draft,'DRAFT_INDEX_ar',1138),(final,'PROPOSED_CORRECTIONS_INDEX_ar',955)]:
 idx=read(O/(index+'.tsv'))
 assert len(idx)==len(read(source))==count
 for i,(r,q)in enumerate(zip(read(source),idx),1):
  assert q['source_row']==str(i) and r['file_and_line'].startswith(q['file']) and r['proposal']==q['legacy_id'],(source,i,r['file_and_line'],r['proposal'],q)
  tab=h if q['key_column']=='hunk'else N
  keys=set(q['keys'].split())
  valid={u[q['key_column']]for u in tab if u['file']==q['file']}
  assert keys and keys<=valid,(i,keys-valid)
spans=[]
for name,key,rows,text in [('open','hunk',h,places),('sync','row',s,pp),('nonPR','row',N,N),('legacy','erratum',A,A)]:
 for r,frag in zip(rows,text):
  assert r[key]==frag[key]
  if name=='sync':
   assert all(r[k]==frag[k]for k in ('file','english_lines','arabic_lines'))
   hist=nov[int(r[key])-1]
   assert hist['path']==r['file']and hist['change_id']==r['change_id']and hist['code']=='ar'
  f=r['file'];a=r['english_lines'];b=r['arabic_lines']
  if a:e=loc(E,f,a);p=loc(P,f,b)
  else:
   assert r[key]in ('391-02','392-01')
   if r[key]=='391-02':assert not(E/f).is_file()and not(P/f).is_file()
   assert not b
   e=p=''
  assert e==json.loads(frag['english'])and p==json.loads(frag['arabic']),(name,r[key])
  he=sha256(e.encode()).hexdigest();hp=sha256(p.encode()).hexdigest()
  if name=='open':assert r['english_sha256']==he and r['arabic_sha256']==hp
  spans.append([name,r[key],f,a,b,he,hp,','.join(entries(f,a))])
write(O/'SOURCE_WINDOWS.tsv','series key file en_lines ar_lines en_sha256 ar_sha256 English_window_touches_register',spans)
# A proposal in the comparison window may concern a different edit from the hunk itself.
changes={
 '473-22':(1,False,'The article and verb corrections do not require a distinct Arabic clause. The construction in this window independently carries the structure and valuation alternatives of GEMINI-TR-EF-015.'),
 '473-25':(2,True,'Condition (b) omits the atomic restriction. The following definition still takes the set of added formulas only.'),
 '474-90':(7,True,'The closed branch contains opposite signs. The impossibility clause distinguishes a structure from a valuation. The additional separate cases for truth and falsity are absent.'),
 '484-54':(9,True,'The two representatives share one math span. The continuation وهكذا follows it in prose, carrying the punctuation repair in part.'),
 '187':(7,True,'The last impossibility in the closed-branch argument is expressed for a structure in the first-order case and a valuation otherwise.'),
 '524':(7,True,'The two signs are retained on each closed branch. The valuation alternative survives at this reference to a structure, without the proposed extra closure cases.'),
 '572':(1,False,'The English wording edit does not affect the argument. Independently, the construction now names a valuation in its propositional alternative, as in GEMINI-TR-EF-015.'),
 '577':(2,True,'The construction admits arbitrary sentences in condition (b). Only the first of the two proposed changes in hunk 473-25 is present.'),
 '724':(12,False,'The end of the constant case overlaps the register excerpt. The subsequent replacement variable has no new free-or-bound absence condition.'),
 '1033':(8,False,'Independence is still defined without an additional hypothesis. The parenthesis on the set of sentences closes outside math under ES-FORM-07-08.'),
 '1163':(9,False,'The surrounding variable convention and the definition on classes retain the accepted reading. The intervening continuation in prose is a separate retained part of hunk 484-54.')}
assert {k for name,k,*_,entry in spans if entry}==set(changes)
rec=[]
for path,keycol,col,rows in [(O/'OPEN_PR_HUNKS_ar.tsv','hunk','result',h),(sync/'PROPAGATION.tsv','row','decision',s)]:
 original=read('cp/'+str(path.relative_to('run')))
 for r,t in zip(rows,original,strict=True):
  k=r[keycol]
  if k in changes:
   j,partial,why=changes[k]
   assert entries(r['file'],r['english_lines'])==[str(j)]
   r['reason']=why+' Register entry '+str(j)+'.'
   if partial:r[col]='carried proposal in part'
   rec.append([path.name,k,j,t[col],r[col],r['file'],r['arabic_lines'],sha256(loc(P,r['file'],r['arabic_lines']).encode()).hexdigest(),r['reason']])
  else:assert r==t
 assert len(rows)==len(set(x['reason']for x in rows)) or keycol=='hunk'
 for where in (path,dest.parent.parent/path.name):
  if read(where)==rows:continue
  assert read(where)==original
  with where.open('w',newline='',encoding='utf-8')as stream:
   w=csv.DictWriter(stream,fieldnames=list(rows[0]),delimiter='\t')
   w.writeheader();w.writerows(rows)
 assert digest(path)==digest(dest.parent.parent/path.name)
assert read(sync/'UNCLEAR.tsv')==[r for r in s if r['triage']=='UNCLEAR']==read(dest.parent.parent/'UNCLEAR.tsv')
write(O/'REASON_ADDENDUM.tsv','ledger key register_entry cp09_result current_result file ar_lines passage_sha256 clarification',rec)
legacy=read(historical/'ENGLISH_ERRATA_NEW.tsv')
carried=read(historical/'ENGLISH_ERRATA_CARRIED.tsv')
assert len(legacy)==10 and len(carried)==6 and {r['erratum']for r in carried}=={r['erratum']for r in A}
history=[]
for r in legacy:
 key=r['id']
 q=next((a for a in A if a['erratum']==key),None)
 if q:
  assert q['file']==next(a['english_file']for a in carried if a['erratum']==key)
  group='legacy'
 else:
  q=s[{'EN-001':502,'EN-004':841,'EN-005':1133,'EN-006':1529}[key]-1]
  group='sync'
 assert r['file']==q['file']
 history.append([key,r['file'],r['line'],group,q.get('row',key),q['english_lines'],q['arabic_lines'],q['reason']])
write(O/'HISTORICAL_REPORTS.tsv','report file old_locator series key en_lines ar_lines current_observation',history)
products=[]
for path,n in [('src/ERRATA_FOR_RICHARD.tsv',len(D)),('src/UPSTREAM_PRS_20261213.tsv',len(read('src/UPSTREAM_PRS_20261213.tsv'))),(draft,1138),(final,955),(layout,955),(historical/'PROPAGATION.tsv',len(nov)),(historical/'ENGLISH_ERRATA_NEW.tsv',len(legacy)),(historical/'ENGLISH_ERRATA_CARRIED.tsv',len(carried)),(O/'OPEN_PR_HUNKS_ar.tsv',len(h)),(sync/'PROPAGATION.tsv',len(s)),(O/'SOURCE_WINDOWS.tsv',len(spans)),(O/'CONTROL_REVIEW.tsv',len(local)),(O/'HISTORICAL_REPORTS.tsv',len(history)),(O/'REASON_ADDENDUM.tsv',len(rec)),(O/'CARRIED_EDITS.tsv',len(evidence)),(dest,len(m))]:
 products.append([str(path),n,digest(path)])
write(O/'PROPOSAL_INPUTS_AND_RESULTS.tsv','path records sha256',products)
print('Verified',len(inv),'units,',len(spans),'windows and absences,',len(history),'historic reports,',len(rec),'ledger clarifications,',len(m),'register entries')
