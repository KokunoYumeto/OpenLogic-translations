# SPDX-License-Identifier: MIT
"""Verify citation keys against full entries, defined labels, destination pages and the live PDF annotation graph."""
from edits import *
from pages import pdfpaths
import fitz
def check(p,pdf,d,final):
 d.mkdir(exist_ok=True,parents=True)
 a=p.with_suffix('.aux');bib=p.with_suffix('.bbl');log=p.with_suffix('.log')
 s=a.read_text()
 rows=re.findall(r'^\\citation\{([^}]*)\}',s,re.M)
 k=collections.Counter(k for line in rows for k in line.split(',') if k!='*')
 y=re.findall(r'^\\bibcite\{([^}]*)\}',s,re.M)
 o=re.findall(r'^\\bibitem.*\{([^}]*)\}\s*$',bib.read_text(),re.M)
 assert o==y and len(o)==len(k)==len(set(y)) and set(o)==set(k)
 with fitz.open(pdf)as doc:
  names={n[5:]:v['page']+1 for n,v in doc.resolve_names().items() if n.startswith('cite.')}
  assert names.keys()==k.keys()
  items=collections.defaultdict(list)
  for i,q in enumerate(doc,1):
   for z in q.get_links():
    dest=z.get('nameddest','')
    if not dest.startswith('cite.'):continue
    key=dest[5:]
    assert z['page']+1==names[key],(i,key,z['page'])
    items[key].append((i,z['xref']))
 missing=[n for n in y if not items[n]]
 stats=dict(pdf=pdf.name,pdf_sha256=digest(pdf),aux_sha256=digest(a),bbl_sha256=digest(bib),engine_log_sha256=digest(log),
            entries=len(y),citations=sum(k.values()),citation_commands=len(rows),rectangles=sum(map(len,items.values())),
            missing_clicks=missing,natbib_warnings=log.read_text().count('Package natbib Warning:'))
 print(pdf.name,stats['entries'],'keys',stats['rectangles'],'rectangles, warnings',stats['natbib_warnings'],'unclicked',missing)
 dump(d/'BIBLIOGRAPHY.tsv','ordinal key citations target_page rectangles physical_pages annotation_objects'.split(),[
  [n,name,k[name],names[name],len(items[name]),','.join(map(str,sorted({v[0]for v in items[name]}))),','.join(str(v[1])for v in items[name])]
  for n,name in enumerate(y,1)])
 (d/'BIBLIOGRAPHY.json').write_text(json.dumps(stats,ensure_ascii=False,indent=2)+'\n')
 if final:assert not missing and not stats['natbib_warnings']
def trial(t):
 p=next(Path('ar_temp','pass3' if t=='debug' else 'fixed2',t).glob('*.pdf'))
 d=R/'records/superseded'/('ar-pass3' if t=='debug' else 'ar-fixed2')/t
 check(p,p,d,False)
if __name__=='__main__':
 for t in sys.argv[1:]:
  if t=='--trial':
   for x in ['complete','complete_machrek','debug']:trial(x)
  else:
   p,b,d=pdfpaths(t)
   assert digest(d/p.name)==json.loads((d/'GATES.json').read_text())['pdf_sha256']
   check(p,d/p.name,d,True)
