# SPDX-License-Identifier: MIT
"""Bind the repeated indices on the Pashto pages to the two existing English findings."""
from events import Path, R, read, add, review

f = 'content/proof-theory/normalization/introduction.tex'
e = (Path('trees/en')/f).read_text().splitlines()
p = (Path('work/locale/ps')/f).read_text().splitlines()
assert e[20:30] == p[21:31]
assert all(r'\delta_1' in x for x in (e[14], e[15], p[15], p[16]))
assert all(r'\delta_2' in x for x in (e[16], p[18], e[21], e[26]))
assert e[22] == r'\DeduceC{$!B$}' and e[27] == r'\DeduceC{$!A$}'
errata = read(Path('src/ERRATA_FOR_RICHARD.tsv'))[927]
assert errata['file'] == f and 'ES-FORM-14-06, ES-FORM-14-07' in errata['source_ids']
pr = Path('src/open_pr_diffs/pr_483.diff').read_text().split('diff --git a/'+f+' b/'+f+'\n')[1].split('diff --git',1)[0]
assert '-'+e[15]+'\n+'+e[15].replace(r'~$\delta_1$', '')+'\n' in pr
assert '-'+e[26]+'\n+'+e[26].replace('delta_2','delta_1')+'\n' in pr
findings = read(R/'ENGLISH_FINDINGS.tsv')
hunks = read(R/'records/ps/proposals/OPEN_PR_HUNKS_ps.tsv')
for i, a, b in [(34,14,19),(35,21,30)]:
    finding = [r for r in findings if r['file'] == f and r['pull_request'] == f'#483 hunk {i}']
    assert len(finding) == 1 and finding[0]['lines'] == f'{a}-{b}'
    assert finding[0]['english'] == '\n'.join(e[a-1:b])
    assert [r['result'] for r in hunks if r['file'] == f and r['hunk'] == f'483-{i}'] == ['accepted reading']
assert all(f not in r['file_and_line'] for r in read(R/'releases/ps/repo/PROPOSED_CORRECTIONS_CARRIED.tsv'))
add('ES-FORM-14-06-07','ps','English proof indices',f+' 14-19, 21-30',
    'ENGLISH_FINDINGS.tsv #483 hunks 34 and 35, ERRATA_FOR_RICHARD.tsv data row 928, Pashto lines 16–19 and 22–31, complete 790 and debug 756.',
    'The first index denotes both the antecedent proof and the conditional proof. Both diagram branches carry the second index. The proposed removal of the second prose occurrence of the first index and the proposed change of the right branch to the first index were both returned to the accepted reading before this run. The two existing English findings cover both points.',
    'finding',review)
