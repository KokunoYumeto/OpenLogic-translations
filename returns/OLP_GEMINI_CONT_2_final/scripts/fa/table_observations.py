# SPDX-License-Identifier: MIT
"""First convergence table inspections, using the ruled baseline crops made from the linked readers."""
from checks import *
import shutil
out=D/'superseded/fa-table/observed'
desc={'complete':'''83 Four boxed truth tables. The two inputs and the value of each complete connective occupy separate cells and the vertical double rules divide the columns.
466 Four small two-valued grids, each with the connective as a complete heading. The negation has one data column beside the separator.
470 The eight-column compound formula reverses its cells. At the far left is the closing parenthesis, and the outside negation stands beside the rule. The separate operation grids have intact headings.
471 Two tiers of strong and weak Kleene tables with separate connective and operand headings. The central rows distinguish the undefined cases.
472 Two unary tables above the paragraph and four Gödel grids below. Each connective and its subscript remain in a single cell.
473 Isolated three-row unary table. The plus sign sits on the operator side, with the results separated from the argument.
474 The conditional grid has its own symbol upper left. The three column headers read true, undefined and false.
478 Four numerical three-value grids. The half entries and denominators remain intact in both the unary and binary tables.
479 Four numerical Gödel grids. Subscript and tilde are within each heading, and columns of half values line up beneath the top rules.''',
'debug':'''74 In the five framed tables even the biconditional fits inside its heading. Double lines separate complete formulas from their input columns.
439 A row of four small grids for the classical connectives. The shorter unary grid still aligns with the first row of the others.
442 The four Łukasiewicz operation tables retain distinct symbols over the rules and the row headers line up separately at the right.
443 In the larger table the input names appear in reverse on the right, the closing parenthesis precedes the opening parenthesis, and the negation has moved to the inner edge. Correct the eight columns together.
444 The strong and weak Kleene grids preserve each operative symbol with its subscript and show distinct middle rows.
445 Two short unary operations at the top with an intervening file boundary before the four Gödel tables. The separators lie between the arguments and values.
447 The plus operation gives three results in one column with the arguments on the other side of the line.
448 The conditional on this row has the operation label at the left and its three argument columns in the intended order.
450 The four numerical Łukasiewicz operations have distinct top rules. The half values align within one cell apiece.
451 The Gödel conjunction table has its half entries aligned below separate headers. Negation, conditional and disjunction keep their subscripts.'''}
def first():
 for t in desc:
  folder=d/'structure/bars'/t;dest=out/t;dest.mkdir(exist_ok=True,parents=True)
  if not (dest/'DETAILS.tsv').exists():
   for f in folder.iterdir():
    if f.is_file():shutil.copy2(f,dest/f.name)
  pdfhash=obj(dest/'RESULT.json')['pdf_sha256']
  data=[]
  for line,row in zip(desc[t].splitlines(),read(dest/'DETAILS.tsv'),strict=True):
   n,why=line.split(' ',1)
   assert row['page']==n and sha(dest/row['file'])==row['image_sha256']
   verdict='finding' if n in ('470','443') else 'pass'
   data.append([n,pdfhash,row['image_sha256'],why,verdict])
   log('oldbar-'+t+'-'+n,'first converged table crop',t+' '+n,'records/superseded/fa-table/observed/'+t+'/'+row['file']+' '+row['image_sha256'],why,verdict)
  write(dest/'INSPECTED.tsv','page pdf_sha256 image_sha256 observation verdict',data)
if __name__=='__main__':first()
