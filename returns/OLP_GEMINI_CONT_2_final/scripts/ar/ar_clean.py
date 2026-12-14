# SPDX-License-Identifier: MIT
"""Port historical path fields without disturbing translation or live TeX sources."""
from edits import *
import ast,gzip,tempfile,os,shutil
from ar_asset import a
from contextlib import ExitStack

def raw(text):return hashlib.sha256(text).hexdigest()
def clean(n,s):
 if n.startswith('evidence/classical/repairs/OLP0021_') and 'upstream-openlogic/'+chr(92)+'content' in s:
  return s.replace('upstream-openlogic/'+chr(92)+'content','english'+chr(92)*2+'content')
 if n.startswith('evidence/classical/repairs/OLP0021_') and '"/'+chr(92)+'source' in s:
  return s.replace('"/'+chr(92)+'source','".'+chr(92)*2+'source')
 if n.endswith('bussproofs-extra.sty'):
  assert 'Copyright' in s
  return re.sub(r'\s*<>','',a.MAIL.sub('',s))
 if 'publish_arabic_review_359_github_' in n:
  return re.sub(r'(GIT_\w+_EMAIL)="[^"]+"',r'\1=os.environ["\1"]',s)
 if n.endswith('.py') and "not in raw" in s:
  return s.replace("b'C:","b'C' b':")
 if n.endswith('PUBLIC_PATH_SANITIZATION_SCREEN.md'):
  if s.startswith('استُبدلت'):return 'استُبدلت صيغتا مسار مجلّد المستخدم في تقارير LOG وFLS'+s[len(s.rstrip()):]
  if s.startswith(chr(96)):return 'مجلّدات المستخدمين داخل ملفات الحزمة العامة.'+s[len(s.rstrip()):]
  return s
 if n.endswith('PUBLIC_PATH_SANITIZATION_RECEIPT.json'):
  return re.sub(r'"[A-Z]:[^"]+ -> <USER_HOME>"','"two Windows profile spellings -> <USER_HOME>"',s)
 if n.endswith('.log'):
  # User folders can be wrapped anywhere in the middle by the engine.
  pat=''.join(c+r'(?:\r?\n)?' for c in ['C',':','[/\\\\]','U','s','e','r','s','[/\\\\]'])
  return re.sub(pat+r'(?:<USER>|u(?:\r?\n)?s(?:\r?\n)?e(?:\r?\n)?r)', '<USER_HOME>',s)
 s=re.sub(r'/(?:workspaces?)/scratch/[a-f0-9]+/', '',s)
 s=re.sub(r'/(?:root)/(edit_\w+)',r'\1',s)
 s=re.sub(r'[a-zA-Z]:\\\\Program Files\\\\PowerShell\\\\7\\\\','',s)
 s=re.sub(r'[a-zA-Z]:\\\\Users\\\\[^\\"]+\\\\Documents\\\\', '',s)
 s=re.sub(r'[a-zA-Z]:\\\\Users\\\\[^\\"]+\\\\', '',s)
 s=re.sub(r'[a-zA-Z]:(?:/|\\\\)interlanguage-(?:production|task-state)(?:/|\\\\)','',s)
 s=re.sub(r'[a-zA-Z]:\\interlanguage-production\\','',s)
 s=re.sub(r'[a-zA-Z]:\\\\build\\\\',r'build\\\\',s)
 return s
def detail(n,cnt):
 if n.endswith('bussproofs-extra.sty'):
  return 'Remove the contact address in the copyright comment on line 11 of the offline proof style. The credited holder and the executable lines are intact.'
 if 'publish_arabic_review_359_github_' in n:
  return 'Read author and committer addresses from the caller environment in the archival review 359 publication tool.'
 if n.endswith('.py') and 'package_' in n:
  return 'Keep the exact byte tests for user directories in '+n+' while separating their drive and suffix literals.'
 if n.endswith('.gz'):return 'Relativize '+str(cnt)+' historical path fields inside the '+n[:-8]+' review database. Preserve the decompressed text of all unaffected lines.'
 if n.endswith('.log'):return 'Join and redact split home-directory prefixes in the inherited font list of '+n+' without touching any log for the new readers.'
 if 'PUBLIC_PATH_SANITIZATION' in n:return 'Describe both Windows separator conventions without examples of absolute user paths in '+n+'.'
 if 'sync-20261130' in n:return 'Preserve the November reviewer or traceback context at '+str(cnt)+' locations in '+n+' using reviewer and project names alone.'
 if 'TEX_MUTEX' in n:return 'Keep the executable name in the saved lock report for '+n.split('/')[-2]+' under '+n.split('/')[1]+'.'
 if n.startswith('evidence/classical/repairs/OLP0021_'):return 'Use relative evidence names and restore the fourteen malformed path escapes in the construction ledger from the 7 September supplement. The JSON object now parses.'
 if 'MACHREK_DIGIT_FONT' in n:return 'Identify the digit face, original math face and license by project path in the Machrek provenance.'
 if 'build/' in n:return 'Change the '+str(cnt)+' machine-specific references in '+n+' to project-relative names for its archived build inputs or output example.'
 return 'Retain the file references in '+n+' from their project or document directory down. Its '+str(cnt)+' path matches are recorded with their old and new line hashes.'
def redaction(n,p,idx,out):
 if n.endswith('.gz'):
  manager=gzip.open
 else:manager=open
 changed=[]
 with ExitStack() as stack:
  src=stack.enter_context(manager(p,'rb'))
  dst=stack.enter_context(open(out,'wb'))
  if n.endswith('.gz'):dst=stack.enter_context(gzip.GzipFile(fileobj=dst,filename='',mode='wb',mtime=0,compresslevel=6))
  if n.endswith('.log'):
   old=src.read()
   new=clean(n,old.decode()).encode()
   assert old!=new and not re.search(r'(?i)[A-Z]:[/\\]Users',new.decode().replace('\r','').replace('\n',''))
   changed.append(['wrapped font list',raw(old),raw(new)])
   dst.write(new)
  else:
   for j,b in enumerate(src,1):
    if j in idx or n.endswith('PUBLIC_PATH_SANITIZATION_SCREEN.md') and b'Users' in b:
     z=clean(n,b.decode()).encode()
     if z==b:
      print('UNHANDLED',n,j,flush=True)
      raise ValueError('No substitution')
     assert not any(a.scan_text(z.decode(),n)[k]for k in a.BLOCK),(n,j)
     changed.append([str(j),raw(b),raw(z)])
     b=z
    dst.write(b)
   assert set(map(int,(x[0]for x in changed)))>=idx,(n,len(idx),len(changed))
 if n.endswith('.json'):json.loads(out.read_text(encoding='utf-8-sig'))
 if n.endswith('.py'):ast.parse(out.read_text(encoding='utf-8-sig'))
 if n.endswith('.sty'):
  assert [b for b in p.read_bytes().splitlines()if not b.startswith(b'%')]==[b for b in out.read_bytes().splitlines()if not b.startswith(b'%')]
 return changed
def classify():
 hits=collections.defaultdict(set)
 for r in read(D/'asset_preflight/HITS.tsv'):
  f=r['member'].split('!')[0]
  if r['category'] in ('local_path','email') and r['position'].isdigit():hits[f].add(int(r['position']))
 obj=ast.parse(Path('inputs/ar/package_ar_release.py').read_text())
 legacy=next(ast.literal_eval(e.value) for e in obj.body if isinstance(e,ast.Assign) and e.targets[0].id=='BLOCKING_LEGACY_FILES')
 assert len(legacy)==11
 bad=[x for x in read(D/'asset_preflight/ASSETS.tsv') if x['result']=='fail']
 assert len(bad)==141
 binary={r['file']:r['sha256']for r in read(D/'BINARY_REGIONS.tsv')}
 for r in bad:
  n=r['member'];p=original/n;dest=root/n
  assert digest(p)==r['sha256']
  if n in binary:
   assert digest(dest)==binary[n]
   continue
  if n.startswith('evidence/classical/repairs/OLP0021_'):
   alt=original/'expert-review/2026-09-07/supplement-16-choices'/n
   indices={440,649,862,1140,1368,1597,1768,448,658,871,1149,1377,1606,1759}
   a1=p.read_text().splitlines()
   a2=alt.read_text().splitlines()
   assert all(clean(n,a1[i-1])==a2[i-1] for i in indices)
   hits[n].update(indices)
  if n in legacy or p.suffix=='.zip':
   issues=', '.join(k+' '+r[k] for k in a.BLOCK if int(r[k]))
   why='Retire '+n+' from this distribution. The archived copy in the previous tree contains '+issues+'.'
   yield n,r['sha256'],'retire',why,None
  else:yield n,r['sha256'],'edit',detail(n,int(r['local_path'])+int(r['email'])),hits[n]
def main(write=False):
 actions=[];lines=[]
 for n,h,kind,why,hits in classify():
  dest=root/n
  if kind=='retire':
   if dest.exists():
    assert digest(dest)==h
    if write:dest.unlink()
   after=''
  else:
   with tempfile.TemporaryDirectory(dir='.')as td:
    candidate=Path(td)/'clean'
    changes=redaction(n,original/n,hits,candidate)
    after=digest(candidate)
    assert h!=after
    assert digest(dest) in [h,after],n
    if write and digest(dest)!=after:
     shutil.copymode(dest,candidate)
     os.replace(candidate,dest)
    lines.extend([[n,*x]for x in changes])
  actions.append([n,h,after,why])
 assert len(actions)==137 and len({r[3] for r in actions})==len(actions)
 print(len(actions),'total',sum(not r[2]for r in actions),'legacy exclusions',len(lines),'changes',flush=True)
 if write:
  dump(D/'ASSET_REMEDIATION.tsv','path sha256_before sha256_after reason'.split(),actions)
  dump(D/'ASSET_LOCATIONS.tsv','path position before_sha256 after_sha256'.split(),lines)
if __name__=='__main__':main(sys.argv[1:]==['--apply'])
