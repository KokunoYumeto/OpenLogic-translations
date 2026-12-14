# SPDX-License-Identifier: MIT
"""Reconstruct the whole candidate inventory from the submitted base and verified edits."""
from edits import *
from delta import files
L=R/'releases/ar'
def delta():
 A,B=files(Path("trees/ar")),files(root)
 before={n:digest(p) for n,p in A.items()};after={n:digest(p) for n,p in B.items()}
 rep=collections.defaultdict(list);clean=collections.defaultdict(list)
 for r in read(R/'REPAIR.tsv'):
  if r['edition']=='ar':rep[r['file']].append(r)
 migration=read(D/'MIGRATION.tsv')
 oldnames={r['staged']:r for r in migration}
 newnames={r['destination']:r for r in migration}
 for n,r in oldnames.items():
  assert before[n]==r['input_sha256'] and digest(original/r['destination'])==r['prepared_sha256']
  if n!=r['destination']:assert n not in after
 meta={r['edition_file']:r['reason'] for r in read(D/'VENDOR.tsv') if r['edition_file']}
 for r in read(D/'TYPOGRAPHY.tsv')+read(D/'ALIAS.tsv'):meta[r['file']]=(meta.get(r['file'],'')+' '+r['reason']).strip()
 meta['STATUS.tsv']='Bind 404 revised translation digests and all 722 status entries to the accepted text. Distinguish earlier unit-level synchronization notes from the current, line-specific correction register.'
 meta['PROPOSED_CORRECTIONS_CARRIED.tsv']='List the 13 surviving edits under review with their English and Arabic passages and proposal identifiers. Preserve the individual decisions for the earlier 955 entries in the evidence.'
 meta['COVERAGE.json']='Regenerate the manifest on the 722 accepted counterparts with all eight native inline subfiles and their current hashes.'
 for r in read(D/'PRINTING.tsv'):meta[r['file']]=(meta.get(r['file'],'')+' '+r['reason']).strip()
 for key in ['CREDIT_EDITS','ASSET_REMEDIATION']:
  q=D/(key+'.tsv')
  if q.exists():
   for z in read(q):
    f=z['path']
    assert z['sha256_before']==digest(original/f)and z['sha256_after']==after.get(f,''),f
    meta[f]=z['reason']
 rows=[];payload=L/'repo';payload.mkdir(parents=True,exist_ok=True)
 for n in sorted(before.keys()|after.keys()):
  old=before.get(n,'');new=after.get(n,'')
  if old==new:continue
  action='deleted' if not new else 'added' if not old else 'modified'
  how=[]
  if n in newnames:
   w=newnames[n]
   how.append(f"Finish the interrupted layout at {n} from {w['staged']} ({w['recovery']}).")
  elif n in oldnames:
   how.append(f"Remove temporary slot {n} once its destination {oldnames[n]['destination']} has been materialized.")
  if n in rep:
   refs=rep[n]
   how.append(refs[0]['reason']+' Recorded in '+', '.join(r['id'] for r in refs)+'.')
  if not how or n in meta:how.append(meta[n])
  reason=" ".join(how)
  rows.append([n,action,old,new,reason])
  if new:
   dst=payload/n;dst.parent.mkdir(parents=True,exist_ok=True)
   if not dst.exists() or digest(dst)!=new:
    import shutil
    shutil.copyfile(B[n],dst)
   before[n]=digest(dst)
  else:del before[n]
 assert before==after
 expected={r[0] for r in rows if r[3]}
 for n,p in files(payload).items():
  if n not in expected:p.unlink()
 assert set(files(payload))==expected
 assert len({r[4] for r in rows})==len(rows)
 dump(L/'REPO_DELTA.tsv','path change sha256_before sha256_after reason'.split(),rows)
 dump(L/'FILE_LIST.tsv','path bytes sha256'.split(),[[n,B[n].stat().st_size,after[n]] for n in sorted(after)])
 (L/'MIGRATION.tsv').write_bytes((D/'MIGRATION.tsv').read_bytes())
 print(len(rows),'delta entries',len(expected),'payload files',len(before),'verified files in reconstructed tree')
if __name__=='__main__':delta()
