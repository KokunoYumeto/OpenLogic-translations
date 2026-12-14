# SPDX-License-Identifier: MIT
"""Check two historical proof-system citations in the actual linked complete-reader PDF."""
from edits import *
import fitz
from pages import pdfpaths
p,b,d=pdfpaths('complete')
a=p.with_suffix('.aux').read_text()
h=digest(p)
assert h==digest(d/p.name)
targets=[]
for system in ('seq','ntd'):
 pat=rf'\\newlabel\{{fol:{system}:ppr:prop:provability-lor\}}\{{\{{(.+?)\}}\{{(\d+)\}}\{{\}}\{{(prop\.\d+)\}}'
 number,folio,anchor=re.findall(pat,a)[0]
 targets.append((system,number,folio,anchor))
out=[]
with fitz.open(p) as doc:
 destinations=doc.resolve_names()
 m=destinations[re.search(r'\\newlabel\{fol:com:mcs:prop:mcs-prov-in\}.*?\{(Item\.\d+)\}',a)[1]]['page']
 for k in range(m,min(m+5,len(doc))):
  for system,number,folio,anchor in targets:
   target=destinations[anchor]['page']
   for link in doc[k].get_links():
    if link.get('page')==target and (link.get('nameddest')==anchor or
     abs(link.get('to',fitz.Point(-99,-99)).y-(doc[target].rect.height-destinations[anchor]['to'][1]))<1.0):
     box=link['from']
     out.append([k+1,system,number,folio,anchor,target+1,link['xref'],','.join(str(round(v,3)) for v in box),h])
assert all(len(set((r[0],r[7].split(',')[1]) for r in out if r[1]==sysname))>=2 for sysname in ['seq','ntd']),out
dump(D/'ALIAS_LINKS.tsv','page system number folio destination target_page object rectangle pdf_sha256'.split(),out)
print('Disjunction citations',len(out),'linked areas',sorted(set(r[0] for r in out)),targets)
