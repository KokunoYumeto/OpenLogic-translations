# SPDX-License-Identifier: MIT
"""Replace only the host-specific prefix of each verified historical path. Keep version and filename."""
import re,csv,collections,json,hashlib,zipfile
from pathlib import Path
from ps_asset import a
base=Path('trees/ps');work=Path('work/locale/ps');out=Path('run/records/ps')
targets=collections.defaultdict(dict)
def sha(x):return hashlib.sha256(x).hexdigest()
results=[];formula=[]
for row in csv.DictReader((out/'asset_preflight/HITS.tsv').open(),delimiter='\t'):
 p=row['member']
 if row['category'] not in ['email','local_path']:continue
 if '!' in p:
  f,child=p.split('!')
  s=zipfile.ZipFile(base/f).read(child).decode().splitlines()[int(row['position'])-1]
  assert not a.scan_text(s,p)['local_path']
  expr=re.search(r'[xz]:\\(?:chi\b|psi_1\b|dots\b)',s)
  assert expr is not None
  formula.append([p,row['position'],sha(s.encode()),r'\('+expr[0]+r'\)'])
  continue
 targets[p][int(row['position'])]=row['category']
assert len(formula)==7
for f,ns in targets.items():
 original=(base/f).read_bytes()
 if f.startswith('upstream/'):original=(Path('trees/en')/f[9:]).read_bytes()
 lines=original.splitlines(keepends=True)
 records=[]
 for n,kind in sorted(ns.items()):
  body=lines[n-1];s=body.decode()
  if kind=='email':
   assert f.endswith('bussproofs-extra.sty') and 'Copyright' in s
   z=re.sub(r'\s*<>','',a.MAIL.sub('',s))
   why='Preserve the copyright holder and year without the private contact in the proof style.'
  elif f.endswith('.tex'):
   z=re.sub(r'(?i)[a-z]:/[^/]+/[^/]+/repo/(upstream/)',r'\1',s)
   why='Refer to '+z.split('{')[-1].split('}')[0]+' from the repository root in the archived cumulative driver.'
  elif f.endswith(('.tsv','.md')):
   z=re.sub(r'/(?:workspace|workspaces)/scratch/[a-f0-9]+/work/','work/',s)
   z=re.sub(r'/(?:root)/(edit_\w+)',r'\1',z)
   why='Keep the recorded reviewer label.' if 'edit_' in s else 'Retain the relative tool or snapshot name in the original sync diagnostic.'
  elif f.endswith(('.json','.jsonl')):
   def rel(m):
    parts=m[0].split(chr(92)*2)
    if parts[1]=='Program Files':return parts[-1]
    root=parts.index('repo')+1 if 'repo' in parts else (2 if parts[2]=='openlogic-internationalization' else 3)
    return '/'.join(parts[root:])
   z=re.sub(r'[A-Z]:(?:\\\\[^"\r\n]+)',rel,s)
   key=re.search(r'"([^"]+)":\s*"[^"]+".*',s)
   why='Keep the '+(key[1] if key else 'recorded')+' value relative to its project in the historical '+Path(f).stem+' record.'
  else:raise ValueError(f)
  assert z!=s and not a.scan_text(z,f)[kind],(f,n)
  lines[n-1]=z.encode()
  records.append([f,n,kind,sha(body),sha(lines[n-1]),why])
 new=b''.join(lines)
 if f.endswith('.json'):json.loads(new.decode('utf-8-sig'))
 if f.endswith('.jsonl'):
  for line in new.decode('utf-8-sig').splitlines():
   if line:json.loads(line)
 assert (work/f).read_bytes() in (original,new)
 (work/f).write_bytes(new)
 for r in records:results.append(r+[sha(original),sha(new)])
def dump(p,h,rows):
 with (out/p).open('w') as f:
  w=csv.writer(f,delimiter='\t');w.writerow(h.split());w.writerows(rows)
dump('ASSET_REMEDIATION.tsv','file line category old_line_sha256 new_line_sha256 reason before_sha256 after_sha256',results)
dump('MATH_PATH_TEST.tsv','member line line_sha256 mathematical_term',formula)
print(len(results),'changes',len(targets),'files',len(formula),'historical MathML cases')
