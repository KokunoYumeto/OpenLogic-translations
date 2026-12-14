# SPDX-License-Identifier: MIT
"""Build and independently compare the four-field Classical Arabic release register. Use --inspect for in-progress review, --build to write, --verify for read-only validation."""
from ac_proposals_audit import *
from io import StringIO
from functools import lru_cache
from ac_proposals_view import summary
def tsv(fields,rows):
 s=StringIO(newline='');w=csv.writer(s,delimiter='\t',lineterminator='\n');w.writerow(fields.split());w.writerows(rows);return s.getvalue().encode()
def balanced(s):
 t='\n'.join(re.split(r'(?<!\\)%',x)[0]for x in s.splitlines())
 if not t.strip():t=s
 t=t.replace(chr(92)*2,'')
 t=re.sub(r'\\[{}$%]', '',t)
 nesting=0
 for token in re.findall(r'[{}]',t):
  nesting+=1 if token=='{'else -1
  if nesting<0:return False
 return t.count('$')%2==0 and t.count('{')==t.count('}') and t.count(r'\[')==t.count(r'\]')
def expand(p,f,z,maxextra=40):
 a,b=bound(z);d=doc(p,f)
 if not(1<=a<=b<=len(d)): raise ValueError((f,z,len(d)))
 for inc in range(maxextra+1):
  for extra in range(inc+1):
   u,v=a-extra,b+inc-extra
   if u<1 or v>len(d):continue
   t='\n'.join(d[u-1:v]); 
   if balanced(t):return rng(u,v),True
 return z,False
def source(k):
 if k.startswith('E'):return er[int(k[1:])-1]
 return H[k]
def prop(k):
 if k.startswith('E'):return source(k)['source_ids'].split(',')[0].strip()
 return '#'+k.split('-')[0]
def reviews():
 for p in sorted(O.glob('Review_*.txt')):
  tag=p.stem.split('_')[1]
  for lineno,line in enumerate(p.read_text().splitlines(),1):
   if not line.strip() or line.startswith('#'):continue
   try:
    n,ee,ff,why=line.split(maxsplit=3)
    k='E'+str(int(n))if tag=='E'else tag+'-'+n.zfill(2)
    x=source(k);f=x['file'] if k!='E1167' else er[1167]['file']
    assert (ee=='-')==(ff=='-')
    if ee=='-':yield (k,f,ee,ff,'','',why,True,'');continue
    en,be=expand(E,f,ee);ac,bp=expand(P,f,ff)
    a,b=loc(E,f,en),loc(P,f,ac)
    assert a.strip()and b.strip()
    yield (k,f,en,ac,a,b,why,be and bp,(''if be else 'E')+(''if bp else 'F'))
   except Exception as ex:print('ERROR',p.name,lineno,line,repr(ex));raise
def inspect():
 rr=list(reviews()); covered=set();dups={};bads=defaultdict(list);tags=defaultdict(list)
 for k,f,en,ac,a,b,why,ok,m in rr:
  covered.add(k);tags[k.split('-')[0]if '-'in k else 'E'].append(k)
  if en=='-':continue
  if (f,en,ac) in dups:print('Dupe',dups[f,en,ac],k,en,ac)
  dups[f,en,ac]=k
  if not ok:bads[k[:3]if '-'in k else 'E'].append(k+' '+m)
  if '-'in k and interval(H[k]['affected'],en)>12:print('Far',k,en,H[k]['affected'])
  if '-'in k and interval(H[k]['ac'],ac)>8:print('Far AC',k,ac,H[k]['ac'])
 for x in sorted(tags):print(x,len(set(tags[x])),len(tags[x]),'imbalanced',' '.join(bads[x]))
 needed=[k for k in H if k not in covered]
 print('Missing PR',dict(Counter(k[:3]for k in needed)))
 print('Other errata',','.join(str(i)for i,r in enumerate(er,1)if not r['in_open_pr'].startswith('yes') and f'E{i}'not in covered))
 print('CARRIED so far',len(dups))

def links(i,decisions):
 x=er[i-1]
 own='E'+str(i)
 direct=[own]if own in decisions else []
 add={219:['474-63','474-64'],651:['477-42'],871:['482-29'],879:['482-37'],1128:['479-25'],971:['482-42','482-43','482-44'],161:['E162'],970:['482-42','482-43','482-44'],1044:['482-88'],162:['473-23'],73:['481-07'],67:['475-42'],94:['474-07'],645:['477-39'],1046:['482-90']}
 add.update({740:['E741','480-46'],742:['E740','480-46'],750:['480-51','480-52'],453:['481-40'],492:['484-23','484-24'],282:['E284'],283:['E284'],968:['482-40'],1033:['482-74','482-75'],933:['483-43'],95:['474-08'],154:['E155'],160:['473-22'],192:['474-35'],219:['474-63','474-64'],334:['E330'],470:['484-06'],713:['E714'],714:['E713'],812:['E825'],813:['E825'],829:['E825'],983:['483-70'],1251:['475-49'],1252:['475-50']})
 if i in add:
  more=[k for k in add[i] if k in decisions and source(k)['file']==x['file']]
  if more:return direct+more
 if direct:return direct
 assert x['in_open_pr'].startswith('yes'),i
 q=re.search(r'#(\d+) L(\d+)',x['in_open_pr'])
 keys=[k for k in byfile[x['file']] if k.startswith(q[1]+'-')]
 close=min(interval(H[k]['affected'],q[2])for k in keys)
 return [k for k in keys if interval(H[k]['affected'],q[2])==close]
def build():
 from ac_proposals_history import claims,sync,near
 rr=list(reviews());out={};rows=[];ap=[];dec=[];ords=defaultdict(list);why=defaultdict(list);byloc=defaultdict(list)
 assert all(x[7] for x in rr)
 assert {x[0]for x in rr if x[0]in H}==set(H)
 assert {i for i,x in enumerate(er,1)if not x['in_open_pr'].startswith('yes')}<={int(x[0][1:])for x in rr if x[0][0]=='E'}
 assert len(set(x[6]for x in rr if x[2]!='-'))==sum(x[2]!='-'for x in rr)
 for k,f,en,ac,a,b,w,okay,m in sorted(rr,key=lambda z:(z[1],first(z[3])or 999999,first(z[2]),z[0])):
  why[k].append(w)
  if en!='-':
   assert (a,b)==(loc(E,f,en),loc(P,f,ac))
   assert prop(k)and a.strip() and b.strip()
   rows.append((f+':'+ac,a,b,prop(k)))
   n=len(rows);ords[k].append(n);byloc[f].append((n,k,en,ac,w))
   ap.append((n,k,f,en,ac,prop(k),h(a),h(b),w))
   dec.append((k,f,en,ac,n,h(a),h(b),w))
  else:
   z=source(k);x=z['en'];y=z['ac']
   dec.append((k,f,x,y,'',h(loc(E,f,x)),h(loc(P,f,y)),w))
 assert len(set(rows))==len(rows)
 assert len(set((r[2],r[3],r[4])for r in ap))==len(ap)
 root=P/X.name
 out[root]=tsv('file_and_line english_a699128f edition_rendering proposal',rows)
 out[O/'CARRIED_EDITS.tsv']=tsv('register_row review_key file en_lines ac_lines proposal english_sha256 classical_arabic_sha256 reason',ap)
 out[O/'PROPOSAL_DECISIONS.tsv']=tsv('review_key file en_passage_or_window ac_passage_or_window register_row english_sha256 classical_arabic_sha256 comparison',dec)
 def listing(keys):
  return ' '.join(str(n)for n in sorted({n for k in keys for n in ords[k]}))
 def reasoning(keys):
  return ' '.join(dict.fromkeys(w for k in keys for w in why[k]))
 erl=[];ix={}
 for i,x in enumerate(er,1):
  keys=links(i,why);ix[i]=keys
  assert keys and all(k in why and source(k)['file']==x['file']for k in keys),(i,keys,x['file'])
  erl.append((i,x['source_ids'],x['file'],x['en'],x['ac'],x['in_open_pr'],' '.join(keys),listing(keys),reasoning(keys)))
 out[O/'ERRATA_REVIEW.tsv']=tsv('erratum_row source_ids file en_lines ac_search_window supplied_pr_index compared_keys register_rows_at_those_keys findings_at_compared_keys',erl)
 for group,src in [('DRAFT',draft),('PRIOR',prior)]:
  items=[]
  for j,f,en,ac,keys,q in claims(src,ix):
   x=src[j-1]
   basis=reasoning(keys)
   if group=='PRIOR' and j==276:basis='The claimed patch has no edit in this file. The application case is checked separately against the initial-part lemma.'
   if group=='PRIOR' and j==234:basis='The cited erratum concerns the opening prime sets. It does not authorize an extra negation proof at the empty case.'
   assert basis and all(source(k)['file']==f for k in keys),(group,j,f,keys)
   items.append((j,f,x['proposal'],h(x['english_a699128f']),h(x['edition_rendering']),q,en,ac,h(loc(E,f,en)),h(loc(P,f,ac)),' '.join(keys),listing(keys),basis))
  out[O/(group+'_REVIEW.tsv')]=tsv('inherited_row file historical_attribution historical_english_sha256 historical_rendering_sha256 locator_score en_window ac_window english_sha256 classical_arabic_sha256 compared_keys register_rows_at_those_keys findings_in_scope',items)
 repairs=defaultdict(list)
 for r in read('run/REPAIR.tsv'):
  if r['edition']=='ar-classical':repairs[r['file']].append(r)
 hist=[]
 for j,x,f,en,ac,m,n in sync():
  keys=near(f,en,ix)
  associated=[k for _,k,e,a,w in byloc.get(f,()) if interval(e,en)<=1 or interval(a,ac)==0]
  keys=list(dict.fromkeys(keys+associated))
  matched=[r['id']for r in repairs[f] if first(r['line_at_edit']) and interval(ac,str(first(r['line_at_edit'])))<=2]
  hist.append((j,x['change_id'],x['status'],f,en,ac,h(loc(E,f,en)),h(loc(P,f,ac)),m,n,' '.join(keys),listing(keys),' '.join(matched)))
 out[O/'SYNC_REVIEW.tsv']=tsv('historical_row change_id former_status file en_lines ac_window english_sha256 classical_arabic_sha256 prior_old_token_coverage prior_new_token_coverage comparison_keys register_rows_at_those_keys repairs_near_window',hist)
 old=[]
 for typ,series in [('introduced',findings),('carried',applied)]:
  for r in series:
   name=r.get('erratum',r.get('id'))
   q=next(v for v in findings if v['id']==name)
   f=q['file'];en=locate(f,first(q['line']),q['English']);ac=mapped(f,en,2)
   keys=near(f,en,ix,3)
   old.append((typ,name,f,en,ac,h(loc(E,f,en)),h(loc(P,f,ac)),' '.join(keys),listing(keys)))
 out[O/'SYNC_ERRATA.tsv']=tsv('historical_list old_id file en_lines ac_window english_sha256 classical_arabic_sha256 comparison_keys register_rows_at_those_keys',old)
 telegram=[]
 for k,e,a,t in [('475-35',15,15,'Division subject to a positive divisor.'),('475-51',119,40,'The Berlin workshop.'),('482-46',103,82,'Finite equality-free sequents.'),('483-70',42,44,'Principal beta redexes.')]:
  found=[z for z in ap if z[1]==k and not interval(z[3],str(e))and not interval(z[4],str(a))]
  assert found,(k,e,a,ords[k])
  telegram.append((k,found[0][0],*found[0][2:8],t))
 out[O/'REVIEW_002.tsv']=tsv('review_key register_row file en_lines ac_lines proposal english_sha256 classical_arabic_sha256 subject',telegram)
 numfiles=len(set(x[2] for x in ap))
 assert numfiles==len(byloc)==len(set(r['file'] for r in csv.DictReader(StringIO(out[O/'CARRIED_EDITS.tsv'].decode()),delimiter='\t')))
 print('Classical Arabic register',len(rows),'rows in',numfiles,'files, PR',sum(x[3].startswith('#')for x in rows),'errata',sum(not x[3].startswith('#')for x in rows),'SHA-256',sha256(out[root]).hexdigest())
 print('Compared',len(H),'hunks,',len(erl),'errata,',len(draft),'draft and',len(prior),'historical register rows,',len(hist),'history leads')
 return out
def run(action):
 if action=='--inspect':inspect();return
 assert action in ('--build','--verify')
 out=build()
 for p,b in out.items():
  if action=='--build':p.write_bytes(b)
  assert p.read_bytes()==b,p.name
 root=read(P/X.name)
 for n,x in enumerate(read(O/'CARRIED_EDITS.tsv'),1):
  y=root[n-1];f=x['file'];e=x['en_lines'];p=x['ac_lines']
  assert int(x['register_row'])==n and y['file_and_line']==f+':'+p
  assert y['english_a699128f']==loc(E,f,e) and y['edition_rendering']==loc(P,f,p)
  assert h(y['english_a699128f'])==x['english_sha256']and h(y['edition_rendering'])==x['classical_arabic_sha256']
  assert y['proposal']==x['proposal']==prop(x['review_key'])
 assert len(root)==n
 print('All four fields and hashes verified for',n,'distinct passages.')
if __name__=='__main__':run(sys.argv[1]if len(sys.argv)>1 else '--inspect')
