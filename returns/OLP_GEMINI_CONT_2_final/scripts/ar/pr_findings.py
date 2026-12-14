# SPDX-License-Identifier: MIT
"""Check the signed-node syntax against both command signatures."""
from pr_legacy import *
cmd=(p.EN/'open-logic-config.sty').read_text()
local=(live/'open-logic-page-layout.sty').read_text()
assert r'\DeclareDocumentCommand \sFmla { m m o }'in cmd
assert r'\RenewDocumentCommand\sFmla{m m o}'in local
d=[]
for k,at,name in [('474-77',43,'first'),('474-78',53,'second')]:
 f=p.H[k]['path'];text='\n'.join(p.read(p.EN,f)[at-1:at+1])
 assert all(r'\sFmla{\True{\formula{'+c+'}}}'in text for c in 'AB')
 assert all(r'\sFmla{\True}{\formula{'+c+'}}'in p.H[k]['new']for c in 'AB')
 problem=f'In the {name} conjunction tableau the two final nodes put both the sign and the conjunct in the first argument. The configured command expects two mandatory arguments before its optional prefix.'
 correction=(r'In the tableau starting with \(\sFmla{\False}{\formula{'+('A'if k=='474-77'else'B')+r'}}\), use \(\sFmla{\True}{\formula{A}}\) and \(\sFmla{\True}{\formula{B}}\) with separate argument groups.')
 d.append([f,f'{at}-{at+1}',text,problem,correction,'#474 hunk '+k[-2:]])
save('ENGLISH_FINDINGS_SIGNED.tsv','file lines english problem correction pull_request',d)
