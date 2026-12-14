# SPDX-License-Identifier: MIT
"""Check ordering of Classical Arabic sequent halves, deduction premises and linked implications.

Use reader_order.py for full readers.
For each PDF compare the physical left edges of glyphs in the PDF paint stream.
The check visits every double implication arrow and retains a separate row for
each of five natural deduction patterns including displays unaffected by the
input corrections. Arrows at the end of an inline mathematical expression can legitimately
be followed by Classical Arabic text or punctuation further left. These transitions are
classified separately. This check complements the visual page review.
"""
from pathlib import Path
import argparse,collections,csv,fitz,hashlib,json,re
ROOT=Path('run')
CURRENT=ROOT/'releases/ar-classical/builds'
OUT=ROOT/'records/ar-classical/structure/proof_order'
TARGETS=('complete','debug')
PATTERNS=[
 ('conjunction-introduction',r'ϕψ∧Introϕ∧ψ',(0,1)),
 ('implication-elimination',r'ϕ←ψϕ←Elimψ',(0,3)),
 ('negation-elimination',r'¬ϕϕ¬Elim⊥',(0,2)),
 ('disjunction-elimination',r'ϕ∨ψ[\[\]]ϕ[\[\]][xn]χ[\[\]]ψ[\[\]][yn]χ',(0,7,12)),
 ('existential-elimination',r'∃xϕ\)x\([\[\]]ϕ\)a\([\[\]][xn]χ',(0,13))]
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
 # For matching only, transliterate the local typed signs and collapse the
 # combined hamza and alef to one atom at the base letter's origin.
 # The CMap's treatment of mirrored text parentheses depends on first
 # occurrence. Recognize actual Scheherazade glyph 13 on the physical
 # right as an opening delimiter and glyph 12 on the left as its close.
 raw=[(('(' if c[1]==13 else ')') if 'Scheherazade'in r['font'] and c[1]in(12,13) and c[0]in(40,41) else chr(c[0]),*c[2],r['font']) for r in page.get_texttrace()for c in r['chars']]
 chars=[]
 aliases=str.maketrans('𞸡𞸢𞸗𞸘𞸀𞸍٠١٢٣٤٥٦٧٨٩','ψχxyan0123456789')
 for i,(c,x,y,f)in enumerate(raw):
  if c=='ا' and i and raw[i-1][0]=='ٔ' and abs(raw[i-1][1]-x)<.3:
   chars.pop()
   c='ϕ'
  chars.append((c.translate(aliases),x,y,f))
 return chars
def list_positions(j,chars,s):
 # Only two enumerate items begin immediately with a proof in the source.
 # Require the item number on the Classical Arabic list side, clear of both rule labels.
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
  for m in re.finditer('⇐',s):
   k=m.start();_,x,y,font=chars[k]
   b,u,v,name=chars[k+1]if k+1<len(chars)else ('',x,y,'')
   phrase=s[k-3:k+4]if k>=3 else ''
   short=re.fullmatch(r'[)(]([0-9])[)(]⇐[)(]([0-9])[)(]',phrase)
   if short and 'Scheherazade' not in chars[k-2][3]:
    # Two literal inline implications in fixed-point-thm.tex lack link annotations.
    kind='literal-implication'
    pos=[v[1] for v in chars[k-3:k+4]]
    verdict='pass' if pos==sorted(set(pos),reverse=True) and phrase==f'){short[1]}(⇐){short[2]}(' else 'finding'
   elif short:
    if links is None:links=page.get_links()
    aa,bb=short.groups()
    pos=[c[1]for c in chars[k-3:k+4]]
    names=[destination(links,chars[q]) for q in (k-2,k+2)]
    verdict='pass' if pos==sorted(set(pos),reverse=True) and phrase==f'({aa})⇐({bb})' and 'unresolved' not in names and names[0]!=names[1] else 'finding'
    linked.append([j,round(y,3),aa+bb,','.join(f'{x:.3f}'for x in pos),*names,verdict])
    kind='linked'
    lc+=1
   elif s[k-1:k+3]=='β⇐==' or s[k-2:k+3]=='βη⇐==':
    # The native parallel beta reduction has two overprinted shaft
    # pieces at the right of the arrowhead in a single extensible atom.
    has_eta=chars[k-1][0]=='η'
    kind='parallel-beta-eta' if has_eta else 'parallel-beta'
    _,z,w,fn=chars[k+2]
    beta=chars[k-2 if has_eta else k-1]
    label=x<beta[1]<z and beta[2]<y and beta[3].startswith('CMMI')
    if has_eta:label=label and x<chars[k-1][1]<beta[1] and abs(chars[k-1][2]-beta[2])<.02
    shaft=(1.25<z-u<1.45 if has_eta else abs(u-z)<.06)
    verdict='pass' if name==fn and name.startswith('CMR') and 8.25<u-x<8.35 and shaft and abs(v-y)+abs(w-y)<.02 and label else 'finding'
   elif not b or abs(y-v)>=0.5:kind='end-or-other-baseline';verdict='separate'
   elif 'Scheherazade' in name:kind='text-transition';verdict='separate'
   else:
    kind='mathematical'
    verdict='pass' if u<x else 'finding'
   bad+=verdict=='finding'
   ac+=1
   arrows.append([j,ac,round(x,3),round(y,3),f'U+{ord(b):04X}' if b else '',name,round(u,3),round(v,3),kind,verdict])
  for label,pattern,indices in PATTERNS:
   for m in re.finditer(pattern,s):
    pos=[chars[m.start()+k] for k in indices]
    xs=[p[1] for p in pos]
    ys=[p[2] for p in pos]
    order=xs==sorted(set(xs),reverse=True) and max(ys)-min(ys)<0.5
    if label=='existential-elimination':
     q=chars[m.start()+6:m.start()+13]
     order=order and (q[0][0]+q[5][0]) in ('][','[]') and q[0][1]>q[1][1]>q[5][1]>q[6][1]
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
