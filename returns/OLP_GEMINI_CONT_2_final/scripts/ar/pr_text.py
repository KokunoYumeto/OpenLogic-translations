# SPDX-License-Identifier: MIT
"""Keep mathematical symbols in review prose typeset independently of verbatim source evidence."""
import re
def math(t):return r'\('+t+r'\)'
def reasons(s):
 subs={
 'A subscript n':'!A_n','aleph-null':r'\aleph_0','Aleph-one':r'\aleph_1','two-pi minus r':r'2\pi-r','K subscript zero':'K_0','R with subscript one':'R_1','M prime':"M'",'prefix 1.1':'prefix '+math('1.1'),'logics 4 and 5':'logics '+math(r'\mathrm{4}')+' and '+math(r'\mathrm{5}'),'bare A subscript n':'bare '+math('!A_n'),'four and five':'four and five'}
 for a,b in sorted(subs.items(),key=lambda v:-len(v[0])):
  if a!=b:s=s.replace(a,b if r'\('in b else math(b))
 def wrap(t):
  t=t.replace('cardinal a,','cardinal '+math(r'\cardfont{a}')+',').replace('or a infinite','or '+math(r'\cardfont{a}')+' infinite')
  for pat in ('says A ','for A.','any A ','set A ','give A ','before A.','designated A.','uses A ','true A ','that A ','of A ','has A,','B, A order'):
   if pat in t:t=t.replace(pat,pat.replace('A',math('A')))
  t=re.sub(r"(?<![’'])\b(?:[B-Zb-z]|[MRw][12])\b(?![’']s|-Mingle)",lambda m:math(m[0] if len(m[0])==1 else m[0][0]+'_'+m[0][1]),t)
  if 'GCH' in t:t=t.replace(math('b'),math(r'\cardfont{b}'))
  t=re.sub(r'\b(?:KT|KTB|S5|LK)\b',lambda m:math(r'\mathrm{'+m[0]+'}'),t)
  t=re.sub(r'\b(?:alpha|beta|gamma|delta|pi|lambda|theta|sigma|psi|Pi|Gamma|Delta|Sigma)\b',lambda m:math('\\'+m[0]),t)
  return t
 # Preserve pre-existing LaTeX.
 s=''.join(wrap(t) if i%2==0 else t for i,t in enumerate(re.split(r'(\\\(.*?\\\))',s)))
 return s
