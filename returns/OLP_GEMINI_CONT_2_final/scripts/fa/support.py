# SPDX-License-Identifier: MIT
import sys
sys.path.insert(0,'run/scripts')
from events import *
d=D/'fa';root=Path('work/locale/fa')
notes=collections.defaultdict(list)
for p in ('toolchain/TYPESETTING.tsv','proof_trials/CHANGES.tsv','figure_trials/CHANGES.tsv','ending_trials/CHANGES.tsv','axiom_trials/CHANGES.tsv','table_trials/CHANGES.tsv','CREDIT_EDITS.tsv','PORTABLE.tsv'):
 for r in read(d/p):notes[r.get('file',r.get('path'))].append(r['reason'])
pr=collections.Counter(r['file']for r in read(d/'proposals/PROPOSAL_DECISIONS.tsv') if r['register_row'])
assert sum(pr.values())==1286 and len(pr)==400
st=read(Path('trees/fa/STATUS.tsv'))
meta={x['file']:x for x in read(d/'structure/current/INVENTORY.tsv')}
assert len(st)==len(meta)==722
for r in st:
 p=r['path'];row=meta[p];n=pr[p]
 assert sha(root/p)==row['fa_sha256'] and r['unit']==row['unit']
 r['translation_sha256']=row['fa_sha256']
 r['state']='translated'+(f' with {n} recorded proposed correction'+('s' if n!=1 else '') if n else '')
write(root/'STATUS.tsv',' '.join(st[0]),[r.values() for r in st])
notes['STATUS.tsv'].append('Refresh 722 translation hashes and replace the blanket proposal flag with the count verified for each unit. The two references to a missing layout log are retired.')
notes['PROPOSED_CORRECTIONS_CARRIED.tsv'].append('Identify the English and Persian spans for 1,076 retained pull request edits and 210 further errata in 400 files.')
notes['COVERAGE.json'].append('Refresh the Persian coverage inventory against a699128f after the text repairs.')
notes['open-logic-coverage-map.tex'].append('Emit the current import lookup for the full 722-unit Persian overlay.')
write(d/'SUPPORT_CHANGES.tsv','path reason',[(p,' '.join(r))for p,r in sorted(notes.items())])
