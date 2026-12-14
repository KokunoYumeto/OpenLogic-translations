# SPDX-License-Identifier: MIT
"""Locate the five prooftrees merge warnings on each Persian reader and extract the branches."""
from reader_common import *
FOL='content/first-order-logic/tableaux/proving-things-quant.tex'
K='content/normal-modal-logic/tableaux/proofs-in-K.tex'
# Row, end of TeX group, source justifications and printed antecedent numbers.
MATCHES=[(6,282,FOL,273,276,5,5),(6,316,FOL,297,306,5,5),(7,316,FOL,299,308,1,4),
         (8,48,K,35,39,4,5),(8,84,K,71,75,4,5)]
PAGES={'complete':[(226,668),(227,156),(227,169),(536,518),(536,691)],
       'debug':[(214,426),(214,561),(214,573),(506,232),(506,399)]}
DEST=R/'structure'/'justifications'
def rule(src):
 m=re.fullmatch(r'\\TRule\{\\(True|False)\}\{\\(Box|Diamond|lforall|lexists)\}\[(\d+)\]',src)
 assert m
 symbol={'lforall':'forall','lexists':'exists','Box':'Box','Diamond':'Diamond'}[m[2]]
 return r'\('+chr(92)+symbol+r'\mathbb{'+m[1][0]+r'}\,'+m[3]+r'\)'
def run(draft):
 dest=Path('fa_temp/justifications') if draft else DEST
 dest.mkdir(parents=True,exist_ok=True)
 if not draft:
  views={r['crop']:r['crop_sha256']for r in read(DEST/'VIEWS.tsv') if r['verdict']=='clear' and r['observation']}
  assert len(views)==10
 rows=[]
 for t in BOOKS:
  p,b,d=paths(t)
  pdf=d/p.name
  a=load(d/'NATIVE.json'if draft else d/'GATES.json')
  log=d/p.with_suffix('.log').name
  if not draft:assert a['automatic_gate'] and sha(pdf)==a['pdf_sha256']
  assert sha(log)==a['saved_log_sha256']
  bindings={r['project_path_or_font']:r['sha256']for r in read(R/'toolchain'/f'INPUT_BINDING_{t}.tsv') if r['scope']=='locale'}
  w=[]
  for ln,line in enumerate(log.read_text().splitlines(),1):
   for src in re.findall(r'\(\./(content/[^() ]*?\.tex)\b',line):active=src
   if 'Package prooftrees Warning:' in line:
    m=re.match(r'Package prooftrees Warning: Merging conflicting justifications for line (\d+)! .* on input line (\d+)\.$',line)
    assert m
    w.append((int(m[1]),int(m[2]),active,ln))
  assert len(w)==5
  with fitz.open(pdf)as doc:
   for i,((n,end,src,ln),(row,h,f,x,y,left,right),(npage,top))in enumerate(zip(w,MATCHES,PAGES[t],strict=True),1):
    assert (n,end,src)==(row,h,f)
    source=Path('work/locale/fa')/src
    assert sha(source)==bindings[src]
    lines=source.read_text().splitlines()
    refs=[]
    for k,e in [(x,left),(y,right)]:
     key=re.search(r'just\s*=\s*\{(\\TRule\{\\\w+\}\{\\\w+\}\[(\d+)\])\}',lines[k-1])
     assert key and int(key[2])==e
     refs.append(key[1])
    page=doc[npage-1]
    words=sorted((x0,s)for x0,y0,_,_,s,*_ in page.get_text('words')
                if abs(y0-top)<2.6 and 375<x0<436 and re.fullmatch(r'[1-9];?',s))
    assert [q[1]for q in words]==[str(left)+';',str(right)],words
    box=fitz.Rect(155,top-50,460,top+29)
    pic=dest/f'{t}-{i}.png'
    page.get_pixmap(matrix=fitz.Matrix(3,3),clip=box,alpha=False).save(pic)
    if not draft:assert sha(pic)==views[pic.name]
    rows.append([t,sha(pdf),npage,ln,sha(log),src,sha(source),end,n,x,refs[0],rule(refs[0]),y,refs[1],rule(refs[1]),
                 round(words[0][0],3),round(words[1][0],3),top,pic.name,sha(pic)])
 dump(dest/'WARNINGS.tsv','target pdf_sha256 page engine_log_line saved_log_sha256 path input_sha256 group_end proof_row left_source_line left_source_code left_rule right_source_line right_source_code right_rule left_reference_x right_reference_x row_y crop crop_sha256',rows)
 print(len(rows),'merged justification rows located')
if __name__=='__main__':run('--draft'in sys.argv)
