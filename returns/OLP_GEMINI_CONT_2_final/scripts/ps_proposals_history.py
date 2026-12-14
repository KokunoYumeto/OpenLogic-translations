# SPDX-License-Identifier: MIT
from pathlib import Path
import csv,re,collections,json
cp=Path('cp/releases/ps')
def read(p):
 with Path(p).open(encoding='utf-8-sig',newline='') as f:
  return list(csv.DictReader(f,delimiter='\t'))
actions=json.load(open('trees/ps/evidence/SOURCE_CORRECTIONS.json'))['actions']
def first(s):
 m=re.search(r'(\d+)',s)
 return int(m.group()) if m else None
old=collections.defaultdict(list)
for nm,key,tk in [('OPEN_PR_HUNKS_ps','hunk','H'),('PROPAGATION','row','P'),('CARRIED_NON_PR','row','N'),('ENGLISH_ERRATA','erratum','E'),('ENGLISH_HUNKS_ps','id','A')]:
 for r in read(cp/(nm+'.tsv')):
  ln=r.get('english_lines')or r.get('English_lines')
  if not ln:continue
  ij=list(map(int,re.findall(r'\d+',ln)))
  if not ij:continue
  old[r['file']].append((min(ij),max(ij),tk+r[key],r['reason']))
for r in read('cp/REPAIR.tsv'):
 if r['edition']!='ps':continue
 l=r['english'].strip('\n')
 p=Path('trees/en',r['file'])
 if not p.is_file() or not l:continue
 e=p.read_text(encoding='utf-8-sig')
 if e.count(l)!=1:continue
 a=e[:e.find(l)].count('\n')+1
 old[r['file']].append((a,a+l.count('\n'),r['id'],r['reason']))
def near(r):
 p=r['source_path']; s=r.get('source_locator','').split(':',1)[-1].split(';')[0].strip()
 if s.startswith('block'):return []
 n=first(s)
 if not n:return []
 return sorted((max(0,a-n,n-b),key,a,b,reason) for a,b,key,reason in old[p])
def run():
 import ast
 from ps_proposals import E,P,O,D,U,write,evidence,dest,loc,sha256,m
 def digest(f):return sha256(Path(f).read_bytes()).hexdigest()
 def window(x):
  z=tuple(map(int,x.split('-')))
  return z[0],z[-1]
 def crossing(a,b):
  i,j=window(a);l,h=window(b)
  return i<=h and j>=l
 assert [list(r.values())for r in read(dest)]==m
 inv={v['file']:v for v in read(O.parent/'structure/current/INVENTORY.tsv')}
 assert len(inv)==722 and len(actions)==626
 markers=(r'\iftag{',r'\tagitem{',r'\RightLabel{',r'\LeftLabel{',r'\olfileid',r'\olref')
 diff=[]
 for f,r in inv.items():
  assert r['en_sha256']==digest(E/f)and r['ps_sha256']==digest(P/f),f
  english=(E/f).read_text('utf-8-sig')
  pashto=(P/f).read_text('utf-8-sig')
  for t in markers:
   a,b=english.count(t),pashto.count(t)
   if a!=b:diff.append((f,t,a,b))
 assert sorted(diff)==[('content/first-order-logic/completeness/compactness-direct.tex',r'\iftag{',15,16),('content/first-order-logic/natural-deduction/provability-consistency.tex',r'\RightLabel{',12,11)]
 draft='src/ps/PROPOSED_CORRECTIONS_CARRIED_DRAFT.tsv'
 final='trees/ps/PROPOSED_CORRECTIONS_CARRIED.tsv'
 prep='src/ps/build_ps_carried_final.py'
 ext=next(ast.literal_eval(t.value)for t in ast.parse(Path(prep).read_text()).body if isinstance(t,ast.Assign) and t.targets[0].id=='EXTRA_ROWS')
 def fields(rr):
  return collections.Counter(tuple(v.strip()for v in x.values())for x in rr)
 assert fields(read(final))==fields(read(draft)+ext) and len(read(draft))==1104 and len(ext)==8
 idx=read(cp/'PROPOSED_CORRECTIONS_INDEX_ps.tsv')
 h=read(O/'OPEN_PR_HUNKS_ps.tsv')
 places=read(O/'OPEN_PR_PASSAGES_ps.tsv')
 sync=O.parent/'sync'
 ps=read(sync/'PROPAGATION.tsv')
 pp=read(sync/'PASSAGES.tsv')
 N=read(sync/'CARRIED_NON_PR.tsv')
 A=read(sync/'ENGLISH_ERRATA.tsv')
 assert len(h)==len(places)==921 and len(ps)==len(pp)==1565 and (len(N),len(A))==(19,6)
 assert len([r for r in h if '#'+r['hunk'].split('-')[0]in U])==914
 assert collections.Counter(r['in_open_pr'].split(' (')[0]for r in D)=={'yes':1046,'other lines':206,'no':45}
 ids={(r['file'],'#'+r['hunk'].split('-')[0]) for r in h}
 for r in D:
  assert r['file']in inv
  if r['in_open_pr'].startswith('yes'):
   pr=re.search(r'#\d+',r['in_open_pr']).group()
   assert pr in U and (r['file'],pr)in ids
 assert len(idx)==len(read(final))==1112
 assert len({r['proposal'] for r in N})==18
 assert all(any(x['file']==r['file']and r['proposal']in x['source_ids'].split(', ')for x in D)for r in N)
 for i,(r,q) in enumerate(zip(read(final),idx),1):
  assert q['source_row']==str(i) and r['file_and_line'].startswith(q['file'])and r['proposal']==q['legacy_id']
  tab=h if q['key_column']=='hunk' else N
  keys=set(q['keys'].split())
  valid={u[q['key_column']]for u in tab if u['file']==q['file']}
  assert keys and keys<=valid,(i,keys-valid)
 def entries(f,label):
  return [str(i) for i,path,el,pl,*_ in evidence if path==f and (not label or crossing(el,label))]
 # Record row counts, both path identifiers and each comparison's digest.
 spans=[]
 for name,key,rows,text in [('open','hunk',h,places),('sync','row',ps,pp),('nonPR','row',N,N),('legacy','erratum',A,A)]:
  for r,frag in zip(rows,text):
   assert r[key]==frag[key]
   if name=='sync':assert all(r[k]==frag[k]for k in ('file','english_lines','pashto_lines'))
   f=r['file'];a=r['english_lines'];b=r['pashto_lines']
   if a:
    e=loc(E,f,a);p=loc(P,f,b)
   else:
    assert r[key]in ('391-02','392-01')
    if r[key]=='391-02':assert not (E/f).is_file() and not(P/f).is_file()
    assert not b
    e=p=''
   assert e==json.loads(frag['english']) and p==json.loads(frag['pashto']),(name,r[key])
   he=sha256(e.encode()).hexdigest();hp=sha256(p.encode()).hexdigest()
   if name=='open':assert r['english_sha256']==he and r['pashto_sha256']==hp
   spans.append([name,r[key],f,a,b,he,hp,','.join(entries(f,a))])
 write(O/'SOURCE_WINDOWS.tsv','series key file en_lines ps_lines en_sha256 ps_sha256 English_window_touches_register',spans)
 # A locator from a historical source version guides review. It does not identify a present reading.
 ar=[]
 for i,r in enumerate(actions,1):
  f=r['source_path'];lc=r.get('source_locator','').split(':',1)[-1].split(';')[0].strip()
  j=r.get('source_line_1based') or (None if lc.startswith('block') else first(lc))
  assert inv[f]['ps_sha256']!=r['target_sha256']
  match=sorted((max(0,a-j,j-b),key)for a,b,key,y in old[f]) if j else []
  key=' '.join(k for d,k in match if d==0)
  if not key and match:key=match[0][1]
  ar.append([i,r['id'],f,inv[f]['unit'],lc,j or '',key,match[0][0]if match else '',','.join(entries(f,None)),inv[f]['ps_sha256']])
 write(O/'HISTORICAL_ACTIONS.tsv','ordinal action file unit historic_locator historic_first_line checkpoint09_locator line_distance register_entries_in_file current_ps_sha256',ar)
 reason=[
 ('ps-pr-483-66','483-66','42-43','The two occurrences of range in the function discussion are rendered by وتلو سېټ. The former reason quoted a word from another language.'),
 ('ps-sync-810','810','42-43','The episode about the codomain was reversed by the Pashto repairs. Both uses are now وتلو سېټ.'),
 ('ps-sync-148','148','93-104','The displayed output stops at the underbrace in line 98. No infinite string of ones follows it.'),
 ('ps-sync-206','206','35','The theorem permits a partial function. The proof at this point has the unqualified computable function.'),
 ('ps-sync-428','428','129-133','The ordered-field condition follows the ordered-ring clause directly, with no added distinction between zero and one.'),
 ('ps-sync-558','558','198','The compactness argument takes the largest index directly and has no preliminary treatment of the empty subset.'),
 ('ps-pr-484-54','484-54','24-26','Register entry 8 retains the proposal to put the continuation in prose, although the two representatives remain in one math span.')]
 rec=[]
 for id,k,pl,why in reason:
  r=next(x for x in (h if '-'in k else ps)if x.get('hunk',x.get('row'))==k)
  f=r['file']
  assert crossing(r['pashto_lines'],pl)
  rec.append([id,f,pl,sha256(loc(P,f,pl).encode()).hexdigest(),why])
 write(O/'REASON_ADDENDUM.tsv','prior_statement file ps_lines passage_sha256 clarification',rec)
 rows=[]
 for f,n in [('src/ERRATA_FOR_RICHARD.tsv',len(D)),('src/UPSTREAM_PRS_20261213.tsv',len(read('src/UPSTREAM_PRS_20261213.tsv'))),(draft,1104),(prep,len(ext)),(final,len(idx)),('trees/ps/evidence/SOURCE_CORRECTIONS.json',len(actions)),(O/'SOURCE_WINDOWS.tsv',len(spans)),(O/'HISTORICAL_ACTIONS.tsv',len(ar)),(O/'REASON_ADDENDUM.tsv',len(rec)),(dest,len(m))]:
  rows.append([str(f),n,digest(f)])
 write(O/'PROPOSAL_INPUTS_AND_RESULTS.tsv','path records sha256',rows)
 print('Verified',len(inv),'units,',len(spans),'windows and absences,',len(ar),'historical actions,',len(m),'register entries')
if __name__=='__main__':run()
