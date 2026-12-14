# SPDX-License-Identifier: MIT
"""Preserve trial evidence and the manually reviewed debug crops. No release input is edited."""
import json, csv, gzip, shutil
from PIL import Image, ImageDraw
from links_geometry import *
D=Path('run/records/ar/links')
S=Path('ar_temp/links')
PREFIX='records/ar/links/'
V=Path('run/records/superseded/ar-links/second')
def locations(ev):
 full=PREFIX+ev
 for k in read(D/'IMAGES.tsv'):
  short=Path(k['initial_location']).name
  if full.startswith(k['initial_location']):
   full=full.replace(k['initial_location'],k['archived_location'])
   for suffix in ['NESTED.tsv','CONTACTS.tsv','RECHECK.tsv','CITATION3.tsv','CITATION3_REFINED.tsv']:
    full=full.replace(suffix,PREFIX+suffix)
  elif short in full:
   full=full.replace(short,k['archived_location'])
 return full
def keep_image(image,out):
 if out.exists():assert Image.open(out).tobytes()==image.tobytes()
 else:image.save(out)
rows=[]
def add(key,kind,target,outcome,evidence,note,manual=False):
 rows.append(['ar-link-pilot-'+str(key),'ar',kind,target,outcome,locations(evidence),note,
   'targeted proof check' if manual else 'computation or formal certificate'])
def write(p,header,items):
 with p.open('w') as f:
  w=csv.writer(f,delimiter='\t',lineterminator='\n')
  w.writerow(header.split());w.writerows(items)
def read(p):
 return list(csv.DictReader(p.open(),delimiter='\t'))
def digest(p):return dig(p.read_bytes())
def archive():
 stat=[]
 for tag,name in [('complete','complete'),('machrek','complete_machrek'),('debug','debug')]:
  src=next(Path('ar_temp/pass2',name).glob('*.pdf'))
  extra=['-2b'] if tag!='machrek' else []
  for suffix in ['-2']+extra:
   log=tag+suffix+'.log'
   assert digest(D/log)==digest(S/log)
   with F.open(src) as doc:stat.append([name,2,src.name,len(doc),digest(src),log,digest(D/log)])
 write(D/'SOURCES.tsv','target pass pdf pages source_sha256 log log_sha256',stat)
 cert=S/'check-complete-2.olp-links.json.gz'
 output=S/'check-complete-2.pdf'
 raw=json.loads(gzip.decompress(cert.read_bytes()))
 assert raw['status']=='pass' and raw['final_pdf_sha256']==digest(output)
 assert raw['source_pdf_sha256']==stat[0][4]
 pages=raw.pop('pages')
 write(D/'COMPLETE2.tsv','page original added rgb108_sha256 stream_sha256',([p[k] for k in ['physical_page','original_links','added_links','RGB_sha256','stream_sha256']] for p in pages))
 raw['certificate_sha256']=digest(cert)
 raw['page_table_sha256']=digest(D/'COMPLETE2.tsv')
 (D/'COMPLETE2.json').write_text(json.dumps(raw,indent=2)+'\n')
 add('complete2','native link trial','international pass 2','pass','COMPLETE2.json and COMPLETE2.tsv, '+raw['final_pdf_sha256'],
  'Exactly 2,763 original actions produce 2,969 rectangles across 765 pages. The two appended revisions invert fully, with unchanged page content, text, paint bounds and RGB data at 108 dpi.')
 add('scheduler','trial driver','international pass 2','finding','complete-2.log, final two lines',
  'Changing the scratch scheduler to plan only caused a shell suffix error after verification. The archive summary independently checks the complete PDF digest against the successful certificate. A separate citation review found no special punctuation on this pass.')
 add('complete-again','color scope regression','international pass 2','pass','complete-2b.log, SOURCES.tsv row 2',
  'With nested term handling enabled the 159 original annotation overlaps and 31 original bounds misses still resolve into 2,969 certified fragments. No additional painting was assigned.')
 add('machrek2','annotation plan','Machrek pass 2','pass','machrek-2.log, SOURCES.tsv row 3',
  'The alternate numeral layout needs 2,970 fragments for 2,764 native annotations. Its 549 foreign bounds contacts before correction reduce to zero unresolved contacts after partitioning.')
 assert digest(V/'NESTED.png')==json.loads((D/'NESTED.json').read_text())['sheet_sha256']
 unresolved=json.loads((S/'debug-2.json').read_text())
 after=json.loads((S/'debug-2b.json').read_text())
 assert [item for item in unresolved if item[1]=='foreign contact']==after
 assert [p for p,k,*_ in unresolved if k=='scope sequence']==[4,5,7,9]
 assert len(after)==24
 add('debug2','scope association','debug pass 2','finding','debug-2.log, debug-2b.log and NESTED.json',
  'Four contents pages had more apparent red runs than links. Diagnostic terms return to red after their dark green scope. Replaying the paired operations accounts for all 158 nested glyphs, including terms at the end of a heading.')
 add('term-pushes','empty color activations','debug pass 2, page 5','pass','NESTED.json, empty_term_pushes',
  'Three term pushes immediately reset to their parent red without any intervening painting operator. They require no rectangle. The other 23 nested activations on six pages contain visible glyphs.')
 add('labels2','blue diagnostic contact','debug pass 2, seven physical pages','finding','debug-2b.log, CONTACTS.tsv and debug-crops.png',
  'Every remaining contact is between red reference lettering and a blue marginal label. There are 24 glyph contacts at nine locations. No assumption about later margin positions enters this trial.')
 with F.open(next(Path('ar_temp/pass2/debug').glob('*.pdf'))) as doc:
  image=Image.new('RGB',(1180,9*124),'#ffffff');draw=ImageDraw.Draw(image);xrefs=set();points=[]
  for p,k,x,xy,g,h in after:
   assert k=='foreign contact' and g[2]==[1.,0.,0.] and h[2]==[0.,0.,1.]
   dest=doc.xref_get_key(x,'A/D')[1]
   points.append([p,x,dest,g[0],g[4],h[0],h[4],*xy])
   if x in xrefs:continue
   n=len(xrefs);xrefs.add(x)
   px,py=xy[:2]
   pix=doc[p-1].get_pixmap(matrix=F.Matrix(1.8,1.8),clip=F.Rect(0,py-30,612,py+30))
   draw.text((8,n*124+47),str(p),fill='black')
   image.paste(Image.frombytes('RGB',(pix.width,pix.height),pix.samples),(50,124*n))
   draw.rectangle((50+px*1.8-32,n*124+27,50+px*1.8+32,n*124+80),outline='orange',width=2)
  assert len(xrefs)==9 and Image.open(V/'debug-crops.png').tobytes()==image.tobytes()
  write(D/'CONTACTS.tsv','page xref destination red_ordinal red_character blue_ordinal blue_character x0 y0 x1 y1',points)
def guards():
 notes=[
 'The original mixed-script page maps its three contents headings without an unowned paint.',
 'Removing one annotation leaves the corresponding red heading without an action.',
 'A deliberately invalid named destination has no in-range target page.',
 'A black duplicate of the linked glyphs intersects the original ink, even when the text and positions coincide.',
 'A black filled path over the heading blocks disjoint coverage independently of the glyph checks.',
 'Removing the first red operator leaves three original annotations but too few red headings.',
 'An added QuadPoints array would override the assumed rectangular hit region and is rejected.',
 'A color outside the supported native annotation palette fails before assignment.',
 'Moving the annotation several lines vertically cannot be explained by a right-to-left horizontal displacement.']
 c=json.loads((D/'CONTROLS.json').read_text())
 assert c['probe_sha256']==digest(Path('run/records/superseded/ar-links/linktest.pdf'))
 for r,note in zip(c['checks'],notes,strict=True):
  name=r['probe_change']
  assert bool(r['detected'])==(name!='none')
  add(name,'mixed-script control',name,'pass','CONTROLS.json, '+name,note)
 nested=json.loads((D/'NESTED.json').read_text())
 for r,note in zip(nested['controls'],[
 'Deleting the return to red leaves the inserted dark green term unclosed.',
 'Without the initial red activation, the dark green term has no matching outer link.',
 'Shifting the green term horizontally by 300 points breaks unique containment inside the heading annotation.',
 'Superimposing the term in black before its heading yields a foreign ink collision despite intact paired color switches.'],strict=True):
  assert r['result']=='rejected'
  add(r['mode'],'nested term control',r['mode'],'pass','NESTED.json, '+r['mode'],note)
def visuals():
 notes=[
 'At 4.6 the green ending sits between the red opening and the black leader. The left edge leaves the dot outside.',
 'The 4.12 box includes the last red digit on the right and the complete green phrase on the left. Neither neighboring line is caught.',
 'The left end of 15.3 changes color within the final word. The joined red and green parts share the same outline.',
 'The middle green phrase at 15.5 remains enclosed with a red word to its left and the number to its right.',
 'Entry 15.6 has an entirely green title opposite its red number. The first black leader dot remains beyond the outline.',
 'Both green terms in 15.8 fit with the red connector between them, clear of the row below.',
 'The short green term near 16.2 shares the rectangle with the longer red text extending to the left.',
 'The longer 16.3 title reaches farther left than 16.2. The upper dotted leader stays clear.',
 'Entry 16.4 alternates two green words with red text. The lower green marks stay inside the blue edge.',
 'In 17.2 the final green letters reach the left border without catching the red title above.',
 'The terminal green word at 17.4 and its descender remain above the next red entry.',
 'Entry 17.6 has a wide central gap. The single rectangle spans both the short red number and its mixed-color title.',
 'At 25.2 the short green term sits between two red fragments, with all three on the same line.',
 'The green ending at 25.5 stays below the red fragments visible at the top of the crop.',
 'The left green word of 29.18 descends to the lower edge. Its adjacent red word and number are also enclosed.',
 'At 34.4 the green ending directly joins red lettering. The dot run on the next line is outside the box.',
 'Entry 36.2 includes a large red Latin letter and a long green ending. Both adjacent dotted leaders remain outside.',
 'The 36.5 rectangle ends just before the black dot left of the green phrase. The neighboring red title is separate.',
 'At 36.6 the green phrase has red lettering on each side. All three portions lie within the same horizontal band.',
 'The 36.7 rectangle includes the larger Latin glyph and the green left end but excludes the previous line.',
 'At 38.2 the red number is well separated from the mixed-color title. The blue bounds cover both and leave the leader dot clear.']
 for r,why in zip(read(D/'NESTED.tsv'),notes,strict=True):
  x=r['xref']
  add('term-'+x,'visual glossary scope','debug pass 2, page '+r['page']+', '+r['action'],'pass',
   'NESTED.png and NESTED.tsv, link '+x+', panel '+r['panel_rgb_sha256'],why,True)
 groups={}
 for r in read(D/'CONTACTS.tsv'):groups.setdefault(r['xref'],r)
 for i,(r,why) in enumerate(zip(groups.values(),[
 'The blue consistency tag descends onto the red 21.28 at the far left. The proof square below is separate.',
 'The blue satisfiability label crosses the red Arabic after 23.28 next to the bold exercise heading.',
 'The blue transition label runs into the red wording by 32.13 directly below the bold lemma.',
 'The centered blue tag occupies part of the red text beside 37.10 between two displayed lines.',
 'The label beneath display 37.22 falls on the digits and parenthesis of the reference 37.20.',
 'The next blue identifier sits above the red 37.23 and touches the right end of its number.',
 'Under display 37.25 the bottom of the label meets the reference to 37.24. The lower reference line remains separate.',
 'The blue section identifier extends into the leftmost red number 52.2 at the end of a prose line.',
 'The right-hand blue cardinal label reaches the red Arabic at the end of the line containing 70.3.'],strict=True),1):
  add('contact-'+r['xref'],'visual diagnostic overlap','debug pass 2, page '+r['page']+', '+r['destination'],'finding',
   'debug-crops.png strip '+str(i)+', CONTACTS.tsv link '+r['xref']+', sheet '+digest(V/'debug-crops.png'),why,True)
def third():
 pdf=next(Path('ar_temp/pass3/debug').glob('*.pdf'))
 assert digest(pdf)=='c3f2edfcc3c63e0036adbd8f6c16b09884cc17b46060c331ecd8afff059b26c7'
 assert json.loads((S/'debug-3.json').read_text())==[]
 shutil.copyfile(S/'debug-3.log',D/'debug-3.log')
 with F.open(pdf) as doc:
  src=read(D/'SOURCES.tsv')
  with (D/'SOURCES.tsv').open('a') as f:
   csv.writer(f,delimiter='\t',lineterminator='\n').writerow(['debug',3,pdf.name,len(doc),digest(pdf),'debug-3.log',digest(D/'debug-3.log')])
  assert len(src)==5 and len(doc)==698
  add('debug3','full annotation plan','debug pass 3','pass','debug-3.log and SOURCES.tsv row 6',
   'All 3,754 native actions on 698 physical pages admit disjoint coverage with 3,960 rectangles. The third pass resolves the earlier blue label contacts without a text intervention.')
  pairs=[(216,7900),(238,8623),(323,10235),(369,11244),(371,11376),(371,11389),(371,11396),(472,13813),(578,16368)]
  old=list(dict.fromkeys(r['xref'] for r in read(D/'CONTACTS.tsv')))
  sheet=Image.new('RGB',(1180,9*124),'#ffffff');draw=ImageDraw.Draw(sheet)
  data=[]
  for n,((p,x),original) in enumerate(zip(pairs,old,strict=True)):
   pg=doc[p-1]
   lk=next(l for l in pg.get_links()if l['xref']==x)
   l,t,r,b=lk['from'];py=(t+b)/2
   pix=pg.get_pixmap(matrix=F.Matrix(1.8,1.8),clip=F.Rect(0,py-30,612,py+30))
   draw.text((8,n*124+47),str(p),fill='black')
   sheet.paste(Image.frombytes('RGB',(pix.width,pix.height),pix.samples),(50,124*n))
   draw.rectangle((50+l*1.8-2,n*124+34,50+r*1.8+2,n*124+74),outline='green',width=2)
   groups,issues,_=page_plan(pg);assert not issues
   assert len([g for g in groups if g['xref']==x])==1
   data.append([n+1,original,p,x,lk['nameddest'],dig(pix.samples_mv)])
  keep_image(sheet,V/'debug3-crops.png')
  assert digest(V/'debug3-crops.png')==digest(S/'debug3-crops.png')
  write(D/'RECHECK.tsv','strip pass2_xref page pass3_xref pass3_destination original_pixels_sha256',data)
  for (i,xold,p,x,dest,_),why in zip(data,[
   'The consistency label is now wholly to the left of the red 21.28, and the ending square remains on the next line.',
   'Exercise 23.9 moved to page 238. The Arabic adjacent to 23.28 is now clear of the earlier blue overprint.',
   'The transition label is at the outer right beside the lemma, leaving a clear line through reference 32.13.',
   'The blue equation tag moved to the right of display 37.12, away from the centered 37.10 reference.',
   'At 37.22 the right margin holds the label while 37.20 remains unobstructed in the middle.',
   'The blue annotation for 37.24 is beside the display number and no longer touches the digits of 37.23.',
   'The lower label sits beside 37.25. Both red references in the proof line are legible, including 37.24.',
   'A visible gutter separates the blue left tag from the red section reference 52.2.',
   'The cardinal arithmetic identifier has moved to the far left margin and 70.3 remains at the far right of the text.'],strict=True):
   add('clear-'+str(x),'visual recheck of contact '+xold,'debug pass 3, page '+str(p)+', '+dest,
    'pass','debug3-crops.png strip '+str(i)+', RECHECK.tsv link '+str(x)+', sheet '+digest(V/'debug3-crops.png'),why,True)
  page=doc[589]
  groups,issues,counts=page_plan(page)
  assert not issues and counts['citation_gaps']==1
  group=next(g for g in groups if 'citation_gap' in g)
  sep=group['citation_gap'];x=sep['author_xref'];y=sep['year_xref']
  assert (x,y)==(16823,16824)
  pix=page.get_pixmap(matrix=F.Matrix(16,16),clip=F.Rect(sep['clip']),alpha=False)
  im=Image.frombytes('RGB',(pix.width,pix.height),pix.samples)
  total=Image.new('RGB',(im.width,2*im.height+3),'#c5c5c5');total.paste(im,(0,0))
  draw=ImageDraw.Draw(im)
  for v,col in [(x,'#93429f'),(y,'#1556d8')]:
   g=next(g for g in groups if g['xref']==v)
   for box,_ in g['pieces']:
    draw.rectangle([round(k*16)-[pix.x,pix.y][i%2]for i,k in enumerate(box)],outline=col,width=2)
  total.paste(im,(0,im.height+3));keep_image(total,V/'debug3-refined.png')
  write(D/'CITATION3_REFINED.tsv','pdf_sha256 page author_xref year_xref action comma_ordinal comma_box crop_sha256',[
   [digest(pdf),590,x,y,sep['action'],sep['ordinal'],sep['box'],digest(V/'debug3-refined.png')]])

  assert json.loads((S/'debug-3b.json').read_text())==[]
  shutil.copyfile(S/'debug-3b.log',D/'debug-3b.log')
  with (D/'SOURCES.tsv').open('a') as f:
   csv.writer(f,delimiter='\t',lineterminator='\n').writerow(['debug',3,pdf.name,len(doc),digest(pdf),'debug-3b.log',digest(D/'debug-3b.log')])
  assert read(D/'CITATION3.tsv')[0]['crop_sha256']==digest(V/'debug3-cite.png')
  add('comma3','initial author-year bounds','debug pass 3, page 590','finding','debug3-cite.png and CITATION3.tsv, link 16823',
   'The black comma sits low after the final letter. The first geometric projection grouped that comma with the name because the bounds touched. The enlargement shows space between the printed shapes.',True)
  add('comma3-recheck','refined author-year contours','debug pass 3, page 590','pass','debug3-refined.png and CITATION3_REFINED.tsv, link 16823',
   'After subdivision the six violet author regions reach both letters at the end of the name and leave the entire low comma clear. The blue year region is separate. Both parentheses and the colon remain outside.',True)
  assert len(group['pieces'])==6
  assert json.loads((D/'CONTROLS_REFINED.json').read_text())['checks']==json.loads((D/'CONTROLS.json').read_text())['checks']
  add('debug3-refined','full regression after punctuation review','debug pass 3','pass','debug-3b.log, SOURCES.tsv row 7 and CONTROLS_REFINED.json',
   'The stricter overlap test excludes one separator and uses five more fragments for the last letters. All 3,754 native actions project into 3,965 rectangles, with no outstanding contact. Eight negative controls still fail as intended.')
 stress=Path('run/records/superseded/ar-links/STRESS.json')
 info=json.loads(stress.read_text())
 original=Path('work/locale/ar')/info['source']
 assert digest(original)==info['source_pdf_sha256']
 with F.open(original) as doc:
  groups,issues,counts=page_plan(doc[764])
  assert not issues and counts['citation_separators']==1
  s=next(g['citation_separator'] for g in groups if 'citation_separator' in g)
  assert s['contact_witness'] and s['author_xref']==16680 and s['year_xref']==16681
  write(D/'SHARED_INK.tsv','source_pdf_sha256 page author_xref year_xref action interior_x interior_y',[[digest(original),765,16680,16681,s['action'],*s['contact_witness']]])
  add('stress-contour','independent positive control for shared ink','historic stress PDF, page 765','pass','SHARED_INK.tsv and records/superseded/ar-links/stresscites/citation-0765-16680.png',
   'For the raised separator in the historical input the glyph outlines both surround the point recorded in the table. Nonzero winding in both shapes certifies actual shared ink, unlike the low separator on diagnostic page 590.')

if __name__=='__main__':
 archive();guards();visuals();third()
 assert len(set(r[0]for r in rows))==len(set(r[6]for r in rows))==len(rows)
 write(D.parent/'AR_LINK_TRIALS.tsv','id edition check target result evidence reason event_type',rows)
 print(len(rows),'reviewed trials')
