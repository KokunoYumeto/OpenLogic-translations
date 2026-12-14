# SPDX-License-Identifier: MIT
"""English issues isolated in the additional Pashto checks."""
from sync_ledger import *
def findings():
 result=[]
 def log(f,a,b,error,remedy,key):
  f='content/'+f+'.tex'
  assert all(j<a or i>b for i,j,*_ in P[f])
  result.append(dict(file=f,lines=f'{a}-{b}',english=local(f,a,b),problem=error,correction=remedy,pull_request='No matching hunk in '+key))
 log('lambda-calculus/syntax/substitution',29,40,
     'The abstraction rule makes substitution undefined when the target variable is the binder. The example then gives the unchanged abstraction as the computed result in precisely this case.',
     r'Add the shadowing clause \( (\lambda x.P)[N/x] = \lambda x.P \) before testing distinct binders and possible capture.', '#484')
 log('normal-modal-logic/completeness/complete-consistent-sets',96,102,
     'The proposition states a biconditional for disjunction at English lines 54–55. The proof only treats the case where the disjunction belongs to the set.',
     'For the converse, use each tautological implication from a disjunct to the disjunction and apply deductive closure.', '#480')
 log('turing-machines/machines-computations/configuration',89,95,
     'The output definition presumes that the final tape starts with the end marker. The machine convention in turing-machines.tex lines 42–47 explicitly allows overwriting that marker.',
     'Define output only for final tapes with the displayed decomposition, or require the marker at halt and specify the result when the marker is missing.', '#475')
 write(OUT/'ENGLISH_FINDINGS_PROSE.tsv',result)
if __name__=='__main__':findings()
