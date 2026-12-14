# SPDX-License-Identifier: MIT
"""Join each last-printing discrepancy to the original reviewed case and the actual proposal span."""
from gap_map import cases,Path,Counter,defaultdict
import events as E
from hashlib import sha256
s=E.D/'ar-classical/structure';d=s/'current';root=Path('work/locale/ar-classical')
def close():
 summary=E.obj(d/'SUMMARY.json')
 inventory=E.read(d/'INVENTORY.tsv')
 assert len(inventory)==summary['english']==summary['classical Arabic']==summary['metadata']==722
 assert not E.read(d/'UNPAIRED.tsv') and not summary['missing_unit'] and not summary['missing_import_targets']
 assert all(E.sha(root/r['file'])==r['ar_sha256'] and E.sha(Path('trees/en')/r['file'])==r['en_sha256'] for r in inventory)
 imports=E.read(d/'IMPORTS.tsv')
 assert all(r['en_count']==r['ar_count'] and r['en_exists']==r['ar_exists']=='1' and r['unit'] for r in imports)
 before={(r['file'],r['kind']):int(r['case']) for r in E.read(s/'phase2/CANDIDATES.tsv')}
 reviews={}
 for p in sorted(s.glob('READINGS_*.txt')):
  for l in p.read_text().splitlines():
   ix,reason=l.split(' ',1)
   assert int(ix) not in reviews
   reviews[int(ix)]=reason
 assert len(reviews)==214
 assert set(reviews)=={int(v['case']) for v in E.read(s/'phase2/CANDIDATES.tsv') if v['source']=='review'}
 details=[];groups=defaultdict(list);stats=Counter()
 reg={(r['review_key'],r['file'],r['comparison']):r['register_row']for r in E.read(s.parent/'proposals/PROPOSAL_DECISIONS.tsv') if r['register_row']}
 for i,f,k,remaining,matched in cases():
  ix=before.get((f,k))
  if remaining:
   if not ix:
    assert f.endswith('/propositions-as-types/types.tex') and k=='formula' and sorted(x[1][0] for x in remaining)==['$N$',r'$\Gamma$']
    reason='Gamma is the subject of the containing clause in the context definition on line 19. The second mention of term N is a pronoun in the restored qualification on line 51, which includes correctness.'
   else:reason=reviews[ix]
   for side,v in remaining:matched.append((side,v,'reading',reason))
  for side,v,source,why in sorted(matched,key=lambda z:(z[0],z[1][1],z[1][3])):
   assert why
   row=reg[source,f,why] if source not in ('reading','typography')else ''
   if source=='typography':
    why=f'Pair {v[0][:160]} by removing only math-mode spacing, punctuation, delimiter and numeral-glyph distinctions.'
   method=source if not row else 'register'
   stats[method]+=1
   line=len(details)+1
   details.append((line,i,ix or '',f,k,side,v[1],sha256(v[2].encode()).hexdigest(),source,row,why))
   groups[f,k].append((side,line,method))
 rows=[]
 for r in E.read(d/'IN031.tsv'):
  f=r['file'];k=r['test'];g=groups[f,k];c=Counter(v[0]for v in g)
  assert (c['en'],c['ar'])==(int(r['en_only']),int(r['ar_only'])),(f,k,c,r)
  counts=Counter(v[2]for v in g)
  rows.append([f,k,r['en_total'],r['ar_total'],counts['register'],counts['reading'],counts['typography'],f'{g[0][1]}-{g[-1][1]}' if g else '',0])
 assert len(rows)==2166 and len(details)==sum(len(g)for g in groups.values())
 E.write(d/'DIFFERENCES.tsv','occurrence case initial_case file test side line passage_sha256 authority register_row analysis',details)
 E.write(d/'RESULTS.tsv','file test en_total ar_total registered read_in_context matched_typography occurrence_ids unexplained',rows)
 print(stats,len(details),'fully accounted,',len(imports),'edge rows')
if __name__=='__main__':close()
