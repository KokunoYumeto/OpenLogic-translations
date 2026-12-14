# SPDX-License-Identifier: MIT
"""Check ordering of Persian sequent halves, deduction premises and linked implications.

Use order_evidence.py for selected units or reader_order.py for full readers.
For each PDF compare the physical left edges of glyphs in the PDF paint stream.
The check visits every double implication arrow and retains a separate row for
each of five natural deduction patterns including displays unaffected by the
table fix. Arrows at the end of an inline mathematical expression can legitimately
be followed by Persian text or punctuation further left. These transitions are
classified separately. This check complements the visual page review.
"""
from pathlib import Path
import argparse,collections,csv,fitz,hashlib,json,re
ROOT=Path('run')
CURRENT=ROOT/'releases/fa/builds'
OUT=ROOT/'records/fa/structure/proof_order'
TARGETS=('complete','debug')
PATTERNS=[
 ('conjunction-introduction',r'ϕψ∧Introϕ∧ψ',(0,1)),
 ('implication-elimination',r'ϕ→ψϕ→Elimψ',(0,3)),
 ('negation-elimination',r'¬ϕϕ¬Elim⊥',(0,2)),
 ('disjunction-elimination',r'ϕ∨ψ\[ϕ\][xn]χ\[ψ\][yn]χ',(0,7,12)),
 ('existential-elimination',r'∃xϕ\(x\)[\[\]]ϕ\(a\)[\[\]][xn]χ',(0,13))]
PAIRS=['12','23','34','45','51','12','21']
def sha(p):
 with p.open('rb') as fp:return hashlib.file_digest(fp,'sha256').hexdigest()
def table(p,header,rows):
 with p.open('w',newline='')as f:
  w=csv.writer(f,delimiter='\t',lineterminator='\n')
  w.writerow(header.split())
  w.writerows(rows)
def destination(links,v):
 _,x,y,_=v
 hits=[a for a in links if a['from'].contains((x+1,y-1)) and a.get('page',-1)>=0]
 if len(hits)!=1:return 'unresolved'
 q=hits[0]
 return str(q['page']+1)+'/'+str(q.get('nameddest',q.get('to','missing')))
def trace(page):
 return [(chr(c[0]),*c[2],r['font']) for r in page.get_texttrace()for c in r['chars']]
def list_positions(j,chars,s):
 # Only two enumerate items begin immediately with a proof in the source.
 # Require the item number on the Persian list side, clear of both rule labels.
 for m in re.finditer(r'↔[LR]',s):
  k=m.start();letter=m[0][-1]
  code='1' if letter=='L' else '2'
  _,x,y,_=chars[k+1]
  near=[u for a,u,v,n in chars if a==code and abs(v-y)<4 and 'Scheherazade' in n]
  if not near:continue
  label=max(near)
  yield [j,letter,code,round(x,3),round(y,3),round(label,3),round(label-x,3),
         'pass' if label>515 and label-x>12 else 'finding']
def scan(doc):
 arrows=[];premises=[];linked=[];pages=[];items=[]
 for j,page in enumerate(doc,1):
  chars=trace(page);s=''.join(c[0]for c in chars)
  links=None
  ac=pc=lc=bad=0
  for m in re.finditer('⇒',s):
   k=m.start();_,x,y,font=chars[k]
   b,u,v,name=chars[k+1]if k+1<len(chars)else ('',x,y,'')
   phrase=s[k-3:k+4]if k>=3 else ''
   short=re.fullmatch(r'[)(]([0-9])[)(]⇒[)(]([0-9])[)(]',phrase)
   if short and 'Scheherazade' not in chars[k-2][3]:
    # Two literal inline implications in fixed-point-thm.tex lack link annotations.
    kind='literal-implication'
    pos=[v[1] for v in chars[k-3:k+4]]
    verdict='pass' if pos==sorted(set(pos)) and phrase==f'({short[1]})⇒({short[2]})' else 'finding'
   elif short:
    if links is None:links=page.get_links()
    aa,bb=short.groups()
    pos=[c[1]for c in chars[k-3:k+4]]
    names=[destination(links,chars[q]) for q in (k-2,k+2)]
    verdict='pass' if pos==sorted(set(pos)) and phrase==f'({aa})⇒({bb})' and 'unresolved' not in names and names[0]!=names[1] else 'finding'
    linked.append([j,round(y,3),aa+bb,','.join(f'{x:.3f}'for x in pos),*names,verdict])
    kind='linked'
    lc+=1
   elif not b or abs(y-v)>=0.5:kind='end-or-other-baseline';verdict='separate'
   elif 'Scheherazade' in name:kind='text-transition';verdict='separate'
   else:
    kind='mathematical'
    verdict='pass' if u>x else 'finding'
   bad+=verdict=='finding'
   ac+=1
   arrows.append([j,ac,round(x,3),round(y,3),f'U+{ord(b):04X}' if b else '',name,round(u,3),round(v,3),kind,verdict])
  for label,pattern,indices in PATTERNS:
   for m in re.finditer(pattern,s):
    pos=[chars[m.start()+k] for k in indices]
    xs=[p[1] for p in pos]
    ys=[p[2] for p in pos]
    order=xs==sorted(set(xs)) and max(ys)-min(ys)<0.5
    if label=='existential-elimination':
     q=chars[m.start()+6:m.start()+13]
     order=order and q[0][0]=='[' and q[5][0]==']' and q[0][1]<q[1][1]<q[5][1]<q[6][1]
    premises.append([j,label,','.join(f'{x:.3f}'for x in xs),','.join(f'{y:.3f}'for y in ys),'pass' if order else 'finding'])
    bad+=not order;pc+=1
  checks=list(list_positions(j,chars,s))
  bad+=sum(r[-1]=='finding'for r in checks)
  items.extend(checks)
  pages.append([j,len(chars),ac,lc,pc,bad,'finding' if bad else 'pass'])
 return {'ARROWS':arrows,'PREMISES':premises,'LINKED':linked,'PAGES':pages,'ITEMS':items}
COLUMNS={
 'ARROWS':'page index x_pt y_pt next_codepoint next_font next_x_pt next_y_pt kind verdict',
 'PREMISES':'page rule premise_origins_x_pt premise_baselines_y_pt verdict',
 'LINKED':'page y_pt pair glyphs_x_pt first_destination second_destination verdict',
 'ITEMS':'page rule item rule_letter_x_pt baseline_pt numeral_x_pt origin_delta_pt verdict',
 'PAGES':'page glyphs arrows linked premises findings verdict'}
def stats(report):
 arrows=report['ARROWS'];prems=report['PREMISES'];links=report['LINKED']
 counts=collections.Counter(row[-2] for row in arrows)
 return dict(pages=len(report['PAGES']),arrows=len(arrows),categories=dict(sorted(counts.items())),
  sequent_reversals=sum(r[-2:] == ['mathematical','finding'] for r in arrows),
  rule_groups=len(prems),reversed_rules=sum(r[-1]=='finding' for r in prems),
  linked_pairs=len(links),reversed_pairs=sum(r[-1]=='finding' for r in links),
  numbered_rules=len(report['ITEMS']),misplaced_numbers=sum(r[-1]=='finding' for r in report['ITEMS']),
  flagged_pages=[r[0]for r in report['PAGES'] if r[-1]=='finding'])
def analyze(pdf,prefix):
 with fitz.open(pdf)as doc:r=scan(doc)
 h=sha(pdf)
 for key,rows in r.items():table(prefix.with_name(prefix.name+'_'+key+'.tsv'),COLUMNS[key],rows)
 return dict(sha256=h,**stats(r)),r
