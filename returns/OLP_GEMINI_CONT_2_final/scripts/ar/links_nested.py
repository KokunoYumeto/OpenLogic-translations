# SPDX-License-Identifier: MIT
"""Audit nested debug TOC color scopes and produce paired visual records.
Usage: python -B links_nested.py NATIVE.pdf OUTPUT_DIR
"""
import sys,csv,json
from PIL import Image,ImageDraw
from links_geometry import *
def inject(doc,page,change):
 p=doc[page];x=p.get_contents()[0];s=p.read_contents()
 tokens=list(colorops.finditer(s))
 i=next(i for i,t in enumerate(tokens) if i and t[0]==TERM_OP and tokens[i-1][0]==RED_OP)
 if change=='missing_pop':
  a=tokens[i+1]
  bad=s[:a.start()]+b'0 g 0 G'+s[a.end():]
 elif change=='missing_push':
  a=tokens[i-1]
  bad=s[:a.start()]+b'0 g 0 G'+s[a.end():]
 elif change=='outside_heading':
  a=tokens[i]
  bad=s[:a.end()]+b'\nq 1 0 0 1 -300 0 cm'+s[a.end():tokens[i+1].start()]+b'Q\n'+s[tokens[i+1].start():]
 elif change=='foreign_black':
  a=tokens[i];end=tokens[i+1].start()
  start=tokens[i-1].start()
  bad=s[:start]+b'0 g 0 G'+s[a.end():end]+s[start:]
 else:raise ValueError(change)
 doc.update_stream(x,bad)
 try:_,issues,_=page_plan(doc[page])
 except AssertionError as e:return dict(mode=change,result='rejected',reason=str(e)[:150] or 'failed scope membership or unique containment assertion')
 assert issues,('negative test unexpectedly accepted',change)
 return dict(mode=change,result='rejected',reason=sorted(set(z[1]for z in issues)))
def review(src,folder):
 folder.mkdir(parents=True,exist_ok=True)
 data=src.read_bytes();body=dig(data)
 blocks=[];records=[];pages=[];count=collections.Counter()
 with F.open(stream=data,filetype='pdf') as doc:
  for p in doc:
   s=p.read_contents()
   if TERM_OP not in s or RED_OP not in s:continue
   stack=[q[0] for q in colorops.finditer(s)]
   if not any(a==RED_OP and b==TERM_OP for a,b in zip(stack,stack[1:])):continue
   groups,issues,stats=page_plan(p)
   assert not issues,issues
   pages.append(p.number+1);count.update(stats)
   for g in groups:
    if not g.get('nested_terms'):continue
    x=g['xref']
    clip=inflate(g['old'],5)
    pix=p.get_pixmap(matrix=F.Matrix(3.2,3.2),clip=F.Rect(clip),alpha=False)
    base=Image.frombytes('RGB',(pix.width,pix.height),pix.samples)
    composite=Image.new('RGB',(base.width,2*base.height+30),'#f4f6f8')
    top=ImageDraw.Draw(composite)
    top.text((6,5),f"Page {p.number+1}    Link {x}    {g['nested_terms'][0]['destination']}",fill='#1d3350')
    composite.paste(base,(0,23))
    draw=ImageDraw.Draw(base)
    for rect,_ in g['pieces']:
     draw.rectangle([round(c*3.2)-[pix.x,pix.y][i%2] for i,c in enumerate(rect)],outline='#205eca',width=1)
    composite.paste(base,(0,base.height+25))
    blocks.append(composite)
    records.append([p.number+1,x,g['nested_terms'][0]['destination'],len(g['nested_terms']),
       sum(len(e['ordinals']) for e in g['nested_terms']),len(g['pieces']),dig(composite.tobytes())])
 assert src.read_bytes()==data
 assert sum(x[3]for x in records)==count['nested_terms'] and sum(x[4]for x in records)==count['nested_term_glyphs']
 if blocks:
  w=max(b.width for b in blocks)+8;h=max(b.height for b in blocks)+8
  sheet=Image.new('RGB',(2*w,((len(blocks)+1)//2)*h),'#fafafa')
  for j,im in enumerate(blocks):sheet.paste(im,(j%2*w,j//2*h))
  sheet.save(folder/'NESTED.png')
 with (folder/'NESTED.tsv').open('w')as f:
  wr=csv.writer(f,delimiter='\t',lineterminator='\n')
  wr.writerow(['page','xref','action','terms','glyphs','rectangles','panel_rgb_sha256'])
  wr.writerows(records)
 failures=[]
 if pages:
  for change in ['missing_pop','missing_push','outside_heading','foreign_black']:
   with F.open(stream=data,filetype='pdf') as doc:failures.append(inject(doc,pages[0]-1,change))
 summary=dict(source_sha256=body,pages=pages,nested_section_links=len(blocks),status='pass',counts=count,
  controls=failures,upper='unaltered native pixels',lower='blue rectangles drawn at the proposed annotation edges')
 if blocks:summary['sheet_sha256']=dig((folder/'NESTED.png').read_bytes())
 (folder/'NESTED.json').write_text(json.dumps(summary,indent=2)+'\n')
 print(summary)
if __name__=='__main__':
 if len(sys.argv)!=3:raise SystemExit(__doc__)
 review(Path(sys.argv[1]),Path(sys.argv[2]))
