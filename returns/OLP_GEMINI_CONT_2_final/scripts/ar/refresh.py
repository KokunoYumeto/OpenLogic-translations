# SPDX-License-Identifier: MIT
"""Reconcile the current 722 bilingual unit digests with the active translation."""
from edits import *
import io,subprocess
def refresh():
 units={r['file']:r for r in read(D/'structure/current/INVENTORY.tsv')}
 assert len(units)==722
 out=io.StringIO()
 w=csv.writer(out,delimiter='\t',lineterminator='\r\n' if b'\r\n' in (original/'STATUS.tsv').read_bytes() else '\n')
 w.writerow('unit path english_commit english_sha256 translation_sha256 state'.split())
 head=json.loads(Path('depot/en/REPO.json').read_text())['head_commit']
 assert head.startswith('a699128f')
 for r in read(original/'STATUS.tsv'):
  p=r['path'];u=units.pop(p)
  assert r['unit']==u['unit'] and digest(root/p)==u['ar_sha256'] and digest(EN/p)==u['en_sha256']
  w.writerow([u['unit'],p,head[:8],u['en_sha256'],u['ar_sha256'],'translated'])
 assert not units
 (root/'STATUS.tsv').write_bytes(out.getvalue().encode())
 src=original/'PROPOSED_CORRECTIONS_CARRIED.tsv'
 assert len(read(src))==len(read(D/'proposals/PROPOSED_CORRECTIONS_INDEX_ar.tsv'))==955
 (root/src.name).write_bytes(src.read_bytes().splitlines(keepends=True)[0])
if __name__=='__main__':refresh()
