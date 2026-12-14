# SPDX-License-Identifier: MIT
"""Final release-level integrity checks on this continuation only."""
from events import *
from check_distribution import check
def cutoff():
 meta=Path('depot/en/REPO.json')
 z=obj(meta)
 assert z['head_commit']==z['origin_commit']=='a699128f273f258ed289b7219c29db3a037c4877'
 assert z['branch']=='master' and int(z['commits_ahead_of_origin'])==0
 add('revision-source','shared','accepted English supplied by the coordinator',z['head_commit'],'English REPO.json '+sha(meta)+' and the 13 December production instruction',f"The supplied origin and master values coincide. The archive was assembled at {z['built']}. The dated instruction fixes the edition reference to this same commit.")
 add('revision-remote','shared','look for changes after the accepted cutoff','OpenLogicProject/OpenLogic master','13 December. GitHub commits/master, git/ref/heads/master and the branch commit list did not return readable responses.','The current remote tip could not be independently confirmed here. Neither the supplied dated reference nor the change history establishes any additional commit to list. No later commit was included.','finding')
def release(ed):
 r=R/'releases'/ed
 stage=obj(r/'DRYRUN_SUMMARY.json')
 check(R,ed)
 seen=[]
 for t,x in {**stage['readers'],**stage.get('standalone',{})}.items():
  report=r/f'PAGE_RECORDS_{t}.tsv'
  rs=read(report);pdf=rs[0]['pdf']
  pages=len(rs)
  assert len({z['page']for z in rs})==pages
  is_asset=t.startswith('complete')
  a='The matching PDF is a staged asset.' if is_asset else 'The verified PDF is included only as build evidence.'
  seen.append([ed,t,pdf,x['pdf_sha256'],pages,sha(report),'ship' if is_asset else 'verification'])
  add('volume-page-index-'+t,ed,'distribution image and PDF identity',pdf,f'PAGE_RECORDS_{t}.tsv SHA-256 '+sha(report),f"Compared the retained image digests of all {pages} numbered pages to the files on disk. Each observation in this target is distinct. The PDF has SHA-256 {x['pdf_sha256']}. "+a)
 return seen
if __name__=='__main__':
 if 'cutoff' in sys.argv:cutoff()
 if 'final' in sys.argv:
  rows=[row for lang in ('ps','ar','fa','ar-classical')for row in release(lang)]
  assert len(rows)==17 and sum(z[4]for z in rows)==6998 and sum(z[4]for z in rows if z[-1]=='ship')==4007
  write(D/'FINAL_READERS.tsv','edition target pdf pdf_sha256 physical_pages observations_sha256 use',rows)
  print(len(rows),sum(z[4]for z in rows),sum(z[4]for z in rows if z[-1]=='ship'))
