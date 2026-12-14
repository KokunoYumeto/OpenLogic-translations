# SPDX-License-Identifier: MIT
"""Passages identified by the first classical Arabic formula comparisons."""
from edit_text import *
import re
def text(f,i,j=None):
 return '\n'.join((B/('content/'+f+'.tex')).read_text().splitlines()[i-1:j or i])
def typed(text):
 def convert(m):
  x=m[0]
  if x.isdigit():return r'{\OLMathNumeral{'+x+'}}'
  if x in ('\\Gamma','\\Delta'):return r'{\OLId{greek-variable}{'+x[1:]+'}}'
  if m.start() and m.string[m.start()-1]=='!':return x
  if x.startswith('\\'):return x
  if len(x)==1:return r'{\OLId{latin-'+('looped' if x.isupper() else 'ordinary')+'}{'+x+'}}'
  return x
 return re.sub(r'\\[A-Za-z]+|[A-Za-z]+|[0-9]',convert,text)
def gap(key,f,i,j,lo,hi,value,why,kind='unrecorded addition'):
 replace(key,f,i,j,lo,hi,value,why,kind)
def repairs():
 f='computability/recursive-functions/trees'
 gap('subtree',f,43,48,49,54,typed(r'''  بدائية تعيد رموز متتاليات، فإن الدالة
  $g_f(s,k)=f((s)_0) \concat \dots \concat f((s)_k)$ عودية بدائية أيضًا:
    \begin{align*}
      g(s, 0) & = f((s)_0)\\
      g(s, k+1) & = g(s, k) \concat f((s)_{k+1})
    \end{align*}'''),'Restore the inclusive endpoint, the first value and the next indexed entry of the accepted recurrence. The cumulative depth change in 475-42 and E67 does not change the recurrence. The subsequent length call is recorded in ENGLISH_FINDINGS.','different recurrence')
 f='first-order-logic/beyond/intuitionistic-logic'
 gap('logarithm',f,58,60,68,74,text(f,58).split(' وأما ')[0],'The example ends at the logarithm identity. The argument from unique prime factorization proving irrationality of the second witness has no accepted or registered source.')
 f='first-order-logic/axiomatic-deduction/deduction-theorem'
 gap('deduction',f,51,56,50,51,'تكون'+text(f,55,56).split('}{تكون')[1][:-1],'State the biconditional in both languages of the calculus. The restriction on permitted steps in one direction has no source in 474-04, which defers the quantifier cases in the proof.','different theorem condition')
 f='first-order-logic/models-theories/expressing-relations'
 gap('inverse',f,91,91,95,95,typed(r'\item معكوس العلاقة $R$، أي $R^{-1}$؛'),'The original wording can ask for the inverse of the inverse. Name the given relation and its inverse in the order required by the exercise.','ambiguous object of inversion')
 f='first-order-logic/syntax-and-semantics/formation-sequences'
 gap('formation',f,215,216,186,188,text(f,215).replace('$!A_','$!A \\ident !A_')+'\n'+'بحيث '+text(f,216).split(' بحيث ')[1],'The atomic alternative equates the formula to the last entry, and the other alternative calls for two earlier indices. Restore the identity and remove the additional variable condition, leaving the bound of 473-50 in place.','missing identity and extra condition')
 f='first-order-logic/sequent-calculus/soundness'
 gap('weakening',f,93,94,100,102,text(f,93).split('؛ ففي')[0]+'؛ ومن ثم\n  يكون','After membership transfers to the succedent the inference follows directly. The two additional equations for that succedent occur neither in the English nor in 474-65, which distinguishes the two antecedents.')
 f='first-order-logic/axiomatic-deduction/provability'
 gap('proof-equivalence',f,48,60,25,28,'','The accepted equivalence is immediately followed by a further proposition. No proof appears in between, including in the introductory editorial of 474-12.')
 gap('contradiction-premise',f,104,106,65,65,typed(r'''\item افرض أن
$\Gamma_0 \cup \{!A\}
\Proves \lfalse$.'''),'The first inconsistency case starts with one assumption. The next derivation still has its second hypothesis in line two, without a separate instruction to choose two finite sets.')
 gap('negation-premise',f,118,119,76,76,r'\item افرض أن'+'\n'+text(f,119),'Preserve the proposed unnegated formula from 474-13. The source assumes the indicated inconsistency directly. The instruction to choose a support is additional.')
 gap('cases-premises',f,128,130,85,86,r'\item افرض أن'+'\n'+text(f,129,130).removeprefix('تحققان~'),'Keep both indexed premises of 474-13. No additional choice of two finite supports precedes them in the proof by cases.')
def previous():
 import repair_472
 repair_472.fixes()
 for k in list(edits):
  if not k.endswith('/provability.tex'):del edits[k]
 for f,data in edits.items():
  lines=(B/f).read_bytes().splitlines(keepends=True)
  for i,j,a,b,s,*_ in sorted(data,reverse=True):
   lines[i-1:j]=[(s+'\n').encode()] if s else []
  assert (T/f).read_bytes()==b''.join(lines) or '--extend' in sys.argv
if __name__=='__main__':
 previous()
 repairs()
 apply()
