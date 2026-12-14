# SPDX-License-Identifier: MIT
"""Compare the working copy to the verified ZIP tree and round-trip the payload in hash space."""
from pathlib import Path
from inputs import digest
from ledger import read,dump,D,R,L
import collections,shutil,json,subprocess
root=Path('work/locale/mr');base=Path('trees/mr')
def files(d):return {str(p.relative_to(d)):p for p in d.rglob('*') if p.is_file() and '.git' not in p.relative_to(d).parts}
def delta():
 a,b=files(base),files(root)
 before={n:digest(p) for n,p in a.items()};after={n:digest(p) for n,p in b.items()}
 rep=collections.defaultdict(list);cleans=collections.defaultdict(list)
 for r in read(R/'REPAIR.tsv'):rep[r['file']].append(r)
 for r in read(D/'ASSET_REMEDIATION.tsv'):cleans[r['file']].append(r)
 meta={'open-logic-debug.tex':'Keep the bottom rule of the first negation frame on the same diagnostic page as the three inferences in section 48.4. The other drivers are unaffected.',
 'BUILD.md':'Document the Python preflight and exact upstream revision metadata. Replace the instruction for an absent native requirements file.',
 'STATUS.tsv':'Recompute every published English and Marathi SHA-256 and bind each of the 722 unit rows to a699128f.',
 'units.jsonl':'Carry the full upstream commit and Git blob IDs, current translation digests and the documented Pro mode for the V2 review.',
 'PROPOSED_CORRECTIONS_CARRIED.tsv':'Retain the expected four-column schema with zero carried proposals following the open-PR audit.',
 'README.md':'Separate the Marathi translator and review roles in both languages and retire the obsolete count of 370 proposals.',
 'README.en.md':'Match the English release description to the November Marathi provenance and current baseline.',
 'CONTRIBUTING.md':'Give contributors the verified revision status and the roles of the original and subsequent reviewers.',
 'COVERAGE.json':'Regenerate the unit inventory from the 722 current source inputs and their import graph.',
 'open-logic-coverage-map.tex':'Regenerate the dispatch map and identifiers for the eight inline subfiles.',
 'include/open-logic-chapter.tex':'Initialize the locale and chapter identifiers before the standalone title is printed. The Sets opening now shows set.',
 'tools/prepare_complete.py':'Correct the historic preparation helper so its generated metadata and revision credit use the documented mode.',
 'olp-edition.toml':'Correct the public Marathi attribution string and distinguish the current PDF and LaTeX assets from previous HTML, EPUB and historical catalogue data.',
 'releases/foundations-v0.2/openlogic-mr-foundations-editable-sources.zip':'Exclude the duplicate foundations source bundle from this release. Its embedded proof-tree style carries a personal contact address.',
 'releases/sets-v0.1/openlogic-mr-sets-editable-sources.zip':'The historic Sets copy contains a contact address at line 11 of the enclosed style. Keep it only in the earlier release.'}
 rows=[];payload=L/'repo';payload.mkdir(parents=True,exist_ok=True)
 for n in sorted(before.keys()|after.keys()):
  old=before.get(n,'');new=after.get(n,'')
  if old==new:continue
  action='deleted' if not new else 'added' if not old else 'modified'
  if n in rep:
   refs=rep[n]
   reason=refs[0]['reason']+' Recorded in '+', '.join(r['id'] for r in refs)+'.'
   if n.endswith('rules-N2.tex'):reason+=' The caption remains a single paragraph for the title parser.'
  elif n in cleans:
   r=cleans[n]
   reason=Path(n).name+' lines '+', '.join(x['line'] for x in r)+'. '+r[0]['reason']
  elif n.startswith('upstream/'):
   rel=n[9:];assert digest(Path('trees/en',rel))==new
   reason=f'The archived English copy of {rel} diverged beyond line endings. Use the accepted a699128f bytes for this dependency.'
  else:reason=meta[n]
  rows.append([n,action,old,new,reason])
  if new:
   dst=payload/n;dst.parent.mkdir(parents=True,exist_ok=True)
   if not dst.exists() or digest(dst)!=new:shutil.copyfile(b[n],dst)
  if new:before[n]=digest(payload/n)
  else:del before[n]
 assert before==after
 expected={r[0] for r in rows if r[3]}
 for n,p in files(payload).items():
  if n not in expected:p.unlink()
 assert {n for n in files(payload)}==expected
 assert len({r[4] for r in rows})==len(rows)
 dump(L/'REPO_DELTA.tsv','path change sha256_before sha256_after reason'.split(),rows)
 dump(L/'FILE_LIST.tsv','path bytes sha256'.split(),[[n,b[n].stat().st_size,after[n]] for n in sorted(after)])
 print(len(rows),'delta entries',len(expected),'payload files',len(before),'verified files in reconstructed tree')
if __name__=='__main__':delta()
