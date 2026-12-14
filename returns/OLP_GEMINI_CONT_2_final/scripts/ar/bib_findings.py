# SPDX-License-Identifier: MIT
"""Record the bibliography diagnostics, preserving the version compiled by all three readers."""
from edits import *
db='bib/open-logic.bib'
items=[
('Frege1953',842,850,'The book style cannot use the author and editor fields together for this edition of Foundations of Arithmetic.','Keep Frege as author. Preserve the contribution by J. L. Austin in a note naming the role after checking the title page.'),
('EwaldSieg2013',779,785,'The selected bibliography style drops the editor credit when this book has both author and editor fields.','Retain the Hilbert author field and move the two editor names to an edited-by note under this style.'),
('Berkeley1734',787,793,'The book has a place but no publisher field. The title also spells the word addressed with one initial d.','Correct Adressed to Addressed. Map the city to address and supply the verified imprint of the specific edition.'),
('Weston2003',894,899,'A standalone Web document uses the article type with no journal name.','For the cited standalone PDF, use a miscellaneous entry with a publication or availability note in place of the empty journal.'),
('OConnorRobertson:RN',1080,1085,'The online history topic is keyed as a journal article. The record supplies no journal.','Describe the history page as an online or miscellaneous resource and identify the hosting history archive.'),
('Hume1740',1109,1114,'The book record supplies London as address but omits the publisher required by the style.','Complete the publisher field from the cited Treatise volume after verifying which printing the date denotes.')]
text=(EN/db).read_text().splitlines()
assert not any('diff --git a/'+db in p.read_text(errors='replace') for p in Path('inputs/open_pr_diffs').glob('*.diff'))
rows=[]
for name,a,b,problem,correction in items:
 extract='\n'.join(text[a-1:b])
 assert name in extract and extract.endswith('}')
 if name=='Frege1953':
  for t in ('complete','complete_machrek','debug'):assert "can't use both author and editor fields in Frege1953" in next(Path('arbuilds',t,'locale/ar').glob('*.blg')).read_text()
 else:
  for t in json.loads((D/'toolchain/first_pass/SUMMARY.json').read_text())['targets'].values():assert any(name in line for line in t['bibtex_warnings'])
 rows.append([db,f'{a}-{b}',extract,problem,correction,'No supplied proposal changes this bibliography entry.'])
dump(D/'toolchain/ENGLISH_FINDINGS_BIB.tsv','file lines english problem correction pull_request'.split(),rows)
