# SPDX-License-Identifier: MIT
"""Build and independently compare the four-field Persian release register. Use --inspect for in-progress review, --build to write, --verify for read-only validation."""
from fa_proposals_audit import *
from io import StringIO
from functools import lru_cache
from fa_proposals_view import summary
def tsv(fields,rows):
 s=StringIO(newline='');w=csv.writer(s,delimiter='\t',lineterminator='\n');w.writerow(fields.split());w.writerows(rows);return s.getvalue().encode()
def balanced(s):
 t='\n'.join(re.split(r'(?<!\\)%',x)[0]for x in s.splitlines())
 if not t.strip():t=s
 t=re.sub(r'\\[{}$%]', '',t)
 return t.count('$')%2==0 and t.count('{')==t.count('}') and t.count(r'\[')==t.count(r'\]')
def expand(p,f,z,maxextra=6):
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
    x=source(k);f=x['file']
    assert (ee=='-')==(ff=='-')
    if ee=='-':yield (k,f,ee,ff,'','',why,True,'');continue
    en,be=expand(E,f,ee);fa,bp=expand(P,f,ff)
    a,b=loc(E,f,en),loc(P,f,fa)
    assert a.strip()and b.strip()
    yield (k,f,en,fa,a,b,why,be and bp,(''if be else 'E')+(''if bp else 'F'))
   except Exception as ex:print('ERROR',p.name,lineno,line,repr(ex));raise
def inspect():
 rr=list(reviews()); covered=set();dups={};bads=defaultdict(list);tags=defaultdict(list)
 for k,f,en,fa,a,b,why,ok,m in rr:
  covered.add(k);tags[k.split('-')[0]if '-'in k else 'E'].append(k)
  if en=='-':continue
  if (f,en,fa) in dups:print('Dupe',dups[f,en,fa],k,en,fa)
  dups[f,en,fa]=k
  if not ok:bads[k[:3]if '-'in k else 'E'].append(k+' '+m)
  if '-'in k and interval(H[k]['affected'],en)>12:print('Far',k,en,H[k]['affected'])
  if '-'in k and interval(H[k]['fa'],fa)>8:print('Far FA',k,fa,H[k]['fa'])
 for x in sorted(tags):print(x,len(set(tags[x])),len(tags[x]),'imbalanced',' '.join(bads[x]))
 needed=[k for k in H if k not in covered]
 print('Missing PR',dict(Counter(k[:3]for k in needed)))
 print('Other errata',','.join(str(i)for i,r in enumerate(er,1)if not r['in_open_pr'].startswith('yes') and f'E{i}'not in covered))
 print('CARRIED so far',len(dups))
def targets():
 seen={}
 for line in (O/'Draft_targets.txt').read_text().splitlines():
  start,*targets=line.split()
  for i,x in enumerate(targets,int(start)):
   assert i not in seen
   base=x[:3]
   keys=[base+'-'+z if z.isdigit()else z for z in x.split(',')if z!='-']
   assert all(source(k)['file']==draft[i-1]['file_and_line'].split(':')[0]for k in keys),(i,x)
   seen[i]=keys
 assert sorted(seen)==list(range(1,224))
 return seen
notes={
 2:'The singular denumerable-set phrase at line 19 already matches. The separately quoted finite-group condition occurs at line 72.',
 27:'The enumerate wrapper is present in accepted lines 24–31. Strengthened freshness is a different edit in this file.',
 28:'The quantifier deduction formula already closes the implication at English line 44.',
 29:'English lines 106–107 already close the last implication of derivfacts:a.',
 37:'The three occurrences of the matrix in the soundness proof already carry the formula marker.',
 40:'The English grammatical correction translates normally. The additional logical clauses are absent.',
 41:'The married-to example already has the nested quantifiers and closing parenthesis at lines 38–39.',
 42:'The atomic predicate command and its two arguments are already present at English line 19.',
 44:'The argument after the replaced term already has a single separator in English lines 45–46.',
 47:'The historical Persian excerpt at line 17 reproduces the accepted derivation example. The proposal concerns the assignment at lines 40–43.',
 49:'English line 126 already closes both quantified implications in the definition of a function.',
 60:'The three separate signed formulas already occur in English line 439. The independent proposal on repeated rule use at line 42 is absent.',
 78:'The historical rendering quotes the satisfaction equivalence. The cited erratum concerns the map definition at lines 19–20.',
 112:'The arithmetic displays already have balanced parentheses in the accepted text.',
 147:'The final citation already names the Cantor corollary. The earlier substitution and finite-base proof were local additions removed by fa-power and fa-power-end.',
 154:'The tangent expression at English line 49 already has both closing parentheses.',
 199:'The alternate non-enumerability footnote already uses the set-theory target at English line 51.',
 215:'The original doubler is cited at English line 190 and Persian line 183. The proposal about a machine without an output is absent.',
 234:'fa-enum restores the unrestricted description clause.',
 318:'fa-splits restores the initial segment argument without an added split condition.',
 323:'The qualified reference names the same local sequent proposition as the accepted text.',
 332:'The parenthesis at English line 55 is balanced. Redundant grouping preserves its scope.',
 394:'fa-ctx and fa-fresh restore the stated context and typing clauses.',
 395:'fa-unique removes a local qualification of the uniqueness statement.',
 396:'fa-environment restores the original assertion about the shared context.',
 397:'fa-closed restores the closed-term consequence and definition.',
 412:'All four instances use the indexed variable of the accepted statement.',
 418:'fa-domain and fa-intersection restore the original image discussion and end of the footnote.'}
def links(i,decisions):
 x=er[i-1]
 own='E'+str(i)
 direct=[own]if own in decisions else []
 add={219:['474-63','474-64'],651:['477-42'],871:['482-29'],879:['482-37'],1128:['479-25'],971:['E970'],161:['E162'],970:['482-43','482-44'],1044:['482-88'],162:['473-23'],73:['481-07'],67:['475-42'],94:['474-07'],645:['477-39'],1046:['482-90']}
 if i in add:return direct+add[i]
 if direct:return direct
 assert x['in_open_pr'].startswith('yes'),i
 q=re.search(r'#(\d+) L(\d+)',x['in_open_pr'])
 keys=[k for k in byfile[x['file']] if k.startswith(q[1]+'-')]
 close=min(interval(H[k]['affected'],q[2])for k in keys)
 return [k for k in keys if interval(H[k]['affected'],q[2])==close]
def build():
 from fa_proposals_history import get
 rr=list(reviews());out={};rows=[];ap=[];dec=[];ords=defaultdict(list);why=defaultdict(list);byloc=defaultdict(list)
 assert all(x[7] for x in rr)
 assert {x[0]for x in rr if x[0]in H}==set(H)
 assert {i for i,x in enumerate(er,1)if not x['in_open_pr'].startswith('yes')}<={int(x[0][1:])for x in rr if x[0][0]=='E'}
 assert len(set(x[6]for x in rr if x[2]!='-'))==sum(x[2]!='-'for x in rr)
 for k,f,en,fa,a,b,w,okay,m in sorted(rr,key=lambda z:(z[1],first(z[3])or 999999,first(z[2]),z[0])):
  why[k].append(w)
  if en!='-':
   assert (a,b)==(loc(E,f,en),loc(P,f,fa))
   assert prop(k)and a.strip() and b.strip()
   rows.append((f+':'+fa,a,b,prop(k)))
   n=len(rows);ords[k].append(n);byloc[f].append((n,k,en,fa,w))
   ap.append((n,k,f,en,fa,prop(k),h(a),h(b),w))
   dec.append((k,f,en,fa,n,h(a),h(b),w))
  else:
   z=source(k);x=z['en'];y=z['fa']
   dec.append((k,f,x,y,'',h(loc(E,f,x)),h(loc(P,f,y)),w))
 assert len(set(rows))==len(rows)
 assert len(set((r[2],r[3],r[4])for r in ap))==len(ap)
 root=P/X.name
 out[root]=tsv('file_and_line english_a699128f edition_rendering proposal',rows)
 out[O/'CARRIED_EDITS.tsv']=tsv('register_row review_key file en_lines fa_lines proposal english_sha256 persian_sha256 reason',ap)
 out[O/'PROPOSAL_DECISIONS.tsv']=tsv('review_key file en_passage_or_window fa_passage_or_window register_row english_sha256 persian_sha256 comparison',dec)
 def listing(keys):
  return ' '.join(str(n)for n in sorted({n for k in keys for n in ords[k]}))
 def reasoning(keys):
  return ' '.join(dict.fromkeys(w for k in keys for w in why[k]))
 erl=[];ix={}
 for i,x in enumerate(er,1):
  keys=links(i,why);ix[i]=keys
  assert keys and all(k in why and source(k)['file']==x['file']for k in keys),(i,keys,x['file'])
  erl.append((i,x['source_ids'],x['file'],x['en'],x['fa'],x['in_open_pr'],' '.join(keys),listing(keys),reasoning(keys)))
 out[O/'ERRATA_REVIEW.tsv']=tsv('erratum_row source_ids file en_lines fa_search_window supplied_pr_index compared_keys register_rows_at_those_keys findings_at_compared_keys',erl)
 dl=[];pl=[]
 assert prior[:len(draft)]==draft
 for i,keys in targets().items():
  x=draft[i-1];f=x['file_and_line'].split(':')[0]
  assert (keys and listing(keys)) or i in notes,(i,keys)
  w=(notes.get(i,'')+' '+reasoning(keys)).strip()
  dl.append((i,f,x['proposal'],h(x['english_a699128f']),h(x['edition_rendering']),' '.join(keys),listing(keys),w))
  pl.append((i,f,'draft '+str(i),' '.join(keys),listing(keys),w))
 hist=[];old={}
 repairs=defaultdict(list)
 for r in read('run/REPAIR.tsv'):
  if r['edition']=='fa':repairs[r['file']].append(r)
 for j,r,f,en,fa,c,t,d in get():
  matched=[a for a in repairs[f]if abs(first(a['passage'])-first(en))<=3 or abs(first(a['line_at_edit'])-first(fa))<=3 or re.fullmatch('fa-hist-'+str(j)+'[a-z]?',a['id'])]
  tags=[x[0] for x in t];nearest=list(dict.fromkeys(tags+(c if d<=3 else [])))
  keys=list(dict.fromkeys(y for k in nearest for y in (ix[int(k[1:])]if k[0]=='E'else [k])))
  hist.append((j,r['unit'],r['new finding id'],f,en,fa,h(loc(E,f,en)),h(loc(P,f,fa)),h(r['correction']),' '.join(keys),listing(keys),' '.join(v['id'] for v in matched)))
  old[f,flat(r['correction'])]=(j,keys,matched)
 assert len(hist)==837
 out[O/'HISTORY_FILTER.tsv']=tsv('historical_row unit historical_id file en_lines fa_search_window english_sha256 persian_window_sha256 historical_correction_sha256 nearby_review_keys register_rows_at_those_keys nearby_repairs',hist)
 for i,x in enumerate(prior[223:],224):
  f=x['file_and_line'].split(':')[0];p=x['proposal'];keys=[];basis=''
  if i in notes:basis='historical only';w=notes[i]
  elif p.startswith('ERRATA'):
   j,=[z for z in err[f]if any(s in p for s in er[z-1]['source_ids'].split(', '))]
   keys=ix[j];basis='erratum '+str(j);w=reasoning(keys)
  else:
   assert p.startswith('#'),i
   lead=old.get((f,flat(x['edition_rendering'])))
   if lead:
    j,keys,near=lead;basis='historical row '+str(j)
    w=' '.join([v['reason']for v in near]+[reasoning(keys)]).strip()
    if not w:w='The historical suggestion has no matching open edit at the cited passage. '+f.split('/')[-1]+' line '+hist[j-1][4]+'.'
   else:
    keys=[k for k in byfile[f]if k.startswith(p[1:]+'-')]
    basis='same-file comparison';w=reasoning(keys)
  assert w,(i,p)
  pl.append((i,f,basis,' '.join(keys),listing(keys),w))
 out[O/'DRAFT_REVIEW.tsv']=tsv('draft_row file historical_attribution historical_english_sha256 historical_rendering_sha256 checked_keys register_rows_at_those_keys comparison',dl)
 out[O/'PRIOR_REVIEW.tsv']=tsv('prior_row file basis compared_keys register_rows_at_those_keys findings_in_scope',pl)
 print('Persian register',len(rows),'rows in',len(byloc),'files, PR',sum(x[3].startswith('#')for x in rows),'errata',sum(not x[3].startswith('#')for x in rows),'SHA-256',sha256(out[root]).hexdigest())
 print('Compared',len(H),'hunks,',len(erl),'errata,',len(dl),'draft and',len(pl),'historical register rows,',len(hist),'history leads')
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
  y=root[n-1];f=x['file'];e=x['en_lines'];p=x['fa_lines']
  assert int(x['register_row'])==n and y['file_and_line']==f+':'+p
  assert y['english_a699128f']==loc(E,f,e) and y['edition_rendering']==loc(P,f,p)
  assert h(y['english_a699128f'])==x['english_sha256']and h(y['edition_rendering'])==x['persian_sha256']
  assert y['proposal']==x['proposal']==prop(x['review_key'])
 assert len(root)==n
 print('All four fields and hashes verified for',n,'distinct passages.')
if __name__=='__main__':run(sys.argv[1]if len(sys.argv)>1 else '--inspect')
