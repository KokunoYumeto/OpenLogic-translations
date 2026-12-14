# SPDX-License-Identifier: MIT
"""Check the exact final PDF, render the review copies and bind separate observations to their images."""
from pathlib import Path
import sys, csv, fitz, hashlib,gzip,shutil,json,re,os
sys.path.append(str(Path(__file__).resolve().parents[1]))
from inputs import digest
out=Path('run/releases/ps')
def pdfpaths(t):
 base=Path('psbuilds' if t in ('basics','sets') else 'psreaders')/t
 src=base/'locale/ps'
 if t in ('basics','sets'): src=src/'content/sets-functions-relations/sets'
 p=src/((t if t in ('basics','sets') else 'open-logic-'+t)+'-ps.pdf')
 return p,base,out/'builds'/t
def redact(s):
 s=s.replace(str(Path.cwd()),'WORKROOT').replace('WORKROOT/runtime/work/texroot/'+'usr/share/','TEXDIST/')
 return re.sub(r'(?<!\w)/(usr|opt|home|var|etc|tmp|root|mnt|dev|workspace|lib64|lib)/[^\s(){}]*',lambda m:'TEXROOT/'+m[0].split('/')[-1],s)
def render(t,dpi=72):
 p,base,d=pdfpaths(t)
 src=p.parent;log=p.with_suffix('.log')
 s=log.read_text(errors='replace')
 a={'target':t,'pdf':p.name,'pdf_sha256':digest(p),'original_log_sha256':digest(log),'xdv_sha256':digest(p.with_suffix('.xdv'))}
 for k,r in dict(tex_errors=r'^! |Emergency stop|Fatal error occurred',missing_character=r'Missing character:',undefined_ref=r'Reference .*? undefined|There were undefined references',undefined_citation=r'Citation .*? undefined|There were undefined citations',duplicate_label=r'Label .*? multiply defined|There were multiply-defined labels').items():
  a[k]=len(re.findall(r,s,re.M))
 fs=list(map(float,re.findall(r'Overfull \\[hv]box \(([\d.]+)pt too',s)))
 a.update(overfull=len(fs),over_2pt=sum(v>2 for v in fs),max_pt=max(fs,default=0))
 if t=='complete':
  a['defIff']='OLP-COMPLETE-TAG-defIff=TRUE' in s
  assert a['defIff']
  cv=next(src.glob('*-ps*coverage*.csv'))
  a['coverage']=len(set(l.split(',')[1].strip() for l in cv.read_text().splitlines()[1:] if ',' in l))
  assert a['coverage']==722
 lk=p.with_suffix('.olp-links.json.gz')
 with gzip.open(lk,'rt') as f:j=json.load(f)
 assert j['source_xdv_sha256']==a['xdv_sha256'] and j['final_pdf_sha256']==a['pdf_sha256']
 a['olp_links']=j['status']=='pass' and j['plan']['all_glyphs_covered_and_foreign_ink_disjoint'] and not j['plan']['unresolved']
 a['rectangles']=len(j['plan']['proposed_rectangles'])
 a['audit_sha256']=digest(lk)
 d.mkdir(parents=True,exist_ok=True);renders=d/'view';renders.mkdir(exist_ok=True)
 if (d/p.name).exists():assert digest(d/p.name)==a['pdf_sha256']
 shutil.copyfile(p,d/p.name);(d/log.name).write_text(redact(s))
 a['saved_log_sha256']=digest(d/log.name)
 for name in ['console']:
  text=(base/name).read_text(errors='replace')
  (d/(name+'.log')).write_text(redact(text))
 a['notdef']=a['raw_markers']=a['empty_pages']=0
 with fitz.open(p) as doc,(d/'PAGE_HEALTH.tsv').open('w') as f:
  a['pages']=len(doc)
  assert len(j['all_marked_page_relations'])==len(doc)
  w=csv.writer(f,delimiter='\t');w.writerow(['page','glyphs','notdef','raw_markers','links','ink_pixels','render_dpi','image_sha256','plain_rgb108_sha256'])
  for i,pg in enumerate(doc,1):
   words=pg.get_text();chs=[c for s in pg.get_texttrace() for c in s['chars']]
   nd=sum(c[1]==0 for c in chs)
   hits=re.findall(r'\budf\b|-NoValue-|!!(?:[a-zA-Z]*\{|\w+\})|(?<!\w)![A-Z](?:\b|_\d)|\\(?:olimport|printtoken|ollabel|olref|begin\{|end\{)|\ufffd',words)
   a['raw_markers']+=len(hits);a['notdef']+=nd
   im=pg.get_pixmap(dpi=dpi,alpha=False)
   target=renders/f'{i:04d}.png';im.save(target)
   ink=im.width*im.height-im.samples.count(b'\xff\xff\xff')
   a['empty_pages']+=ink==0 or (not words.strip() and not pg.get_images() and not pg.get_drawings())
   proof=j['all_marked_page_relations'][i-1]
   assert all(proof[k] for k in ['every_RGB_byte_equal','every_text_and_texttrace_field_equal','all_original_link_records_equal'])
   w.writerow([i,len(chs),nd,len(hits),len(pg.get_links()),ink,dpi,digest(target),proof['RGB_sha256']])
 a['automatic_gate']=a['olp_links'] and not any(a[k] for k in ['tex_errors','missing_character','undefined_ref','undefined_citation','duplicate_label','over_2pt','notdef','raw_markers','empty_pages'])
 (d/'GATES.json').write_text(json.dumps(a,indent=2)+'\n')
 print(t,{k:v for k,v in a.items() if not k.endswith('sha256')})
def observations(t):
 p,base,d=pdfpaths(t);ph=digest(d/p.name)
 notes=list(csv.reader(sys.stdin,delimiter='\t'))
 with (d/'PAGE_HEALTH.tsv').open() as f: health=list(csv.DictReader(f,delimiter='\t'))
 file=out/f'PAGE_RECORDS_{t}.tsv'
 existed=file.exists()
 seen=set()
 if existed:seen={int(r['page']) for r in csv.DictReader(file.open(),delimiter='\t')}
 with file.open('a') as f:
  w=csv.writer(f,delimiter='\t')
  if not existed:w.writerow(['edition','pdf','pdf_sha256','page','image_sha256','observations','verdict'])
  for pg,note,verdict in notes:
   i=int(pg)
   assert i not in seen and i>0 and verdict in ('pass','fail','finding')
   im=health[i-1]['image_sha256']
   assert im==digest(d/f'view/{i:04d}.png')
   w.writerow(['ps',p.name,ph,i,im,note,verdict]);seen.add(i)
if __name__=='__main__':
 if sys.argv[1]=='note':observations(sys.argv[2])
 else:
  for t in sys.argv[1:]:render(t)
