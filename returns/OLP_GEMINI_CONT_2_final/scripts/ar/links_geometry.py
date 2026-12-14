# SPDX-License-Identifier: MIT
"""Native LuaTeX/hyperref link geometry. Read-only inspection of page paints and annotations.
Coordinates are points from the top left. Resolve hyperref colour scopes at each physical
line with the native action and coordinates. Never classify nearby black text as owned by
an annotation. Record every ambiguous or unsupported mapping for explicit review.
"""
import collections,hashlib,math,re,functools
from pathlib import Path
import pymupdf as F
from pymupdf import mupdf as m
def dig(raw):return hashlib.sha256(raw).hexdigest()
def bounds(b):return b.x0,b.y0,b.x1,b.y1
def inside(a,b):return a[0]<=b[0] and a[1]<=b[1] and a[2]>=b[2] and a[3]>=b[3]
def touch(a,b):return max(a[0],b[0])<=min(a[2],b[2]) and max(a[1],b[1])<=min(a[3],b[3])
def inflate(a,t):return (a[0]-t,a[1]-t,a[2]+t,a[3]+t)
def outward(b):
 # Round away from the glyph. Reserve at least 0.002 pt against PDF decimal / float conversion.
 return tuple((math.floor(k*1000)-2 if j<2 else math.ceil(k*1000)+2)/1000 for j,k in enumerate(b))
def hull(items):
 a,b,c,d=zip(*(x.box for x in items))
 return min(a),min(b),max(c),max(d)
def tone(cs,c,cp):
 return tuple(round(k,3) for k in m.ll_fz_convert_color(cs,c,RGB.m_internal,None,cp)[:3])
RGB=m.fz_device_rgb()
RED=(1,0,0); GREEN=(0,1,0); CYAN=(0,1,1); URIS=((0.2,)*3,(0.5,0,0))
Ink=collections.namedtuple('Ink','ordinal kind color box char basex basey')
class Walker(m.FzPathWalker2):
 def __init__(self):
  super().__init__()
  for k in ('moveto','lineto','curveto','closepath'):getattr(self,'use_virtual_'+k)()
  self.edges=[];self.start=None
 def moveto(self,ctx,x,y):
  self.closepath(ctx);self.start=self.last=(x,y)
 def lineto(self,ctx,x,y):
  self.edges.append((self.last,(x,y)));self.last=(x,y)
 def curveto(self,ctx,x,y,u,v,r,s):
  self.edges.append((self.last,(x,y),(u,v),(r,s)));self.last=(r,s)
 def closepath(self,ctx):
  if self.start is not None and self.start!=self.last:self.lineto(ctx,*self.start)
  self.start=None
def clear(edges,box,*,occupied=False):
 # For every Bezier control polygon touching the test rectangle, bisect its curve
 # using de Casteljau. A disjoint hull permits replacing that arc by its chord
 # while preserving winding about every point of the rectangle.
 if not edges:return False
 a,b,c,d=inflate(box,.00035);winding=0
 x=(a+c)/2;y=(b+d)/2
 stack=[(q,0)for q in edges]
 while stack:
  t,depth=stack.pop()
  xs,ys=zip(*t)
  if max(xs)<a or min(xs)>c or max(ys)<b or min(ys)>d:
   (u,v),(r,s)=t[0],t[-1]
   if (v<=y<s or s<=y<v) and x<u+(y-v)*(r-u)/(s-v):winding+=1 if v<s else -1
   continue
  if depth>=20 or a<=t[0][0]<=c and b<=t[0][1]<=d:return False
  levels=[t]
  while len(levels[-1])>1:
   r=levels[-1];levels.append([((x0+x1)/2,(y0+y1)/2)for (x0,y0),(x1,y1) in zip(r,r[1:])])
  stack.append(([r[0]for r in levels],depth+1))
  stack.append(([r[-1] for r in reversed(levels)],depth+1))
 return (winding!=0) if occupied else winding==0
def shared_ink(aa,bb,a,b):
 # A returned witness lies strictly inside both contours. A failed search
 # never authorizes grouping. It leaves disjoint coverage to the tiler.
 if clear(aa,b) or clear(bb,a):return None
 l,t,r,u=max(a[0],b[0]),max(a[1],b[1]),min(a[2],b[2]),min(a[3],b[3])
 for j in range(32):
  for i in range(32):
   x=l+(i+.5)*(r-l)/32;y=t+(j+.5)*(u-t)/32
   q=(x,y,x,y)
   if clear(aa,q,occupied=True) and clear(bb,q,occupied=True):return [x,y]
 return None
class Scene(m.FzDevice2):
 def __init__(self,pick):
  super().__init__()
  for k in ('fill_text','stroke_text','fill_path','stroke_path','fill_image','fill_image_mask','fill_shade'):
   getattr(self,'use_virtual_'+k)()
  self.ink=[]; self.ng=0;self.empty=0; self.pick=pick; self.outlines={}
 def add(self,kind,color,box,char='',x=0,y=0):
  if box[0]<box[2] and box[1]<box[3]:
   self.ink.append(Ink(len(self.ink),kind,color,box,char,x,y))
  else:self.empty+=1
 def text(self,txt,ctm,cs,c,alpha,cp,stroke=None):
  if alpha==0:return
  col=tone(cs,c,cp)
  s=txt.head
  while s:
   z=m.FzTextSpan(s); tr=m.ll_fz_concat(s.trm,ctm)
   f=s.font
   for i in range(s.len):
    item=z.items(i)
    if item.gid<0:continue
    self.ng+=1
    x=item.x;y=item.y
    tr.e=x*ctm.a+y*ctm.c+ctm.e;tr.f=x*ctm.b+y*ctm.d+ctm.f
    b=m.ll_fz_bound_glyph(f,item.gid,tr)
    if stroke:b=m.ll_fz_adjust_rect_for_stroke(b,stroke,ctm)
    if len(self.ink) in self.pick and stroke is None and b.x0<b.x1 and b.y0<b.y1:
     path=m.FzPath(m.ll_fz_outline_glyph(f,item.gid,tr))
     if path.m_internal:
      w=Walker()
      m.fz_walk_path(path,w,w.m_internal)
      self.outlines[len(self.ink)]=w.edges
    self.add('glyph',col,bounds(b),chr(item.ucs) if item.ucs>=0 else '',tr.e,tr.f)
   s=s.next
 def fill_text(self,ctx,txt,ctm,cs,c,a,cp):self.text(txt,ctm,cs,c,a,cp)
 def stroke_text(self,ctx,txt,stroke,ctm,cs,c,a,cp):self.text(txt,ctm,cs,c,a,cp,stroke)
 def fill_path(self,ctx,path,eo,ctm,cs,c,a,cp):
  if a:self.add('fill',tone(cs,c,cp),bounds(m.ll_fz_bound_path(path,None,ctm)))
 def stroke_path(self,ctx,path,stroke,ctm,cs,c,a,cp):
  if a:self.add('stroke',tone(cs,c,cp),bounds(m.ll_fz_bound_path(path,stroke,ctm)))
 def fill_image(self,ctx,image,ctm,a,cp):
  if a:self.add('image',(),bounds(m.ll_fz_transform_rect(m.fz_unit_rect,ctm)))
 def fill_image_mask(self,ctx,image,ctm,cs,c,a,cp):
  if a:self.add('mask',tone(cs,c,cp),bounds(m.ll_fz_transform_rect(m.fz_unit_rect,ctm)))
 def fill_shade(self,ctx,shade,ctm,a,cp):
  if a:self.add('shade',(),bounds(m.ll_fz_bound_shade(shade,ctm)))
def scene(p,pick=()):
 dev=Scene(pick)
 m.fz_run_page_contents(p.this,dev,m.FzMatrix(),m.FzCookie());m.fz_close_device(dev)
 return dev

# A diagnostic copy changes only isolated hyperref color-stack lines to number their scopes.
# Preserve the stream's token order. Recover mark identities through the painting device.
rg=re.compile(rb'(?m)^(1 0 0 rg 1 0 0 RG|0 1 0 rg 0 1 0 RG|0\.2 g 0\.2 G|0\.5 0 0 rg 0\.5 0 0 RG) *\r?$')
TERM=(0,.5,0)
RED_OP=b'1 0 0 rg 1 0 0 RG'
TERM_OP=b'0 .5 0 rg 0 .5 0 RG'
colorops=re.compile(rb'(?m)^([^\n]*?)(?<= )(?:rg|g|RG|G|K|k|SCN|scn) *\r?$')
def numbered(src):
 # Glossary terms are dark green in diagnostic TOC headings. The restored
 # red after a nested push continues the SAME original hyperlink. Confirm the
 # exact adjacent stack transitions in the native stream before merging.
 marks={};parent={};last=None
 stack=list(colorops.finditer(src))
 nest=set();continuations=set()
 for i,s in enumerate(stack):
  if s[0]!=TERM_OP:continue
  starts=i>0 and stack[i-1][0]==RED_OP
  ends=i+1<len(stack) and stack[i+1][0]==RED_OP
  assert starts==ends,'unpaired nested glossary color activation'
  if starts:
   nest.add(s.start());continuations.add(stack[i+1].start())
 def sub(mo):
  nonlocal last
  orig=mo[0].strip()
  if mo.start() not in nest and not rg.fullmatch(orig):return mo[0]
  key=(.173,.629,(len(marks)+1)/1000)
  assert key[2]<1
  col=TERM if orig==TERM_OP else RED if orig==RED_OP else GREEN if orig.startswith(b'0 ') else URIS[0] if orig.startswith(b'0.2 ') else URIS[1]
  marks[key]=col
  if mo.start() in nest or mo.start() in continuations:
   assert marks[last]==RED
   parent[key]=last
  else:last=key
  b=b'0.173 0.629 %.3f'%key[2]
  return b+b' rg '+b+b' RG'
 return colorops.sub(sub,src),marks,parent
def actions(p,dev,ids,stats,issue):
 doc=p.parent;src=p.read_contents()
 shadow,marks,parent=numbered(src)
 if not marks:
  if ids:issue('no marker lines',list(ids))
  for g in dev.ink:
   if g.color in (RED,GREEN,*URIS):issue('orphan',g.ordinal)
  return {}
 assert len(p.get_contents())==1
 x=p.get_contents()[0]
 doc.update_stream(x,shadow)
 d=scene(doc[p.number])
 doc.update_stream(x,src)
 assert p.read_contents()==src
 assert len(dev.ink)==len(d.ink)
 groups={key:[] for key in marks if key not in parent}
 terms={key:[] for key,c in marks.items() if c==TERM}
 for old,g in zip(dev.ink,d.ink):
  assert old.ordinal==g.ordinal and old.kind==g.kind and old.box==g.box and g.char==old.char
  assert marks.get(g.color,g.color)==old.color,(p.number,g.color,old.color)
  if g.color in terms:terms[g.color].append(old)
  if g.color in marks:groups[parent.get(g.color,g.color)].append(old)
  elif old.color in (RED,GREEN,*URIS):issue('orphan',old.ordinal,old.color)
 # The final link on the title page wraps a vector logo. The embedded Form
 # sets its own black ink. Require a unique terminal Do and both paints inside.
 if p.number==0 and ids and b'/Im3 Do' in src.rsplit(b'0.2 g 0.2 G',1)[-1]:
  k=next(reversed(marks));x=next(reversed(ids))
  assert marks[k]==URIS[0] and not groups[k] and ids[x]['kind']=='/URI'
  assert doc.xref_get_key(x,'A/URI')[1] in ('http://openlogicproject.org/','https://openlogicproject.org/')
  selected=[g for g in dev.ink if touch(ids[x]['old'],g.box)]
  assert selected==dev.ink[-2:] and [g.kind for g in selected]==['stroke','fill']
  assert all(inside(ids[x]['old'],g.box) for g in selected)
  groups[k]=selected
 chunks=[]
 for key,lst in groups.items():
  if not lst:continue
  chunks.append((marks[key],lst))
 order=list(ids);n=len(order)
 stats['color_activations']+=len(marks)
 stats['colored_runs']+=len(chunks)
 # PDF annotation arrays and hyperref color scopes are emitted in traversal order.
 # A wrapped or split RTL link can span several consecutive annotations of the same action.
 def partition(group,xx):
  if len(xx)==1:return [group]
  parts=[[] for x in xx]
  for g in group:
   def cost(j):
    x0,y0,x1,y1=ids[xx[j]]['old']
    x,y,u,v=g.box;cx=(x+u)/2;cy=(y+v)/2
    return (max(0,y0-cy,cy-y1),max(0,x0-cx,cx-x1),abs((y0+y1)/2-cy),x1-x0)
   parts[min(range(len(xx)),key=cost)].append(g)
  return parts
 @functools.lru_cache(None)
 def solve(i,j):
  if i==len(chunks):return () if j==n else None
  color,grp=chunks[i]
  for end in range(j+1,n-(len(chunks)-i)+2):
   xx=order[j:end]
   if len(set(ids[x]['key'] for x in xx))!=1 or color not in ids[xx[0]]['colors']:break
   parts=partition(grp,xx)
   if not all(parts):continue
   if any(not a['old'][1]-2<=(g.box[1]+g.box[3])/2<=a['old'][3]+2 for x,part in zip(xx,parts) for a in [ids[x]] for g in part):continue
   rest=solve(i+1,end)
   if rest!=None:return tuple(parts)+rest
 mapping=solve(0,0)
 if mapping is None:
  issue('scope sequence',[(x,a['old'],a['key'][:8]) for x,a in ids.items()],[(c,hull(v),''.join(k.char for k in v)[:84]) for c,v in chunks])
  return {}
 owners={}
 for x,part in zip(order,mapping,strict=True):
  ids[x]['g']=part
  for g in part:
   assert g.ordinal not in owners
   owners[g.ordinal]=x;stats['owned_'+g.kind]+=1
 assert len(owners)==sum(len(z)for z in groups.values())
 for key,word in terms.items():
  if not word:
   # LuaTeX sometimes immediately pops and pushes the same style before painting.
   def marked_id(z):return b'0.173 0.629 %.3f rg 0.173 0.629 %.3f RG'%(z,z)
   assert marked_id(key[2])+b'\n'+marked_id(key[2]+.001) in shadow
   stats['empty_term_pushes']+=1
   continue
  assert all(g.kind=='glyph' and g.color==TERM for g in word),(p.number+1,key)
  xx={owners[g.ordinal] for g in word}
  assert len(xx)==1
  x=next(iter(xx))
  dest=doc.xref_get_key(x,'A/D')[1]
  assert re.fullmatch(r'section\.\d+',dest) and ids[x]['kind']=='/GoTo'
  assert [v for v,a in ids.items() if inside(a['old'],hull(word))]==[x]
  assert any(g.color==RED for g in ids[x]['g'])
  ids[x].setdefault('nested_terms',[]).append(dict(scope=key,outer=parent[key],
     destination=dest,ordinals=[g.ordinal for g in word],box=hull(word)))
  stats['nested_terms']+=1
  stats['nested_term_glyphs']+=len(word)
 # natbib splits ONE author-year citation at the comma into two hyperlinks
 # with identical actions. Its internal separator is part of this citation
 # if it joins the terminal f. Never include surrounding punctuation, other
 # black text, a different citation, or any other action in the same box.
 for x,y in zip(order,order[1:]):
  if ids[x]['key']!=ids[y]['key'] or ids[x]['kind']!='/GoTo':continue
  dest=doc.xref_get_key(x,'A/D')[1]
  if dest!='cite.Hausdorff1914' or dest!=doc.xref_get_key(y,'A/D')[1]:continue
  left,right=ids[x]['g'],ids[y]['g']
  if not (''.join(g.char for g in left)=='Hausdorff' and ''.join(g.char for g in right)=='1914'):continue
  if not (left[-1].ordinal+2==right[0].ordinal and all(g.color==GREEN for g in left+right)):continue
  middle=dev.ink[left[-1].ordinal+1]
  if not (middle.char==',' and middle.color==(0.,0.,0.) and middle.ordinal not in owners):continue
  if not (touch(left[-1].box,middle.box) and left[-1].basex<middle.basex<right[0].basex
          and abs(left[-1].basey-right[0].basey)<.01 and middle.box[2]<right[0].box[0]):continue
  outline=scene(p,{left[-1].ordinal,middle.ordinal})
  assert outline.ink==dev.ink
  witness=shared_ink(outline.outlines[left[-1].ordinal],outline.outlines[middle.ordinal],left[-1].box,middle.box)
  context=dict(action=dest,author_xref=x,year_xref=y,contact_witness=witness,
    text='Hausdorff, 1914',ordinal=middle.ordinal,box=middle.box,clip=inflate(hull(left+right+[middle]),6))
  if not witness:
   ids[x]['citation_gap']=context
   stats['citation_gaps']+=1
   continue
  ids[x]['citation_separator']=context
  left.append(middle)
  owners[middle.ordinal]=x
  stats['owned_glyph']+=1
  stats['citation_separators']+=1
 return owners
def page_plan(p):
 doc=p.parent
 assert p.rotation==0 and p.rect==p.mediabox and p.rect.x0==0 and p.rect.y0==0
 page=tuple(p.rect);n=p.number+1
 links=p.get_links()
 assert [x for x,k,_ in p.annot_xrefs() if k==F.PDF_ANNOT_LINK]==[l['xref']for l in links],n
 ids={};pending=[];stats=collections.Counter()
 def issue(label,*args):pending.append([n,label,*args])
 if not links:
  trace=p.get_texttrace()
  if not any(tuple(round(v,3)for v in s['color']) in (RED,GREEN,*URIS) for s in trace):return [],pending,stats
 for l in links:
  x=l['xref'];old=tuple(l['from'])
  assert x>0 and x not in ids and doc.xref_get_key(x,'QuadPoints')[0]=='null'
  assert doc.xref_get_key(x,'Border')[1]=='[0 0 0]'
  kind=doc.xref_get_key(x,'A/S')[1]
  if kind=='/GoTo':assert 0<=l.get('page',-1)<len(doc),(n,x,l)
  elif kind=='/URI':assert l.get('uri','').strip(),(n,x,l)
  else:issue('unsupported action',x,kind)
  cc=tuple(float(a)for a in doc.xref_get_key(x,'C')[1].strip('[]').split())
  colors=URIS if cc==CYAN else (cc,)
  if cc not in (RED,GREEN,CYAN):issue('unsupported color',x,cc)
  key=dig(doc.xref_get_key(x,'A')[1].encode())
  ids[x]=dict(old=old,colors=colors,key=key,g=[],kind=kind)
  stats['native']+=1
  if not inside(page,old):stats['native_outside']+=1
 dev=scene(p)
 stats.update(glyphs_scanned=dev.ng,empty_ink=dev.empty)
 owners=actions(p,dev,ids,stats,issue)
 if pending:return [],pending,stats
 outlines={}
 def separated(g,b):
  if g.kind!='glyph':return False
  if g.ordinal not in outlines:
   selected=scene(p,{g.ordinal})
   assert selected.ink==dev.ink
   outlines[g.ordinal]=selected.outlines.get(g.ordinal)
  return clear(outlines[g.ordinal],b)
 boxes=[]
 for x,a in ids.items():
  group=a['g'];old=a['old']
  if not group:
   issue('empty link',x,a['kind'],old,doc.xref_get_key(x,'A/D')[1])
   continue
  foreign=[g for g in dev.ink if owners.get(g.ordinal)!=x]
  def obstacle(b):
   return next((g for g in foreign if touch(g.box,inflate(b,.0002))),None)
  if obstacle(old):stats['native_foreign']+=1
  if not inside(old,hull(group)):stats['native_missed']+=1
  journal=[]
  def piece(chunk):
   box=outward(hull(chunk));g=obstacle(box)
   if g and len(chunk)>1:
    # Recursive split into contiguous spatial subgroups. Never discard an owner.
    axis=max((box[i+2]-box[i],-i)for i in (0,1))[1]
    subset=sorted(chunk,key=lambda q:q.box[-axis]+q.box[2-axis])
    cut=max(range(1,len(subset)),key=lambda j:subset[j].box[-axis]-subset[j-1].box[2-axis])
    piece(subset[:cut]);piece(subset[cut:]);return
   if g:
    # A single link glyph beside a punctuation mark can have bounding-box
    # overlap despite disjoint outlines. Cover by a union of smaller boxes.
    # Partition without gaps and reject even sub-millipoint ambiguity.
    glyph=chunk[0]
    def tile(b,neighbors):
     if separated(glyph,b):stats['empty_tiles']+=1;return True
     hits=[h for h in neighbors if touch(h.box,inflate(b,.0002)) and not separated(h,b)]
     if not hits:
      stats['curve_separations']+=1
      assert inside(page,b)
      journal.append([b,[glyph.ordinal]])
      return True
     i=int(b[3]-b[1]>b[2]-b[0])
     if b[i+2]-b[i]<.003:
      issue('foreign contact',x,b,glyph,hits[0]);return False
     lo,hi=list(b),list(b)
     mid=(b[i]+b[i+2])/2
     lo[i+2]=mid+.00014; hi[i]=mid-.00014
     return tile(lo,hits) and tile(hi,hits)
    tile(box,foreign)
    return
   if not inside(page,box):issue('outside',x,box)
   assert all(inside(box,k.box) for k in chunk)
   journal.append([box,[k.ordinal for k in chunk]])
  piece(group)
  stats['pieces']+=len(journal)
  boxes.append(dict(page=n,xref=x,old=old,action_sha256=a['key'],kind=a['kind'],pieces=journal,owned=[[k.ordinal,k.kind,k.box] for k in group]))
  if 'citation_separator' in a:boxes[-1]['citation_separator']=a['citation_separator']
  if 'citation_gap' in a:boxes[-1]['citation_gap']=a['citation_gap']
  if 'nested_terms' in a:boxes[-1]['nested_terms']=a['nested_terms']
 for j,a in enumerate(boxes):
  for b in boxes[:j]:
   if touch(a['old'],b['old']):stats['native_overlap']+=1
   if any(touch(inflate(x,.0002),y) for x,_ in a['pieces'] for y,_ in b['pieces']):issue('repaired overlap',a['xref'],b['xref'])
 return boxes,pending,stats
