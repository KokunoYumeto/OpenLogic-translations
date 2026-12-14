# SPDX-License-Identifier: MIT
"""Restore the conditional and its parenthesis in the uniqueness proposition."""
from edits import *
from sync_ledger import change
f='content/proof-theory/propositions-as-types/types.tex'
s='تر ډېره يو ټايپ لري۔'
t='که کوم ټايپ ولري (يعنې سم ثبوت ترم وي)، نو کټ مټ يو ټايپ لري۔'
en='\n'.join((EN/f).read_text().splitlines()[49:54])
r=change(f,59,en,s,t,'The bare upper bound loses the parenthetic identification of having a type with being a correct proof term. Restore the whole conditional at English lines 50–54.','PROPAGATION 88, uniqueness in a fixed context')
dump(D/'prose/REPAIR_TYPE.tsv',list(r),[list(r.values())])
