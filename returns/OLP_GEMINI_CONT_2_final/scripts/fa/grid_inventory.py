# SPDX-License-Identifier: MIT
"""Find formula cells interrupted by alignment markers in the final Persian content."""
from checks import *
import re
dest=d/'table_trials'
paths=read(src/'INVENTORY.tsv')
opens=re.compile(r'\\begin\{(tabular\*?|array|longtable|tabularx)\}')
context={
 (154,85,1):"The negation sign names the unary connective. The operand is part of the separate example in column three.",
 (154,86,1):"The conjunction symbol is a row label with its own Persian name. Both conjuncts are in the example cell.",
 (154,87,1):"The disjunction label refers to the complete parenthesized disjunction in the last column.",
 (154,88,1):"The isolated arrow illustrates the conditional symbol, whose two arguments appear together in the example.",
 (154,89,1):"The two-way arrow labels the biconditional. The other cells give its name and then the whole example.",
 (282,38,2):"Negation has its own code, the second pair on the following row.",
 (282,38,3):"Disjunction is paired vertically with the third code, independent of its neighboring symbols.",
 (282,38,4):"The fourth position assigns a code to conjunction alone.",
 (282,38,5):"The arrow above the fifth pair is a symbol being encoded.",
 (282,41,3):"The open parenthesis has its own code below it, immediately after equality.",
 (282,41,4):"The close parenthesis above the next code is a distinct token before the comma.",
 (394,140,3):"Negation opens the split formula after the two inputs. Check its position and the complemented first input.",
 (394,140,5):"The outer conditional must follow the negated antecedent. Its value is computed for all nine assignments.",
 (394,140,6):"The opening parenthesis belongs to the inner antecedent. It must precede the second arrow.",
 (394,140,7):"The second arrow is the inner conditional with its own valuation between the two argument columns.",
 (394,140,8):"The closing parenthesis must follow the inner consequent at the far right of the mathematical heading.",
 (421,161,1):"The quantified accessibility condition continues after the arrow on line 162 in the same column.",
 (421,162,1):"The three-way disjunction closes the preceding accessibility condition before the table rule.",
 (421,166,1):"The second quantified antecedent ends at the arrow and continues downward, with the neighboring cell empty.",
 (421,167,1):"The existential clause finishes the formula above it and closes both delimiters before the bottom rule."}
seen=collections.Counter();res=[];hits=[];allfiles=set()
for r in paths:
 path=r['file'];file=Path('work/locale/fa')/path
 assert sha(file)==r['fa_sha256']
 s=re.sub(r'(?<!\\)%.*','',file.read_text())
 for m in opens.finditer(s):
  a=m.group(1);seen[a]+=1
  n=s.count('\n',0,m.start())+1
  k=s[m.end():].split(r'\end{'+a+'}',1)[0]
  cells=0;flagged=set()
  for j,row in enumerate(k.splitlines()):
   if '&' not in row:continue
   for idx,c in enumerate(re.split(r'(?<!\\)&',row),1):
    cells+=1
    typ='unequal parenthesis counts' if c.count('(')!=c.count(')') else 'isolated operator' if re.fullmatch(r'\s*\$?\\(?:lif|liff|lnot|lor|land|to|leq|le|rightarrow|vdash|equiv|iff)\$?\s*',c)else''
    if typ:
     hits.append([r['unit'],path,n+j,idx,typ,context[int(r['unit'][-4:]),n+j,idx]])
     flagged.add(n+j)
  allfiles.add(path)
  res.append([r['unit'],path,n,a,cells,','.join(map(str,sorted(flagged))),sha(file)])
assert len(res)==127 and len(hits)==20,(seen,len(hits))
write(dest/'ENVIRONMENTS.tsv','unit file line environment cells_on_aligned_lines lines_of_interest sha256',res)
write(dest/'CELLS.tsv','unit file line column trigger reading',hits)
log('grid-audit','split formula review','all 722 Persian units','records/fa/table_trials/ENVIRONMENTS.tsv and CELLS.tsv',f"The 127 table and array openings span {len(allfiles)} files. The two conditional variants in more-rules.tex share a closing token. Among 20 flagged cells in four files, only line 140 of the three-valued Łukasiewicz section splits one formula across columns. In the other three, the reason is a continued row, a named symbol or a code assignment.")
for t,n in [('complete',470),('debug',443)]:
 a=obj(dest/'control'/t/'TEST.json')
 assert a['numeric_source_check'] and not a['physical_header_matches'] and not a['physical_rows_match']
 log('grid-control-'+t,'eight-column test before reprint',t+' p. '+str(n),'records/fa/table_trials/control/'+t+'/TEST.json and VALUES.tsv',f"In the linked {t} PDF all nine physical rows read in reverse column order. The source values themselves satisfy the two nested conditionals for all nine inputs. The control fails the alternating symbol and delimiter test.",'finding',auto)
change,=read(dest/'CHANGES.tsv')
assert sha(Path('work/locale/fa')/change['file'])==change['new_sha256']and sha(D/'superseded/fa-table/manifests'/change['file'])==change['old_sha256']
log('table-layout','right-to-left table correction',change['file'],'records/fa/table_trials/CHANGES.tsv, '+change['new_sha256'],change['reason'])
x=obj(d/'tree_scan/SUMMARY.json')
assert x['result']=='pass' and x['assets']==1090 and x['members']==22
log('tree-with-guides','repeated scan after font instructions','1,090 files and 22 nested members','records/fa/tree_scan/ASSETS.tsv '+sha(d/'tree_scan/ASSETS.tsv'),'The three refreshed guide files and the final page layout pass the full scan. The preceding result is identified by its earlier digest under guide-print. The 23 permitted historical record_doi occurrences are unchanged. The earlier scan and delta now reside in records/superseded/fa-table.',kind=auto)
print(len(res),seen,len(hits))
