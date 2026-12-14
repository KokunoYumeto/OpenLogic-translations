# SPDX-License-Identifier: MIT
"""Bind selected observations on the final isolated mapping probe. Not a reader release gate."""
from reader_common import *
import st_qed as q,st_qed_aux as qa,st_qed_notes as qn
import inference_bars as bars,reader_order as order,shutil
def take():
 out=R/'proof_trials/probe3/fixed'
 pdf=out/'proofs.pdf'
 base=Path('ac_temp/reader')
 scratch=base/'probe3/fixed/locale/ar-classical'
 assert sha(scratch/pdf.name)==sha(pdf)
 shutil.copyfile(scratch/'proofs.aux',out/'proofs.aux')
 q.check(pdf,out/'qed')
 qa.check(pdf,pdf,out/'qed')
 qn.inspect(pdf,out/'qed','magnify')
 bars.analyze(pdf,out/'bars')
 order.S=out;order.P=out/'proof';order.D=out/'tags'
 stats,rep=order.collect('fixed',pdf)
 assert stats['linked_pairs']==7 and not stats['flagged_pages'] and not stats['tag_findings'] and not stats['displaced_conversions']
 views=[]
 def view(f,note):
  if f.startswith('qed/'):src=Path('ac_temp/qed/proofs')/f[4:]
  else:src=base/'samples'/f
  file=out/f
  assert sha(src)==sha(file)
  views.append([sha(pdf),f,sha(file),note,'pass'])
 view('qed/closeups/sheet-01.png','Both flagged squares are clear of the dots of the line above. The two left edges are aligned and the boxes are empty.')
 view('bars/0029.png','Upright elimination labels occupy their own side of the disjunction and existential rules.')
 view('bars/0030.png','The Latin introduction label reads left to right beside a left-pointing conditional. The rule extends under both premises.')
 view('bars/0031.png','Left-to-right label letters flank a leftward arrow under the discharged hypothesis.')
 view('bars/0041.png','The composite accents sit above their signs. Truth values remain in three descending columns, with the unary and binary grids aligned.')
 view('tags/fixed/VIEWS-sheet-01.png','All fifteen tag pairs enclose the subscripted predicates, named axioms, star and Arabic phrase. Subscripts stay inside their parentheses.')
 view('proof/fixed/IMPLICATIONS-sheet-01.png','All five ordinal transitions and both Hartogs directions have the premise on the right. Unresolved references outside the driver receive a separate check on the full book.')
 view('proof/fixed/ITEMS-sheet-01.png','Each item numeral lies to the right of both premises. The biconditional label remains on the opposite edge.')
 view('proof/fixed/PREMISES-sheet-01.png','Rightmost major premises precede each companion assumption or case. All eleven groups have level horizontal rules and correctly placed labels.')
 view('proof/fixed/CONVERSIONS-sheet-01.png','Two permutation and six reduction arrows point left of their source trees. The second permutation continues on the following page. The recovered additional permutation is tested in the separate source trial.')
 dump(out/'DETAILS.tsv','pdf_sha256 file image_sha256 observations verdict',views)
if __name__=='__main__':take()
