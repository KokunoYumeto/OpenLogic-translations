# SPDX-License-Identifier: MIT
"""Accepted-English identifiers and passage fixes from the classical review."""
from edit_text import *

def endsequent():
 name='incompleteness/arithmetization-syntax/proofs-in-lk'
 lines=(B/f'content/{name}.tex').read_text().splitlines()
 entries=[
 (144,144,206,206,'The sequent check now lives in the node test of E319, which does not rename its underlying end-sequent map.'),
 (221,221,165,165,'Right conjunction reads the result of the proof through the original full map name.'),
 (224,225,168,169,'The two premises extract the full end-sequent function from the first and second subproofs.'),
 (254,254,192,192,'The existential rule conclusion applies the accepted full map to the parent proof.'),
 (259,259,197,197,'The existential premise obtains its sequent from the first child using the longer identifier.'),
 (272,272,210,210,'In the leaf alternative the initial-sequent predicate receives the result of the unshortened function.'),
 (333,335,268,271,'The primitive recursive proof test names the map for the complete sequent and both projections.'),
 (338,338,273,274,'The length condition and the second projection retain the full map name with the proposed formula code comparison intact.'),
 (347,348,281,282,'The proof predicate uses the original helper name for the left bound, membership test and single conclusion.')]
 for lo,hi,i,j,why in entries:
  part='\n'.join(lines[lo-1:hi]);assert r'\fn{EndSeq}'in part
  replace('lk-end-'+str(lo),name,lo,hi,i,j,part.replace(r'\fn{EndSeq}',r'\fn{EndSequent}'),why+' The proposal at #476-15 and E318 concerns only the earlier definition at English line 98.','different formula identifier')
def singular_and_list():
 replace('serial-201','incompleteness/incompleteness-provability/introduction',16,17,17,19,
 r"""على أنه كان يطلب لنظام الاستدلال في الأعداد الطبيعية، مثلًا، الاتساق
و\emph{التمام} معًا: فكل عبارة في لغته إما !!{derivable} وإما""",'The example picks out one formal system for reasoning about the natural numbers. Match the singular noun and possessive pronoun introduced by hunk 201.','translation slip')
 replace('serial-210','incompleteness/introduction/definitions',109,109,116,117,
 r"""فال!!{sentence}s $!Q_{\OLMathNumeral{1}},\dots,!Q_{\OLMathNumeral{8}}$ بديهيات $\Th{Q}$؛""",'The accepted axiom sentence directly enumerates the eight formulas. Remove the superseded set delimiters and locative here only, retaining the premise set in the subsequent entailment.','different formula')
if __name__=='__main__':
 endsequent()
 singular_and_list()
 apply()
