# SPDX-License-Identifier: MIT
"""Audit the position and order of sequent signs, premises, proof conversions and formula tags.
Run after pages.py health. Magnified images are indexed under each reader's geometry records.
"""
from reader_common import *
import collections
import st_fcenter as fc,arrow_check,st_tag_audit
from order_evidence import conversions,CONVERSION_HEADER,TAGS_HEADER
from PIL import Image,ImageDraw,ImageFont
from io import BytesIO
S=R/'structure'
P=S/'proof_order'
D=S/'math_tags'
def detail(doc,target,folder,rects,columns,across,dpi,file):
 # rects give page, group, center x, baseline, crop width and height in PDF points.
 rows=[]; images=[]
 for i,(n,group,x,y,w,h) in enumerate(rects,1):
  pg=doc[n-1]
  clip=fitz.Rect(x-w/2,y-h*.58,x+w/2,y+h*.42)&pg.rect
  f=folder/target/f'{file}-{i:03d}.png'
  f.parent.mkdir(parents=True,exist_ok=True)
  pix=pg.get_pixmap(dpi=dpi,alpha=False,clip=clip)
  pix.save(f)
  rows.append([i,n,group,x,y,*[round(v,2) for v in clip],dpi,f.name,sha(f)])
  images.append(f)
 dump(folder/f'{target}-{file}.tsv','index physical_page kind x_pt baseline_pt left_pt top_pt right_pt bottom_pt dpi image image_sha256',rows)
 start=0;parts=[]
 while start<len(rows):
  subset=rows[start:start+columns*across]
  entries=[Image.open(f).convert('RGB')for f in images[start:start+len(subset)]]
  iw=max(a.width for a in entries)+6;ih=max(a.height for a in entries)+26
  canvas=Image.new('RGB',(iw*columns,ih*((len(entries)+columns-1)//columns)),(212,217,220))
  draw=ImageDraw.Draw(canvas)
  for j,(q,im) in enumerate(zip(subset,entries)):
   x=(j%columns)*iw;y=(j//columns)*ih
   draw.text((x+3,y+3),f'{q[0]}   p{q[1]}   {q[2]}',font=ImageFont.load_default(size=14),fill=(0,5,8))
   canvas.paste(im,(x+3,y+23))
  f=folder/target/f'{file}-sheet-{1+len(parts):02d}.png'
  canvas.save(f)
  parts.append([subset[0][0],subset[-1][0],f.name,sha(f)])
  start+=len(entries)
 dump(folder/f'{target}-{file}-sheets.tsv','first last file sha256',parts)
 return len(rows)
def collect(t,pdf):
 P.mkdir(exist_ok=True,parents=True);D.mkdir(exist_ok=True,parents=True)
 result,rep=fc.analyze(pdf,P/t)
 cv=conversions(pdf)
 dump(P/(t+'_CONVERSIONS.tsv'),CONVERSION_HEADER,cv)
 with fitz.open(pdf)as doc:
  tags=sorted(st_tag_audit.collect(doc),key=lambda z:(z[0],z[3]))
  dump(D/(t+'.tsv'),TAGS_HEADER,tags)
  tc=collections.Counter(z[4]for z in tags);cc=collections.Counter(z[5] for z in cv)
  result.update(tag_classes=dict(tc),tags=len(tags),tag_findings=sum(z[-1]!='pass'for z in tags),
                conversions=dict(cc),displaced_conversions=sum(z[-1]!='pass' for z in cv))
  manual=[(z[0],z[4],round((z[1]+z[2])/2,2),z[3],max(60,z[2]-z[1]+16),16)for z in tags if z[4]!='automatic']
  result['tag_views']=detail(doc,t,D,manual,3,10,288,'VIEWS')
  numbers=[(z[0],z[-2],z[2],z[3],116,24)for z in rep['ARROWS'] if z[-2] in ('linked','literal-implication')]
  result['implication_views']=detail(doc,t,P,numbers,3,5,288,'IMPLICATIONS')
  conv=[(z[0],z[5],round((z[1]+z[3])/2,2),z[4],398,120)for z in cv]
  result['conversion_views']=detail(doc,t,P,conv,2,5,144,'CONVERSIONS')
  items=[(z[0],'item-'+z[2],328,z[4],430,48)for z in rep['ITEMS']]
  result['item_views']=detail(doc,t,P,items,1,5,180,'ITEMS')
  pr=[]
  for n,case,xs,ys,decision in rep['PREMISES']:
   z=list(map(float,xs.split(',')))
   pr.append((n,case,round(.5*(min(z)+max(z))-14,2),float(ys.split(',')[0]),max(185,max(z)-min(z)+108),81))
  result['premise_views']=detail(doc,t,P,pr,3,5,144,'PREMISES')
 result['files']={str(p.relative_to(S)):sha(p) for d in [D,P]for p in d.glob(t+'*') if p.suffix=='.tsv' and not p.name.endswith('_VISUAL.tsv') and (p.stem==t or p.stem[len(t)] in '-_')}
 save(P/(t+'.json'),result)
 print(t,result['pages'],'pages',result['arrows'],'arrows',result['rule_groups'],'rule groups',result['tag_classes'],result['conversions'],'flags',result['flagged_pages'])
 return result,rep
def gate(t):
 p,_,d=paths(t);pdf=d/p.name
 g=load(d/'GATES.json')
 assert sha(pdf)==g['pdf_sha256'] and g['automatic_gate']
 result,rep=collect(t,pdf)
 assert not result['flagged_pages'] and not result['tag_findings'] and not result['displaced_conversions'],result
 if t in BOOKS:
  assert [z[2]for z in rep['LINKED']]==fc.PAIRS
  assert result['categories']['literal-implication']==2
  assert result['categories']['parallel-beta']==62 and result['categories']['parallel-beta-eta']==43
  assert result['implication_views']==9 and result['item_views']==2
  assert [z[1:3]for z in rep['ITEMS']]==[['L','1'],['R','2']]
  assert result['premise_views']==result['rule_groups']==31 and {z[1]for z in rep['PREMISES']}=={z[0]for z in fc.PATTERNS}
  assert result['conversions']==dict(reduction=6,permutation=3)
  assert result['tag_classes']['automatic']>100 and result['tag_views']>=39
  assert result['tag_classes'].get('manual-prose',0)>=(5 if t=='complete'else 3)
  assert p.with_suffix('.log').read_text(errors='replace').count('OL-CLASSICAL-RTL-MATH=native-mathdirection-TRT')==1
  arrow_check.check(t)
 else:assert not result['linked_pairs'] and not result['item_views'] and not result['conversion_views']
 print(t,'all horizontal order checks passed')
if __name__=='__main__':
 assert __debug__
 for t in sys.argv[1:]:gate(t)
