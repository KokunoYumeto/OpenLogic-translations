# SPDX-License-Identifier: MIT
"""Establish how the bibliography adds its own entries on the penultimate passes."""
from pass_notes import *
def check(t):
 n=3 if t=='debug' else 2
 d=path/('ar-pass3' if t=='debug' else 'ar-fixed2')/t
 p=next(Path('ar_temp',('pass3' if t=='debug' else 'fixed2'),t).glob('*.pdf'))
 v=copy_trial(d,p,['.aux','.bbl'])
 bib=p.with_suffix('.bbl').read_text()
 aux=p.with_suffix('.aux').read_text()
 log=p.with_suffix('.log').read_text()
 rows=[]
 for name in ['Frege1953','Peter1967']:
  e=re.search(r"^Package natbib Warning: Citation ."+name+r"' on page (\d+) undefined on input line (\d+)\.",log,re.M)
  assert e and name in bib.splitlines()[int(e[2])-1]
  pos=next(i for i,l in enumerate(bib.splitlines(),1) if l.startswith(r'\bibitem') and l.endswith('{'+name+'}'))
  c=next(i for i,l in enumerate(aux.splitlines(),1) if l.startswith(r'\bibcite{'+name+'}'))
  assert pos>int(e[2])
  rows.append([t,n,v[1],name,e[1],e[2],pos,c])
 assert log.count("Package natbib Warning: Citation `")==2
 dump(d/'INTERNAL.tsv','target pass pdf_sha256 work printed_page bbl_citation_line bbl_entry_line aux_definition_line'.split(),rows)
 dump(d/'LOG.tsv','pdf sha256 pages log_sha256 saved_log_sha256'.split(),[v])
 if t!='debug':
  links(t,p,p.with_suffix('.aux'),p.with_suffix('.log'),d/'CITATIONS.tsv')
def claim(add):
 for t in ['complete','complete_machrek','debug']:
  d=path/('ar-pass3' if t=='debug' else 'ar-fixed2')/t
  for q in read(d/'INTERNAL.tsv'):
   add('crosscite-'+t+'-'+q['work'],'internal bibliography','revised '+t+' pass '+q['pass'],'fail',str(d.relative_to(R))+'/INTERNAL.tsv '+q['pdf_sha256'],f"The {t} bibliography on printed page {q['printed_page']} calls {q['work']} on line {q['bbl_citation_line']}. The entry has now appeared on line {q['bbl_entry_line']} and its definition reached auxiliary line {q['aux_definition_line']}. This PDF still needs the next pass.")
  if t=='debug':continue
  rows=read(d/'CITATIONS.tsv')
  assert len(rows)==5 and {q['target_page'] for q in rows}=={'186','203','81'}
  add('crossalias-'+t,'supplement links',t+' second warm pass','pass',str(d.relative_to(R))+'/CITATIONS.tsv '+rows[0]['pdf_sha256'],f"All five rechecked links in {t} reach their named propositions. The three lookup aliases resolve despite the outstanding bibliography warnings.")
if __name__=='__main__':
 for t in ['complete','complete_machrek','debug']:check(t)
