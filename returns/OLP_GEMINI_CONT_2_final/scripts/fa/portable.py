# SPDX-License-Identifier: MIT
"""Repair relative references and historical public evidence. No live typography change."""
from fa_asset import a
from events import *
from zipfile import ZipFile
import re,shutil,copy
d=D/'fa';b=Path('trees/fa');t=Path('work/locale/fa')
def scrub(data):
 s=data.decode()
 pattern=''.join(c+r'(?:\r?\n)?'for c in ['C',':','[/\\\\]','U','s','e','r','s','[/\\\\]'])
 s=re.sub(pattern+r'(?:<USER>|u(?:\r?\n)?s(?:\r?\n)?e(?:\r?\n)?r)','<USER_HOME>',s)
 return s.encode()
def archive(src,dst,targets):
 with ZipFile(src) as z,ZipFile(dst,'w') as y:
  for r in z.infolist():
   info=copy.copy(r)
   if r.filename in targets:
    x=z.read(r);v=scrub(x);assert x!=v
    y.writestr(info,v)
   else:
    with z.open(r) as i,y.open(info,'w') as o:shutil.copyfileobj(i,o)
 with ZipFile(src) as z,ZipFile(dst) as y:
  assert z.namelist()==y.namelist()
  assert {p.filename for p in z.infolist() if p.CRC!=y.getinfo(p.filename).CRC}==set(targets)
  assert not y.testzip()
def clean(n,data):
 s=data.decode()
 if n.endswith('.sty'):
  assert 'Copyright' in s
  return re.sub(r'\s*<>','',a.MAIL.sub('',s)).encode(),'Remove the contact address on line 11 of the vendor style. Retain the holder and all TeX code.'
 if n.endswith('.log'):return scrub(data),'Replace wrapped profile prefixes in the historical '+Path(n).stem+' log with the home marker.'
 if n.endswith('.json'):
  x=json.loads(s);paths=[]
  def visit(x):
   if type(x)==dict:
    for k,v in x.items():
     if k=='path' and re.match(r'^[A-Z]:',v):paths.append(v)
     else:visit(v)
   elif type(x)==list:
    for v in x:visit(v)
  visit(x)
  for v in paths:s=s.replace(json.dumps(v),json.dumps(v.split(chr(92))[-1]))
  json.loads(s)
  return s.encode(),f'Keep the {len(paths)} comparison PDF and inspection PNG names in the parity audit without the original profile folders.'
 if n.endswith('.ps1'):
  return re.sub(r'[A-Z]:\\(?=path with spaces)','',s).encode(),'Test quoting of a space and a trailing backslash in a relative path. The test still expects two final backslashes.'
 if n.endswith('.py'):
  s=re.sub(r'[A-Za-z]:/interlanguage-(?:production|task-state)/','',s)
  compile(s,n,'exec')
  return s.encode(),'Resolve the archival '+Path(n).stem+' audit inputs from the matching project folders under the working directory.'
 s=re.sub(r'[A-Z]:[/\\]interlanguage-production[/\\]openlogic-farsi-standalone[/\\]repo[/\\](?:00_control/)?','',s)
 return s.encode(),('Show all three Python commands relative to the checkout.' if n.endswith('.md') else 'Load the '+Path(n).stem+' probe dependencies from the repository root.')
def update():
 paths=collections.defaultdict(set)
 for r in read(d/'asset_preflight/HITS.tsv'):
  if r['category']=='record_doi' or r['member'].endswith('.ttf'):continue
  n,_,sub=r['member'].partition('!');paths[n].add(sub)
 rows=[]
 for n,subs in sorted(paths.items()):
  if n.endswith('.zip'):
   archive(b/n,t/n,subs)
   reason='Redact wrapped profile roots in '+', '.join(sorted(subs))+'. The other archived members retain their original CRC.'
  else:
   data,reason=clean(n,(b/n).read_bytes())
   (t/n).write_bytes(data)
  assert sha(b/n)!=sha(t/n),n
  rows.append([n,sha(b/n),sha(t/n),reason])
 write(d/'PORTABLE.tsv','path before after reason',rows)
 print(len(rows),'portable paths')
if __name__=='__main__':update()
