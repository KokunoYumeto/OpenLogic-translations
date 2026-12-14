# SPDX-License-Identifier: MIT
"""Cross-index all November Pashto checks. The original lexical test is an aid to location, never a verdict."""
import sync_map
sync_map.resolved=True
from sync_errata import *
from sync_manual import manual,u
import math
pre=OUT.parent
proposals={t['hunk']:t for t in read(pre/'proposals/OPEN_PR_HUNKS_ps.tsv')}
accepted={'A'+t['id']:t for t in read(pre/'hunks/CUMULATIVE.tsv')}
assert len(proposals)==921 and len(accepted)==540
byfile=collections.defaultdict(list)
def span(s):
 a=list(map(int,re.findall(r'\d+',s)))
 return (a[0],a[-1]) if a else (0,0)
def brief(t,n=86):
 s=' '.join(t.split())
 return s if len(s)<=n else s[:n-1].rstrip()+'…'
def tok(s):
 skip=set('not and one any with first this from they that same already actual into are all there but both now where then only these for the wording pashto english case arabic native add text proof accepted under has hand this other contains above added which gives instead make formula clause when corrected here over use gives some occurred target change'.split())
 return {w[:-1] if w.endswith('s') and len(w)>4 else w for w in re.findall(r'[\w]{2,}',s.lower()) if w not in skip}
def pack(s):return re.sub(r'\s+','',s)
def locale(s):return re.sub(r'[^\u0600-\u06ff]+',' ',s)
def prep():
 for f in set(t['path'] for t in rows):
  for a,b,k,left,right in A[f]+P[f]:
   v=accepted[k] if k.startswith('A') else proposals[k]
   assert v['file']==f
   x,y=span(v.get('English_lines') or v.get('english_lines'))
   if not (1<=x<=y):continue
   reason=v['reason']
   source=' '.join(readfile(EN/f).splitlines()[x-1:y])
   byfile[f].append((x,y,k,reason,tok(' '.join((left,right,reason,source))),pack(source),pack(left),pack(right)))
 for n,z in enumerate(extra,1):
  f=z['file_and_line'].split(':')[0]
  if n in nonpr:
   x,y,reason=nonpr[n]
   byfile[f].append((x,y,'N'+str(n),reason,tok(z['english_a699128f']+' '+reason),pack(z['english_a699128f']),'',''))
  bycarrier[f].append((n,z['edition_rendering'].strip(),z['english_a699128f'],z['proposal']))
bycarrier=collections.defaultdict(list)
prep()
identical={
849:(30,34,'The phrase هله او يوازې هله before the standardness predicate pairs with چې after it to express both directions of the accepted definition.'),
1463:(94,105,'The wording نۀ شو تعريفولے gives the original undefinability claim. The following sentence names تعويض as in the source while the definition itself is headed کمزورے انعکاس.'),
1487:(41,51,'The invitation له لومړي څخه پيلوو is in the indented conjunction commentary. The corrected English apostrophe makes no change in Pashto.'),
1009:(70,76,'The second stopping claim gives its condition only once. Pashto هله او يوازې introduces the single biconditional at that point.'),
290:(26,36,'The announcement language takes the bare denumerability token from the accepted notation. Its formation list proceeds from the conditional to knowledge, without the extra biconditional production.'),
199:(164,173,'The Separation display closes its biconditional and the enclosing quantifiers at the same places as the source. There is no appended universal-closure proviso.'),

382:(157,177,'The name of the three-valued system and the final exercise are also in the English. The proposed replacement conditional matrix is absent. The truth-function item refers back to the Łukasiewicz functions.'),
691:(73,86,'The closing note retains the printed calculus names. In the caption only, tab:mG3i provides a unique local key because the source tab:G3c already names a different table. The two key changes cancel in the text ledger.'),
939:(201,217,'The initial-sequent predicate takes the end sequent, as accepted in the English. The additional node condition was discarded in favor of the printed sequent test.'),
1117:(47,61,'The displayed application retains the accepted argument order. There is no extra instruction requiring binders fresh for all arguments.'),
1549:(116,125,'Display placement changes the line break in the negated satisfaction assertion. Its restricted model, world and negation are the printed ones.'),
1550:(183,190,'The quote fits at the local type size. Its two-line verbatim text matches the accepted example, including the space inside the quoted string.'),
1551:(121,132,'The first quantifier-rule test has the bounded witnesses of the accepted display. The wrap associated with the expanded test has been removed.'),
1552:(143,155,'The derivation test uses the axiom, modus ponens and quantifier alternatives in the source order. Its former wrap was tied to the expanded test.'),
1554:(123,134,'The assumption predicate is again a subtree witness. The wrap in the replaced longer definition is not a new predicate.'),
1555:(290,303,'The discharge argument uses the original subsequence predicates. No separate path relation is inserted to shorten the display.'),
1556:(79,89,'The ninth line cites contraposition. Local line division around its justification does not alter that inference.'),
1557:(43,54,'The membership summary has the existential assertion provable in the named theory. Display and spacing decisions add no further condition to that assertion.'),
1558:(78,90,'The Hilbert construction describes the next curve immediately after the drawing. The local expansion and its four extra assignments are absent.'),
1559:(16,27,'The computation proof uses the accepted normal-form equation. The display promotion attached to the expanded statement has been removed.'),
1560:(115,125,'The classical falsity inference is identified in the note after the cases. Math-mode placement around that rule is purely typographic.'),
1561:(55,65,'The definition still starts from a proof in the same system and its named proof variable. The nonbreaking-space difference changes only where a line may end.'),
1562:(126,134,'The induction hypothesis quantifies over the stated formation sequences. The space preceding the formula-class abbreviation may break in the translation.'),
1563:(47,55,'Separation relativization retains the universal quantifier and both stated properties of the set. The localized display does not change the assertion.')}
from sync_specific import specific
overrides={**u,**manual,**identical,**specific(lambda i:len(readfile(EN/tri[i]['file']).splitlines()))}
# Include a whole repeated proof or comparison table when the distinctive
# fragment also occurs in adjacent, unchanged cases.
windows={67:(241,290),90:(29,60),99:(25,45),238:(102,120),375:(170,192),603:(76,92),
         627:(8,37),661:(12,64),830:(45,68),936:(109,135),951:(247,275),1156:(20,33),1332:(178,256)}
def candidate(i):
 r=rows[i-1];f=r['path'];q=byfile[f];e=r['evidence'].strip()
 locs=[]
 for k in ['new','old']:
  for frag in split(r[k]):
   a=readfile(PS/f)
   if len(frag)>=5 and a.count(frag)==1:
    l=a[:a.index(frag)].count('\n')+1
    x,y=ps2en(f,l),ps2en(f,l+frag.count('\n'))
    locs.append((x,y))
   elif len(frag)>=9 and readfile(EN/f).count(frag)==1:
    a=readfile(EN/f);x=a[:a.index(frag)].count('\n')+1
    locs.append((x,x+frag.count('\n')))
 hits=[(n,p,s) for n,t,p,s in bycarrier[f] if t and (t==e or t in split(r['new']) or (len(t)>30 and t in r['new']))]
 v=tok(e+' '+r['old']+' '+r['new']+' '+' '.join(h[1] for h in hits))
 freq=collections.Counter(w for h in q for w in h[4])
 ranked=[]
 for a,b,k,why,terms,en,removed,added in q:
  feature=sum((1+math.log((1+len(q))/(1+freq[w]))) for w in v & terms)
  loc=min((max(0,a-y,x-b) for x,y in locs),default=99999)
  proximity=178/(1+loc/3) if locs else 0
  metadata=bool(re.search(r'metadata|header|file id|file identifier|\% (section|chapter|part)',(e+' '+r['new'][:20]).lower()))
  bonus=20 if metadata and a<=4 else -18 if not metadata and b<=4 else 0
  for n,t,pr in hits:
   if pr.lstrip('#')==k.split('-')[0]:bonus+=3
   if k=='N'+str(n):bonus+=24
   key=pack(t)
   if len(key)>13 and any((key in piece or len(piece)>14 and piece in key) for piece in [en,removed,added]):bonus+=4
  if k.startswith('A') and tri[i]['triage']=='ACCEPTED_COMMENT':bonus+=20
  if k.startswith('A') and loc==0 and ss(split(r['new']),norm(readfile(W/f)))>.75:bonus+=92
  if k.startswith('A') and r['new'].strip() and pack(r['new']) in en:bonus+=18
  ranked.append((round(feature+proximity+bonus,2),a,b,k,why))
 ranked.sort(reverse=True)
 return ranked,locs,hits
def selected(i):
 r=rows[i-1];f=r['path'];scores,locs,hits=candidate(i)
 if i in overrides:
  x,y,why=overrides[i]
  ref=[k for _,a,b,k,_ in scores if a<=y and b>=x]
  how='direct passage'
 else:
  assert scores,i
  score,x,y,k,why=scores[0];ref=[k]
  how='aligned fragment' if locs else ('carried passage' if hits else 'related change')
  if locs:
   ref+= [t for _,a,b,t,_ in scores[1:] if any(max(a-j,l-b,0)<=1 for l,j in locs)]
   x=min([x]+[l for l,j in locs if max(x-j,l-y,0)<=8]);y=max([y]+[j for l,j in locs if max(x-j,l-y,0)<=8])
  if len(scores)>1 and score-scores[1][0]<1.5 and scores[1][1]>4 and score<20:
   how='group of changes'
   ref+=[t for s,a,b,t,_ in scores[1:] if a>4 and s>=score-1.5]
   ref=list(dict.fromkeys(ref))
  x=max(1,x-2);y=y+2
 if i in windows:
  x,y=windows[i]
  ref=[k for _,a,b,k,_ in scores if a<=y and b>=x]
  how='direct passage'
 y=min(len(readfile(EN/f).splitlines()),y)
 if x>y:x=max(1,y-5)
 return x,y,why,ref,how,hits
def make():
 decisions=[];passages=[];residual=[];unfound=[]
 for i,r in enumerate(rows,1):
  x,y,why,ref,how,hits=selected(i);f=r['path'];t=tri[i]
  d=section(f,x,y);s=norm(readfile(W/f));a,b=[ss(split(r[k]),s) for k in ('old','new')]
  if i>121 and t['triage'] in ('STILL_NEW','UNCLEAR','REVERTED') and b>=.55 and b>a+.10:
   residual.append(i)
   assert t['in_EN'] or i==382,(i,f)
  state='accepted source'
  if i in [691,1549,1550,1556,1557,1560,1561,1562,1563]:state='accepted text with local typesetting'
  if t['triage']=='ACCEPTED_COMMENT':
   assert all(norm(z) in norm(readfile(EN/f)) for z in split(r['new']))
   state='accepted comment'
  if how=='group of changes':unfound.append(i)
  witness=dict(row=i,**{k:d[k] for k in ('file','english_lines','pashto_lines')})
  passages.append(dict(**witness,english=d['english'],pashto=d['pashto']))
  decisions.append(dict(**witness,change_id=r['change_id'],status=r['status'],triage=t['triage'],in_EN=t['in_EN'],final_old=f'{a:.5f}',final_new=f'{b:.5f}',decision=state,anchor=how,related_hunks=' '.join(dict.fromkeys(ref)),related_carried=' '.join(str(k) for k,_,_ in hits),reason=why))
 assert len(decisions)==len(passages)==len(set(r['reason']for r in decisions))==1565
 assert set(manual)=={i for i,t in tri.items() if t['triage']=='UNCLEAR'}
 write(OUT/'PROPAGATION.tsv',decisions)
 write(OUT/'PASSAGES.tsv',passages)
 write(OUT/'UNCLEAR.tsv',[d for d in decisions if d['row'] in manual])
 write(OUT/'RESIDUAL_TEXT.tsv',[d for d in decisions if d['row'] in residual])
 emit_extra()
 print('Pashto',len(decisions),'records,',len(manual),'ambiguous input matches adjudicated,',len(residual),'remaining high replacement scores.')
 print('Related groups',len(unfound),unfound[:30])
if __name__=='__main__':make()
