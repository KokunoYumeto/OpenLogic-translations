# SPDX-License-Identifier: MIT
from edit_text import *
d=D/'ar-classical'
notes=collections.defaultdict(list)
for name in ['toolchain/TYPESETTING','proof_trials/CHANGES','proof_trials/overlay/CHANGES','proof_trials/overlay/BOXED_CHANGES','CREDIT_EDITS','ASSET_REPAIRS']:
 for x in read(d/(name+'.tsv')):
  notes[x['file']].append(x['reason'])
ps=collections.Counter(x['file'] for x in read(d/'proposals/CARRIED_EDITS.tsv'))
assert len(ps)==404 and sum(ps.values())==1391
meta={x['file']:x for x in read(d/'structure/current/INVENTORY.tsv')}
st=read(B/'STATUS.tsv');assert len(st)==len(meta)==722
for r in st:
 p=r['path'];row=meta[p];n=ps[p]
 assert sha(T/p)==row['ar_sha256'] and r['unit']==row['unit']
 assert row['en_sha256']==sha(E/p)
 r['english_sha256']=row['en_sha256']
 r['translation_sha256']=row['ar_sha256']
 r['state']='translated'+(f' with {n} recorded proposed correction'+('s'if n!=1 else '')if n else '')
write(T/'STATUS.tsv',' '.join(st[0]),[r.values()for r in st])
notes['STATUS.tsv'].append('Bind the 722 units to the two observed digests and the actual number of registered proposals in each file.')
notes['PROPOSED_CORRECTIONS_CARRIED.tsv'].append('Identify 1,220 passages covered by the current open diffs and 171 further direct erratum passages across 404 Classical Arabic source files.')
notes['COVERAGE.json'].append('Refresh the 722-unit inventory after restoring the proof-theory import and the individual classical text repairs.')
notes['open-logic-coverage-map.tex'].append('Regenerate the import lookup with all parts present and the eight native inline subfiles.')
write(d/'SUPPORT_CHANGES.tsv','path reason',[(p,' '.join(r))for p,r in sorted(notes.items())])
