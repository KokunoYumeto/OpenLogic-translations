# SPDX-License-Identifier: MIT
"""Independent geometry check of the split sequent sides in the Pashto tables."""
from pathlib import Path
import re,fitz,csv,hashlib,json,sys
def source():
 result={}
 for p in sorted(Path('trees/en/content').rglob('*.tex')):
  s=p.read_text()
  a=[]
  for m in re.finditer(r'\\(?:Axiom|UnaryInf|BinaryInf|TrinaryInf)\$([^$]*?)\\fCenter([^$]*?)\$',s):
   if s[:m.start()].count('\\begin{tabular}')<=s[:m.start()].count('\\end{tabular}'):continue
   token=re.match(r'\\[a-zA-Z]+|!.|.',m[2].strip())[0] if m[2].strip() else ''
   glyph={'!A':'ϕ','!B':'ψ','!C':'χ','':'','M':'M','N':'N','(':'(','\\Delta':'∆','\\Lambda':'Λ','\\Diamond':'♢','\\Box':'□','\\lnot':'¬','\\lforall':'∀','\\lexists':'∃','\\lfalse':'⊥','\\pair':'⟨','\\proj':'π','\\inj':'ι','\\dcase':'δ','\\lambd':'λ','\\abort':'ε'}[token]
   assert m[1].strip() or p.stem=='more-rules' and len(a)>=18
   a.append((str(p.relative_to('trees/en')),s.count('\n',0,m.start())+1,glyph))
  if a:result[p.stem]=a
 assert sum(map(len,result.values()))==369
 assert len(result['more-rules'])==38
 result['more-rules']=result['more-rules'][:18]
 return result
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def trace(target,root):
 d=root/target
 G=json.loads((d/'GATES.json').read_text())
 pdf=d/G['pdf']
 assert G['automatic_gate'] and G['pdf_sha256']==sha(pdf)
 units=source()
 mapping=[('propositional-rules',101,94,8),('propositional-rules',203,195,8),('more-rules',612,589,1),('rules-G1c',736,704,3),('rules-G3c',737,705,3),('rules-G2c',745,713,3),('rules-N2',782,749,1),('rules-tN2',805,771,2),('rules-tN3',808,774,2),('rules-G1i',886,None,3),('rules-G3i',887,None,3),('rules-LK',888,None,3),('rules-mG3i',889,None,3)]
 assert {e[0]for e in mapping}==set(units)
 with fitz.open(pdf)as doc:
  for name,cp,dp,start in mapping:
   page=dp if target=='debug' else cp
   if page is None:continue
   if page==195:start=10
   gs=[(x,y,chr(c),b[2]) for s in doc[page-1].get_texttrace()for c,idx,(x,y),b in s['chars']if c!=32]
   arrows=[g for g in gs if g[2]=='⇒']
   for i,(src,line,rhs) in enumerate(units[name],start):
    x,y,_,x2=arrows[i-1]
    near=sorted(g for g in gs if abs(y-g[1])<.42 and abs(x-g[0])>.1)
    left=[g for g in near if g[0]<x and x-g[3]<10]
    right=[g for g in near if g[0]>x and g[0]-x2<10]
    got=right[0][2]if right else ''
    if not (left and got.replace('φ','ϕ')==rhs):
     print(page,i,name,line,rhs,got,left[-1:],right[:1])
    yield dict(pdf=pdf.name,pdf_sha256=G['pdf_sha256'],page=page,arrow_index=i,source=src,source_line=line,baseline_pt=round(y,3),preceding_edge_pt=round(left[-1][3],3) if left else '',arrow_left_pt=round(x,3),arrow_right_pt=round(x2,3),following_origin_pt=round(right[0][0],3)if right else '',expected_first_code=f'U+{ord(rhs):04X}' if rhs else 'empty',first_code=f'U+{ord(got):04X}'if got else 'empty',result='pass'if left and got.replace('φ','ϕ')==rhs else 'check')
if __name__=='__main__':
 root=Path(sys.argv[1]if len(sys.argv)>1 else 'run/records/superseded/ps-pairs/builds')
 for t in ['complete','debug']:
  rows=list(trace(t,root))
  print(t,len(rows),sum(r['result']!='pass' for r in rows))
  assert len(rows)==(357 if t=='complete' else 221)
  assert sum(r['expected_first_code']=='empty'for r in rows)==(5 if t=='complete'else 0)
  name='TABLES_'+t+('_old'if 'ps-pairs'in str(root)else '_updated')+'.tsv'
  with (Path('run/records/ps/arrow_input')/name).open('w')as h:
   w=csv.DictWriter(h,fieldnames=list(rows[0]),delimiter='\t',lineterminator='\n')
   w.writeheader()
   w.writerows(rows)
  assert all(r['result']=='pass' and float(r['preceding_edge_pt'])<float(r['arrow_left_pt']) and (not r['following_origin_pt'] or float(r['arrow_right_pt'])<float(r['following_origin_pt'])) for r in rows)
