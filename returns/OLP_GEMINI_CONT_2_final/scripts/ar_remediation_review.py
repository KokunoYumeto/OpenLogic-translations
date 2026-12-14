# SPDX-License-Identifier: MIT
"""Independent review of the Arabic remediation ledger. Run from the workspace root.
Reads original material, candidate and stage evidence. Writes only records/ar/asset_review.
No historical build or publication script is invoked.
"""
from pathlib import Path
from collections import Counter,defaultdict
from hashlib import sha256,file_digest
import re,csv,gzip,ast,json,zipfile,subprocess,os,datetime,sys
B=Path('baseline/ar')
W=Path('work/locale/ar')
L=Path('run/releases/ar')
R=Path('run/records/ar')
O=R/'asset_review'
def digest(p):
 with p.open('rb') as f:return file_digest(f,'sha256').hexdigest()
def h(x):return sha256(x).hexdigest()
def read(p):
 with p.open(encoding='utf-8-sig',newline='')as f:return list(csv.DictReader(f,delimiter='\t'))
def output(name,fields,rr):
 O.mkdir(exist_ok=True)
 with (O/name).open('w',encoding='utf-8',newline='')as f:
  w=csv.writer(f,delimiter='\t',lineterminator='\n')
  w.writerow(fields.split())
  w.writerows(rr)
def normalized(p):return p.read_bytes().replace(b'\r\n',b'\n')
items=read(R/'ASSET_REMEDIATION.tsv')
assert len(items)==len(set(r['path']for r in items))==137
retired={r['path']for r in items if not r['sha256_after']}
legacy=next(ast.literal_eval(stmt.value)for stmt in ast.parse(Path('inputs/ar/package_ar_release.py').read_text()).body if isinstance(stmt,ast.Assign) and getattr(stmt.targets[0],'id','')=='BLOCKING_LEGACY_FILES')
assert len(legacy)==11 and set(legacy)<retired and len(retired)==16
extra=retired-set(legacy)
assert Counter(Path(n).parent.as_posix()for n in extra)=={'expert-review/2026-09-26-final-page-review':4,'epub/2026-09-12-sets':1}
locations=defaultdict(dict)
for z in read(R/'ASSET_LOCATIONS.tsv'):
 assert z['position'] not in locations[z['path']]
 locations[z['path']][z['position']]=(z['before_sha256'],z['after_sha256'])
assert len(locations)==121 and sum(map(len,locations.values()))==12268
new={r['path']:r for r in read(L/'FILE_LIST.tsv')}
delta={r['path']:r for r in read(L/'REPO_DELTA.tsv')}
history={r['member']:r for r in read(R/'asset_preflight/ASSETS.tsv') if r['result']=='fail'}
assert len(history)==141
# Read and compare only matched machine prefixes. No arbitrary substring removal.
# Fold separators to match literal Windows, JSON and portable directory spellings.
prefix=re.compile(r'(?:[A-Z]:[\\/]{1,2}(?:interlanguage-(?:production|task-state)[\\/]{1,2}|Users[\\/]{1,2}[^\\/"\s]+[\\/]{1,2}(?:Documents[\\/]{1,2})?|Program Files[\\/]{1,2}PowerShell[\\/]{1,2}7[\\/]{1,2}|(?=build[\\/]))|/' r'workspace/' r'scratch/[a-f0-9]+/|/' r'root/(?=edit_))')
def pair(path,n,a,b):
 p=Path(path);s=a.decode('utf8');t=b.decode('utf8')
 if p.name=='bussproofs-extra.sty':
  assert n==11 and re.fullmatch(r'%% Copyright \(C\) 2019 by Richard Zach <[^<>\s]+@[^<>\s]+>',s.rstrip('\r\n'))
  assert s.split(' <',1)[0]==t.rstrip('\r\n')
  return 'contact removed from existing copyright line'
 if p.name=='publish_arabic_review_359_github_20260927.py':
  assert re.sub(r'(GIT_(?:AUTHOR|COMMITTER)_EMAIL)="[^"]+@[^"]+"',r'\1=os.environ["\1"]',s)==t
  return 'author or committer email obtained from environment'
 if p.suffix=='.py' and 'not in raw' in s:
  assert ast.dump(ast.parse((B/path).read_text()))==ast.dump(ast.parse((W/path).read_text()))
  return 'unchanged Python byte-literal test'
 if p.name=='PUBLIC_PATH_SANITIZATION_SCREEN.md':
  assert 'Users'in s and n in (3,7)
  assert t.strip()=={3:'استُبدلت صيغتا مسار مجلّد المستخدم في تقارير LOG وFLS',7:'مجلّدات المستخدمين داخل ملفات الحزمة العامة.'}[n]
  assert s.rstrip().endswith(('في تقارير LOG وFLS','داخل ملفات الحزمة العامة.'))
  return 'two profile examples described in Arabic'
 if p.name=='PUBLIC_PATH_SANITIZATION_RECEIPT.json':
  assert re.sub('"[A-Z]:[^"]+ -> <USER_HOME>"','"two Windows profile spellings -> <USER_HOME>"',s)==t
  return 'profile example replaced with description'
 if p.name.startswith('OLP0021_')and ('upstream-openlogic/'in s or '"/'+chr(92)+'source'in s):
  corrected=s.replace('upstream-openlogic/'+chr(92)+'content','english'+chr(92)*2+'content').replace('"/'+chr(92)+'source','".'+chr(92)*2+'source')
  if corrected==t:
   other=B/'expert-review/2026-09-07/supplement-16-choices'/path
   assert other.read_bytes().splitlines()[n-1]==b.rstrip(b'\r\n')
   return 'malformed path agrees with dated independent witness'
 assert prefix.sub('',s)==t,(path,n)
 return 'path prefix only'
def compare(path):
 p,q=B/path,W/path
 counts=Counter()
 positions=locations[path]
 if p.suffix=='.log':
  a,b=p.read_bytes(),q.read_bytes()
  assert positions=={'wrapped font list':(h(a),h(b))}
  unwrap=lambda x:x.replace(b'\r',b'').replace(b'\n',b'')
  old=unwrap(a)
  mask=rb'[A-Z]:[\\/]Users[\\/](?:user|<USER>)'
  assert re.sub(mask,b'<USER_HOME>',old)==unwrap(b)
  counts['wrapped profile prefixes']=len(re.findall(mask,old))
  return len(a.splitlines()),counts
 reader=gzip.open if p.suffix=='.gz' else open
 seen={}
 lines=0
 with reader(p,'rb')as f,reader(q,'rb')as g:
  for lines,(a,b)in enumerate(zip(f,g,strict=True),1):
   if a==b:continue
   assert positions.get(str(lines))==(h(a),h(b)),(path,lines)
   seen[str(lines)]=(h(a),h(b))
   counts[pair(path,lines,a,b)]+=1
 assert seen==positions
 if p.suffix=='.py':ast.parse(q.read_text('utf-8-sig'))
 if p.suffix=='.json':json.loads(q.read_text('utf-8-sig'))
 return lines,counts
def retirement(path):
 p=B/path; row=history[path]
 reason='packager exclusion' if path in legacy else 'historical supplement'
 if p.suffix=='.pdf':
  doc=subprocess.check_output(['pdfinfo','-isodates',str(p)],env={**os.environ,'LC_ALL':'C','TZ':'UTC'}).decode()
  pages=int(re.search(r'^Pages:\s+(\d+)',doc,re.M)[1])
  day=re.search(r'^CreationDate:\s+(\d+-\d+-\d+)',doc,re.M)[1]
  assert pages==int(row['pdf_pages']) and day<'2026-10-01'
  return [reason,'PDF creation metadata',day,pages,0,0,0]
 assert p.suffix=='.zip'
 with zipfile.ZipFile(p)as z:
  assert z.testzip()is None
  members=[x for x in z.infolist() if not x.is_dir()]
  assert len(members)==int(row['children'])
  dates={datetime.date(*x.date_time[:3]).isoformat()for x in members}
  assert len(dates)==1 and max(dates)<'2026-10-01'
  lic=[i for i in members if Path(i.filename).name.lower()in ('license.md','license.txt','license')]
  for info in lic:
   with z.open(info)as f:assert f.read().replace(b'\r\n',b'\n')==normalized(W/'LICENSE.md')
  return [reason,'ZIP member timestamps',max(dates),0,len(members),sum(i.filename.endswith('.tex')for i in members),len(lic)]
def dependency(p):
 if p.startswith('build/'):
  label=Path(p).name
  if label in ('BUILD_SCREEN.ps1','BUILD.ps1'):
   assert 'Destination = Join-Path $releaseRoot'in (W/p).read_text('utf-8-sig')
   return 'Legacy staged output destination'
  if label=='BUILD_COMPLETE_DUAL_NOTATION_REQUIREMENTS.md':return 'Listed under the two release outputs of the earlier dual-notation route'
  if label=='BUILD_DUAL_NOTATION_INNER.ps1':return 'Previous assembly profile uses the old reader filename under its chosen output directory'
  if label.startswith('package_'):
   assert re.search(r'ZipFile\((?:ZIP|ARCHIVE|SOURCE_ZIP), "w"',(W/p).read_text('utf-8-sig'))
   return 'September packaging script writes this ZIP before reopening it'
  if label=='replay_corrected_review_20260930.py':return 'September 30 cold replay consumes the September review bundle'
  if label=='publish_corrected_review_20260930.py':return 'September 30 publication routine requires a historical review ZIP. Its reader filenames refer to another output directory'
  if label=='render_arabic_priority_guide_20260926.py':return 'Same reader names in a separate September 22 directory'
 if p.startswith(('04_','08_','epub/')):return 'Previous release checksum manifest'
 if p=='RELEASE_NOTES_COMPLETE_DUAL_NOTATION.md':return 'September 3 dual-notation release notes'
 if p.startswith('evidence/'):return 'Earlier publication evidence or archived driver'
 if p.startswith('expert-review/2026-09-26-final-page-review/'):return 'September review index, receipt or hashes'
 if p.startswith('output/pdf/complete-722-v1/'):return 'Legacy dual-notation assembly, reproducibility record or hashes'
 raise ValueError('Unclassified link to retired material in '+p)
names={Path(p).name.lower().encode():p for p in retired}
assert len(names)==len(retired)
# Fixed-string byte search includes compressed records without loading archives into memory.
pattern=re.compile(b'|'.join(re.escape(k)for k in names))
def find(f):
 tail=b'';res=Counter();limit=max(map(len,names))
 while chunk:=f.read(1024*1024):
  sample=tail+chunk.lower()
  if any(k in sample for k in (b'openlogic_ar_',b'90-arabic-',b'review_',b'openlogic-arabic-sets-')):
   res.update(names[m[0]]for m in pattern.finditer(sample) if m.end()>len(tail))
  tail=sample[-limit:]
 return res
def matches(p):
 if p.suffix=='.epub':
  c=Counter()
  with zipfile.ZipFile(p)as z:
   for item in z.infolist():
    if not item.is_dir():
     with z.open(item)as f:c.update(find(f))
  return c
 with (gzip.open(p,'rb')if p.suffix=='.gz'else p.open('rb'))as f:return find(f)
def check_recorders():
 recorders=[]
 for t in ('complete','complete_machrek','debug','sets','basics'):
  root=Path('ar_standalone'if t in ('sets','basics')else'arproofs')/t/'locale/ar'
  p,=list(root.glob('content/sets-functions-relations/sets/'+t+'-ar.fls')if t in ('sets','basics')else root.glob('open-logic-*-ar.fls'))
  data=p.read_bytes()
  inputs=[x for x in data.splitlines()if x.startswith(b'INPUT ')]
  assert inputs and not any(pattern.search(x.lower()) for x in inputs)
  assert h(data)==digest(p), 'The job is running. Refresh its recorder after the final pass.'
  recorders.append([t,len(inputs),h(data)])
 output('BUILD_INPUTS.tsv','job recorded_inputs recorder_sha256',recorders)
 print('No reference to retired material in',sum(n for t,n,h0 in recorders),'input lines across',len(recorders),'jobs')
def run():
 changed=[];old=[];counts=Counter()
 for i,r in enumerate(items,1):
  p=r['path']
  bef,after=r['sha256_before'],r['sha256_after']
  assert digest(B/p)==digest(Path('trees/ar')/p)==history[p]['sha256']==delta[p]['sha256_before']==bef
  assert delta[p]['sha256_after']==after==new.get(p,{}).get('sha256','')
  if after:
   assert digest(W/p)==digest(L/'repo'/p)==after and delta[p]['change']=='modified'
   assert not p.startswith(('content/','photocredits/','fonts/','include/')) and Path(p).suffix!='.tex'
   n,c=compare(p)
   counts.update(c)
   changed.append([i,p,n,len(locations[p]),', '.join(k+' ('+str(v)+')'for k,v in sorted(c.items())),bef,after])
  else:
   assert not (W/p).exists() and not (L/'repo'/p).exists() and delta[p]['change']=='deleted'
   old.append([i,p,*retirement(p),bef])
 assert len(changed)==121 and len(old)==16
 assert counts['malformed path agrees with dated independent witness']==14
 assert sum(r[-2]for r in old)==5
 assert normalized(W/'LICENSE.md')==normalized(B/'LICENSE.md')
 assert digest(W/'LICENSE.md')==new['LICENSE.md']['sha256']
 for r in read(W/'STATUS.tsv'):
  assert digest(W/r['path'])==r['translation_sha256']==new[r['path']]['sha256']
 assert len(read(W/'STATUS.tsv'))==722
 refs=[]
 for p in sorted(new):
  hits=matches(W/p)
  if hits:refs.append([p,sum(hits.values()),' '.join(str(i)for i,row in enumerate(items,1)if row['path']in hits),dependency(p)])
 assert len(refs)==39
 check_recorders()
 for f in ['README.md','README.en.md','CONTRIBUTING.md','Makefile','latexmkrc','tools/update_coverage.py']:
  assert not matches(W/f)
  for link in re.findall(r'\]\(([^)]+)\)',(W/f).read_text('utf-8-sig')if f.endswith('.md')else''):
   if not link.startswith(('https:','http:','#')):assert (W/link.split('#')[0]).is_file(),(f,link)
 def publication(p):
  references=matches(p)
  if not references:return
  for text in p.read_bytes().splitlines():
   if pattern.search(text.lower()):
    assert b'3fb1de48cf72' in text and b'September' in text and b'](' not in text and b'90-ARABIC-REVIEW-COMPLETE-SOURCE.zip' in text
 for f in ('stage_ar.py','release_ar.py','hub_ar.py','poststage.py'):
  publication(Path('run/scripts/ar')/f)
 for f in ('RELEASE_NOTES.md','COMMIT_MESSAGE.txt','RELEASE_DOSSIER.md'):
  if (L/f).exists():publication(L/f)
 output('MODIFICATIONS.tsv','entry path original_lines touched_positions result sha256_before sha256_after',changed)
 output('RETIREMENTS.tsv','entry path basis date_source embedded_date pages members tex_members matching_license_copies sha256',old)
 output('REFERENCES.tsv','path hits remediation_rows classification',refs)
 print(len(new),'candidate files reviewed,',len(refs),'references by file,',sum(q[1]for q in refs),'matches')
 print(len(old),'retirements with',sum(r[6]for r in old),'legacy ZIP entries')
 print(sum(r[2]for r in changed),'lines checked across',len(changed),'files',dict(counts))
if __name__=='__main__':
 assert sys.argv[1:]in ([],['--refresh-inputs'])
 if sys.argv[1:]:check_recorders()
 else:run()
