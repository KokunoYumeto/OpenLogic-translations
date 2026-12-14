# SPDX-License-Identifier: MIT
"""Tie the diagnostic bibliography entry to the printed folio, destination and bookmark."""
from edits import *
from pages import pdfpaths
import fitz
def inspect():
 p,b,d=pdfpaths('debug')
 sup=R/'records/superseded'
 jobs=[('prior',sup/'ar-initial/builds/debug'/p.name)]
 jobs.extend((folder.name,folder/'debug'/p.name)for folder in sorted(sup.glob('ar-reprint*'))if(folder/'debug'/p.name).exists())
 if (d/'GATES.json').exists():jobs.extend([('native',p),('linked',d/p.name)])
 rows=[]
 for label,file in jobs:
  with fitz.open(file)as doc:
   page=doc[16]
   number=int(re.search('المصادر([0-9]+)',page.get_text())[1])
   link=next(s for s in page.get_links()if s.get('nameddest')=='chapter*.8312')
   target=doc[link['page']]
   assert 'المصادر'in target.get_text()
   indexes=[row for row in doc.get_toc(False) if row[-1].get('nameddest')=='chapter*.8312']
   if indexes:
    assert len(indexes)==1 and indexes[0][2]==target.number+1 and indexes[0][3]['to']==link['to']
   elif label!='ar-reprint1':raise ValueError(label)
   good=number==target.number and bool(indexes)
   assert good==(label not in ('ar-reprint1','ar-reprint2'))
   rows.append([label,digest(file),17,number,target.number+1,target.number,link['nameddest'],len(indexes),'pass'if good else 'finding'])
 dump(D/'comparison/DEBUG_BIB_NUMBER.tsv','job pdf_sha256 contents_page stated_folio physical_target target_folio anchor bookmarks result'.split(),rows)
 print([(r[0],r[3],r[4],r[-1])for r in rows])
if __name__=='__main__':inspect()
