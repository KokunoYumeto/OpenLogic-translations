# SPDX-License-Identifier: MIT
"""Bind the changed passages and registered errata to the final sources without disturbing historical CHECK_EVENTS."""
import sys,csv,hashlib,json,shutil
from pathlib import Path
sys.path.insert(0,'run/scripts/ps')
from edits import read, dump, root, original, digest, EN, D
import credits
L=Path('run/releases/ps')
cp=Path('cp/releases/ps')
table='PROPOSED_CORRECTIONS_CARRIED.tsv'
assert (L/'repo'/table).is_file()
if __name__=='__main__':shutil.copyfile(L/'repo'/table,root/table)
def write(p,rows):
 dump(p,list(rows[0]),[list(r.values())for r in rows])
def sha(b):return hashlib.sha256(b).hexdigest()
def fragment(f,span):
 i,*k=map(int,span.split('-'));end=k[0] if k else i
 a=f.read_text(encoding='utf-8-sig').splitlines()[i-1:end]
 assert len(a)==end-i+1
 return '\n'.join(a)
def carry():
 rows=read(root/table)
 edits=read(D/'proposals/CARRIED_EDITS.tsv')
 assert len(rows)==len(edits)>0 and len({r['file_and_line']for r in rows})==len(rows)
 for a,b in zip(rows,edits,strict=True):
  assert a['file_and_line']==b['file']+':'+b['ps_lines'] and a['proposal']==b['proposal']
  for locale,key,tree in [('ps','edition_rendering',root),('en','english_a699128f',EN)]:
   v=fragment(tree/b['file'],b[locale+'_lines'])
   assert v.count(a[key])==1 and sha(a[key].encode())==b[locale+'_sha256'] and a[key].count('$')%2==0
 return rows
def update_docs():
 rows=carry()
 num=str(len(rows));psnum=num.translate(str.maketrans('0123456789','۰۱۲۳۴۵۶۷۸۹'))
 newps=f'د انګرېزي متن {psnum} وړانديز شوي سمونونه چې لا د اصلي پروژې تر کتنې لاندې دي، په `PROPOSED_CORRECTIONS_CARRIED.tsv` کښې لست شوي دي۔'
 newen=f'The {num} proposed corrections to the English still under upstream review are listed in `PROPOSED_CORRECTIONS_CARRIED.tsv`.'
 docs=read(Path('cp/records/ps/attribution/DOCUMENTS.tsv'))
 for r in docs:
  n=r['file'];p=root/n;raw=(cp/'repo'/n).read_bytes()
  assert sha(raw)==r['final_sha256']
  for old,new in [('هغه وړانديزونه چې لا په اصلي متن کښې نۀ دي منل شوي، په دې نسخه کښې نشته۔',newps),('No unmerged proposal is included.',newen),('and excludes unmerged proposals.', 'and retains the corrections listed in [the proposal register](PROPOSED_CORRECTIONS_CARRIED.tsv).')]:
   raw=raw.replace(old.encode(),new.encode())
  if n in ('CONTRIBUTING.md','README.md','README.en.md'): assert newen.encode() in raw
  if n in ('README.md','CONTRIBUTING.md'): assert newps.encode() in raw
  p.write_bytes(raw);r['final_sha256']=digest(p)
 write(D/'attribution/DOCUMENTS.tsv',docs)
 report=json.loads((D/'attribution/SUMMARY.json').read_text())
 report.update(credits.sweep({r['file'] for r in docs}))
 (D/'attribution/SUMMARY.json').write_text(json.dumps(report,indent=2)+'\n')
 print('Current sweep',report['current_text_files'],'residual',report['residual_hits'])
def update_refs():
 src=D/'hunks/PASSAGE_FILES.tsv';files=read(src)
 changed={x['path']:x for x in read(D/'TEXT_CHANGES.tsv')}
 for r in files:
  n=r['edition_file'];p=root/n
  if r['edition_SHA256']==digest(p):continue
  assert changed[n]['cp09_sha256']==r['edition_SHA256'] and changed[n]['current_sha256']==digest(p)
  r['edition_SHA256']=digest(p)
 write(src,files)
 src='cp/records/ps/'
 out=[]
 preasons={'483-66':'The translated function still has a range, وتلو سېټ at lines 42–43. The alternative target set does not occur there.',
 '484-54':'The numbered representatives are in math, followed by the words او داسې نور outside it. The last change is the delimiter correction of #484, entry 8 of the release register.'}
 sreasons={'148':'Lines 93–104 end the output at the underbrace. The extra infinite suffix is absent, in agreement with 472-51.',
 '206':'The theorem allows a partial function. The proof at line 35 uses the unqualified computable function, as confirmed by 475-01.',
 '428':'The ordered-field test at lines 129–133 follows the ordered-ring requirement directly. The extra nontriviality test is absent as in 472-05.',
 '558':'The proof takes the largest index at line 198. There is no preliminary empty-case argument. Compare 473-13.',
 '810':'The earlier revision to هدف سېټ was reversed. Lines 42–43 say وتلو سېټ for range, matching the source phrase at 483-66.',
 '1320':'Each new-prefix rule still yields one prefix. The last sentence separately gives the open-complete-branch outcome retained as ES-FORM-13-12.',
 '1321':'The first line of this span closes the retained ES-FORM-13-12 outcome. The later search paragraph still says complete tableau, as restored by ps-1457.'}
 for sub,ind,passages,k,reasons in [('proposals','OPEN_PR_HUNKS_ps','OPEN_PR_PASSAGES_ps','hunk',preasons),('sync','PROPAGATION','PASSAGES','row',sreasons)]:
  a=Path(sub)/(ind+'.tsv');b=Path(sub)/(passages+'.tsv')
  rs=read(Path(src)/a);ps={r[k]:r for r in read(Path(src)/b)}
  for r in rs:
   i=r[k];p=ps[i];n=r['file'];span=r['pashto_lines']
   if i in reasons:r['reason']=reasons[i]
   if i=='484-54':r['result']='carried proposal'
   if n not in changed or not span:continue
   old=(cp/'repo'/n if (cp/'repo'/n).is_file() else original/n)
   before=fragment(old,span);after=fragment(root/n,span)
   assert before==json.loads(p['pashto'])
   if before==after:continue
   p['pashto']=json.dumps(after,ensure_ascii=False)
   if 'pashto_sha256'in r:r['pashto_sha256']=sha(after.encode())
   out.append([ind,i,n,span,sha(before.encode()),sha(after.encode()),changed[n]['repairs'],r['reason']])
  write(D/a,rs);write(D/b,list(ps.values()))
  if sub=='sync':write(D/'sync/UNCLEAR.tsv',[x for x in rs if x['triage']=='UNCLEAR'])
 dump(D/'REFRESHED_SPANS.tsv','register key file lines previous_sha256 release_sha256 repairs reason'.split(),out)
 print(len(out),'rebound excerpts')
if __name__=='__main__':
 update_docs();update_refs()
