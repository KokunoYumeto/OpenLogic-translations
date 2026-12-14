# SPDX-License-Identifier: MIT
"""Close the two sides of each arrow against its surrounding glyphs, including Arabic mathematical initials."""
from reader_common import *
import st_fcenter
from collections import Counter
from PIL import Image,ImageDraw,ImageFont
A=R/'structure/arrow_neighbors'
def sides(t):
 assert t in BOOKS
 p,_,b=paths(t)
 p=b/p.name
 h=sha(p)
 assert h==load(b/'GATES.json')['pdf_sha256']
 source=R/f'structure/proof_order/{t}_ARROWS.tsv'
 previous=read(source)
 f=A/t
 f.mkdir(parents=True,exist_ok=True)
 triples=[];candidates=[];counts=Counter()
 with fitz.open(p)as doc:
  for pn,page in enumerate(doc,1):
   trace=st_fcenter.trace(page)
   ix=0
   for i,(symbol,x,y,font)in enumerate(trace):
    if ord(symbol)!=0x21d0:continue
    e=previous[len(triples)]
    ix+=1
    assert int(e['page'])==pn and int(e['index'])==ix and abs(float(e['x_pt'])-x)<=.00051 and abs(float(e['y_pt'])-y)<=.00051
    name=e['kind'];label=name
    k=int(name.startswith('parallel-'))
    counts['arrows']+=1
    if name=='text-transition':
     assert 'Scheherazade' in trace[i+1][3]
     if ord(trace[i+1][0])==0x03d5:label='typed mathematical initial'
     else:label='following text or punctuation'
     counts[label]+=1
    if k:
     assert ''.join(a[0]for a in trace[i+1:i+3])=='==' and e['verdict']=='pass'
    head=[pn,ix,round(x,4),round(y,4),label]
    suspect=[]
    for direction,index in [(-1,i-1-k*int(1+name.endswith('-eta'))),(1,i+1+2*k)]:
     if not 0<=index<len(trace):
      head.extend(['','','','page boundary'])
      counts['page boundary']+=1
      continue
     letter,u,v,g=trace[index]
     nxt=direction==1
     gap=(x-u)*direction
     if abs(y-v)<.5:
      cat='ordered' if gap>0 else 'check row'
      if name=='text-transition' and nxt:
       assert gap>0
       counts['ordered Scheherazade']+=1
     elif gap>0:cat='offset'
     else:cat='check level'
     counts[cat]+=1
     head.extend([f'U+{ord(letter):04X}',round(u,4),round(v,4),cat])
     if cat.startswith('check'):
      suspect.append('next' if nxt else 'previous')
    if suspect:
     n=len(candidates)+1
     clip=fitz.Rect(x-81,y-30,x+97,y+29)&page.rect
     pic=f/f'comparison-{n:03d}.png'
     page.get_pixmap(dpi=144,clip=clip,alpha=False).save(pic)
     candidates.append([n,pn,ix,','.join(suspect),pic.name,sha(pic)])
    triples.append(head)
 assert len(triples)==len(previous) and counts['ordered Scheherazade']==sum(r['kind']=='text-transition' for r in previous)
 dump(f/'BOTH.tsv','page arrow x_pt baseline_pt kind preceding_code preceding_x preceding_y preceding_test following_code following_x following_y following_test',triples)
 dump(f/'CROPS.tsv','index page arrow direction file image_sha256',candidates)
 sheets=[]
 for k in range(0,len(candidates),24):
  chunk=candidates[k:k+24]
  canvas=Image.new('RGB',(366*4,147*((len(chunk)+3)//4)),(216,218,226))
  draw=ImageDraw.Draw(canvas)
  for j,(i,pn,ix,direction,file,_)in enumerate(chunk):
   xx=j%4*366+3;yy=j//4*147+2
   draw.text((xx,yy),f'{i}   p{pn}   arrow {ix}   {direction}',fill=(7,11,22),font=ImageFont.load_default(size=14))
   with Image.open(f/file)as im:canvas.paste(im,(xx,yy+20))
  path=f/f'sheet-{1+len(sheets):02d}.png';canvas.save(path)
  sheets.append([chunk[0][0],chunk[-1][0],path.name,sha(path)])
 dump(f/'SHEETS.tsv','first last file image_sha256',sheets)
 save(f/'SUMMARY.json',dict(target=t,pdf_sha256=h,counts=counts,crops=len(candidates),sheets=len(sheets),original_sha256=sha(source),rows_sha256=sha(f/'BOTH.tsv'),crops_sha256=sha(f/'CROPS.tsv'),sheets_sha256=sha(f/'SHEETS.tsv')))
 print(t,counts,len(candidates))
def raw(t):
 # Confirm the typed mathematical initials before matching substitutions.
 p,_,b=paths(t)
 f=A/t
 h=sha(b/p.name)
 rec=read(f/'BOTH.tsv')
 pairs=[]
 n=0
 with fitz.open(b/p.name)as doc:
  for pn,page in enumerate(doc,1):
   stream=[(c[0],*c[2],r['font'])for r in page.get_texttrace()for c in r['chars']]
   for i,(a,x,y,lastfont)in enumerate(stream):
    if a!=0x21d0:continue
    z=rec[n]
    n+=1
    assert int(z['page'])==pn and abs(float(z['x_pt'])-x)<.0001
    if z['following_code']!='U+03D5':continue
    (first,u,v,style),(second,j,k,other)=stream[i+1:i+3]
    assert first==0x0654 and second==0x0627 and abs(u-j)<.3 and style==other and 'Scheherazade'in style
    assert abs(float(z['following_x'])-j)<.0001
    pairs.append([pn,z['arrow'],round(x,4),round(y,4),'U+0654',round(u,4),'U+0627',round(j,4),round(k,4),style,z['kind'],h])
 assert n==len(rec)
 dump(f/'INITIALS.tsv','page arrow arrow_x arrow_y accent_code accent_x base_code base_x base_y font kind pdf_sha256',pairs)
 print(t,len(pairs),'directly identified alifs with hamza')
def record(t):
 f=A/t
 ob=[s.strip().split(' ',1) for s in sys.stdin if s.strip()]
 index=read(f/'SHEETS.tsv')
 captions=[]
 for (k,why),x in zip(ob,index,strict=True):
  assert k==x['first']+'-'+x['last']and len(why)>30 and sha(f/x['file'])==x['image_sha256']
  captions.append([*x.values(),why,'pass'])
 dump(f/'VISUAL.tsv','first last file image_sha256 observations verdict',captions)
def verify(t):
 f=A/t
 info=load(f/'SUMMARY.json')
 c=info['counts']
 g=load(paths(t)[-1]/'GATES.json')
 h=g['pdf_sha256']
 assert h==info['pdf_sha256']
 rows=read(f/'BOTH.tsv');r=read(R/f'structure/proof_order/{t}_ARROWS.tsv')
 assert info['original_sha256']==sha(R/f'structure/proof_order/{t}_ARROWS.tsv')
 assert c['arrows']==len(rows)==len(r) and info['rows_sha256']==sha(f/'BOTH.tsv')
 assert c['ordered']+c['offset']+c['check level']+c.get('page boundary',0)==2*len(rows)
 boundary=[]
 marked=[]
 for x,y in zip(rows,r,strict=True):
  assert x['page']==y['page'] and x['arrow']==y['index']
  assert abs(float(x['x_pt'])-float(y['x_pt']))<.0006
  if y['kind']=='text-transition':
   assert x['following_test']=='ordered'
   if x['kind']=='typed mathematical initial':assert x['following_code']=='U+03D5'
  for j,q in enumerate(['preceding','following']):
   if x[q+'_test']=='page boundary':
    assert not any(x[q+'_'+s]for s in ('code','x','y'))
    boundary.append((x['page'],x['arrow'],q))
   elif x[q+'_test']=='check level':
    marked.append((x['page'],x['arrow'],['previous','next'][j]))
    assert abs(float(x[q+'_y'])-float(x['baseline_pt']))>=.4998
   else:
    assert x[q+'_test']in('ordered','offset')
    assert (float(x[q+'_x'])-float(x['x_pt']))*(1-2*j)>0
 assert len(marked)==info['crops']==c['check level']
 assert not c.get('check row') and len(boundary)==c.get('page boundary',0)
 if boundary:
  # The final character on this page is the conclusion arrow itself.
  assert t=='debug' and boundary==[('169','17','following')]
  p,_,b=paths(t)
  assert sha(b/p.name)==h
  with fitz.open(b/p.name)as doc:
   chars=st_fcenter.trace(doc[168])
   assert ''.join(a for a,*_ in chars[-9:])=='CutΓ0,Γ1⇐'
   assert sum(a=='⇐'for a,*_ in chars)==17
   assert chars[-2][1]>chars[-1][1] and abs(chars[-1][2]-chars[-6][2])<.001
  unit=Path('work/locale/ar-classical/content/first-order-logic/sequent-calculus/provability-consistency.tex')
  assert unit.read_text().splitlines()[36].strip()==r'\BinaryInf$ {\OLId{greek-variable}{Gamma}}_{\OLMathNumeral{0}},{\OLId{greek-variable}{Gamma}}_{\OLMathNumeral{1}} \fCenter $'
 assert sha(f/'CROPS.tsv')==info['crops_sha256'] and sha(f/'SHEETS.tsv')==info['sheets_sha256']
 clips=read(f/'CROPS.tsv')
 for k,((page,ix,direction),r)in enumerate(zip(marked,clips,strict=True),1):
  assert int(r['index'])==k and (r['page'],r['arrow'],r['direction'])==(page,ix,direction)
  assert sha(f/r['file'])==r['image_sha256']
 n=0;notes=read(f/'VISUAL.tsv')
 for x,y in zip(read(f/'SHEETS.tsv'),notes,strict=True):
  assert int(x['first'])==n+1 and all(y[k]==v for k,v in x.items())
  assert y['verdict']=='pass'and y['observations']and sha(f/x['file'])==x['image_sha256']
  n=int(y['last'])
 assert n==len(marked) and len(notes)==info['sheets']
 rawpairs=read(f/'INITIALS.tsv')
 for a,bx in zip(rawpairs,[z for z in rows if z['following_code']=='U+03D5'],strict=True):
  assert a['page']==bx['page']and a['arrow']==bx['arrow']and a['kind']==bx['kind']
  assert a['accent_code']=='U+0654'and a['base_code']=='U+0627'and a['pdf_sha256']==h
 assert sum(z['kind']=='typed mathematical initial' for z in rawpairs)==c['typed mathematical initial']
 return info,notes,g
def register(t):
 import checks
 info,notes,g=verify(t);c=info['counts']
 path='records/ar-classical/structure/arrow_neighbors/'+t+'/'
 intro='Clarification of c2-ar-classical-arrows-complete. ' if t=='complete' else ''
 why=intro+f"The earlier font-based transition class contains {c['typed mathematical initial']} typed alifs with hamza and {c['following text or punctuation']} text or punctuation starts. Every one lies left of its arrow. The two-neighbor test over {c['arrows']} arrows finds {c['ordered']} ordered adjacent positions on the same baseline and {c['offset']} with a different height. Each of the other {c['check level']} positions changes level and was reopened in context."
 checks.log('neighbors-'+t,'both sides of double arrows',g['pdf'],path+'BOTH.tsv '+info['rows_sha256']+', PDF '+g['pdf_sha256'],why,kind=checks.auto)
 if c.get('page boundary'):
  image=paths(t)[-1]/'view/0169.png'
  checks.log('neighbors-boundary-'+t,'last painted character of a sequent',g['pdf']+' 169, arrow 17',str(image.relative_to('run'))+' '+sha(image)+', first-order-logic/sequent-calculus/provability-consistency.tex line 37, '+path+'BOTH.tsv '+info['rows_sha256'],'One additional side is empty at the physical page boundary. The left-pointing double arrow at the foot of 169 closes the cut conclusion after the two indexed contexts, as in the source. It is the last character painted. The argument continues with prose on 170.')
 tab=A/t/'INITIALS.tsv'
 checks.log('neighbors-initials-'+t,'original Arabic mathematical initials',g['pdf'],path+'INITIALS.tsv '+sha(tab),f"Before the pattern alias is applied, the paint trace contains {len(read(tab))} pairs of hamza and alif after double arrows, including {c['typed mathematical initial']} in the same-line Scheherazade group. The accent and its base have the same face and origins within 0.3 points horizontally.",kind=checks.auto)
 for i,x in enumerate(notes,1):
  checks.log('levels-'+t+'-'+str(i),'arrow level changes',g['pdf']+' details '+x['first']+'–'+x['last'],path+x['file']+' '+x['image_sha256'],x['observations'])
if __name__=='__main__':
 func={'sides':sides,'raw':raw,'record':record,'verify':verify,'register':register}[sys.argv[1]]
 for t in sys.argv[2:]:func(t)
