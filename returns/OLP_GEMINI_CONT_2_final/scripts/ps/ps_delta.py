# SPDX-License-Identifier: MIT
"""Reconstruct the whole candidate inventory from the submitted base and verified edits."""
from edits import *
from delta import files
L=R/'releases/ps'
def delta():
 A,B=files(original),files(root)
 before={n:digest(p) for n,p in A.items()};after={n:digest(p) for n,p in B.items()}
 rep=collections.defaultdict(list);clean=collections.defaultdict(list)
 for r in read(R/'REPAIR.tsv'):
  if r['edition']=='ps':rep[r['file']].append(r)
 for r in read(D/'ASSET_REMEDIATION.tsv'):clean[r['file']].append(r)
 meta={'open-logic-reference-ui.sty':'Escape the nested argument markers in all four numbered-item cross-reference formats. Both standalone runs previously stopped before page one.',
 'open-logic-config.sty':'Set the justification column of a derivation in Pashto when it contains Arabic script or a localized cross-reference. Preserve the Latin line numbers and mathematical columns.',
 'open-logic-complete.tex':'Keep the final conjunction border and the final conditional heading with their rule tables. Bind the obsolete natural deduction and sequent disjunction keys to the existing propositions in the complete driver. Group seven linked implications in left-to-right order on the ordinal and Hartogs pages. Rebalance vertical clearance around the modal rules in three tables.',
 'open-logic-debug.tex':'Allow nine extra points on the first many-valued negation frame in the diagnostic reader, then separate the next rule group. Set both numbered references in each of the seven implications in mathematical reading order. Leave space at the borders of the three modal tables.',
 'BUILD.md':'Give the complete reader asset name and reproducible standalone and native-link commands for this Pashto release.',
 'STATUS.tsv':'Bind each Pashto unit to its accepted English digest and revised localized file digest.',
 'PROPOSED_CORRECTIONS_CARRIED.tsv':'Record the retained corrections with the exact English and Pashto text and the PR or erratum for each.',
 'README.md':'Tie the Pashto translator ranges, November synchronization and new release review to this edition’s credits.',
 'README.en.md':'Document the English-facing download instructions and Pashto translator provenance by unit.',
 'README.ps-Arab-PK.md':'Set the local-language credit line and build links for the Pakistan script release.',
 'CONTRIBUTING.md':'Identify the three original translation stages and the scope of later technical review for Pashto contributors.',
 'COVERAGE.json':'Regenerate the unit inventory and imports from the Pashto localization under the accepted English tree.',
 'EDITIONS.tsv':'Update the Pashto catalogue row to the new tag and matching release asset name.',
 'SOURCE_CORRECTIONS.md':'Retain the historical Pashto correction record and explicitly delimit its earlier proposed readings.',
 'open-logic-coverage-map.tex':'Regenerate the Pashto module identifiers and inline inclusions for the complete driver.',
 'include/open-logic-section.tex':'Load the local RTL color boundary before the standalone section debug layer to prevent highlights from escaping the glossary terms.',
 'include/open-logic-chapter.tex':'Isolate token colors and initialize the standalone Pashto chapter identifier before typesetting the Sets heading.'}
 rows=[];payload=L/'repo';payload.mkdir(parents=True,exist_ok=True)
 for n in sorted(before.keys()|after.keys()):
  old=before.get(n,'');new=after.get(n,'')
  if old==new:continue
  action='deleted' if not new else 'added' if not old else 'modified'
  if n in rep:
   refs=rep[n]
   reason=refs[0]['reason']+' Recorded in '+', '.join(r['id'] for r in refs)+'.'
  elif n in clean:
   r=clean[n]
   reason=n+' lines '+', '.join(x['line'] for x in r)+'. '+r[0]['reason']
  elif n.startswith('upstream/'):
   assert digest(EN/n[9:])==new
   reason=f'Use the accepted a699128f dependency {n[9:]}. The supplied copy differed beyond newline encoding.'
  else:reason=meta[n]
  rows.append([n,action,old,new,reason])
  if new:
   dst=payload/n;dst.parent.mkdir(parents=True,exist_ok=True)
   if not dst.exists() or digest(dst)!=new:dst.write_bytes(B[n].read_bytes())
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
 print(len(rows),'delta entries',len(expected),'payload files',len(before),'verified files in reconstructed tree')
if __name__=='__main__':delta()
