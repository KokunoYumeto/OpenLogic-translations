# SPDX-License-Identifier: MIT
"""Remaining prose around the restored proof clauses and the list-position example."""
from pathlib import Path
from st_quote import write,extract
from sync_apply import apply
import json,sys
rows=[]
def add(file,n,m,j,k,x,z,code,reason):
 f='content/'+file+'.tex'
 en=extract((Path('trees/en')/f).read_text(),n,m)
 ps=(Path('work/locale/ps')/f).read_text()
 s=extract(ps,j,k);assert s.count(x)==1 and ps.count(s)==1,(f,j,s)
 rows.append(['ps',f,j,*[json.dumps(v,ensure_ascii=False) for v in [en,s,s.replace(x,z)]],'prose changes the accepted condition or adds a new one',reason,code+f' EN {n}-{m}'])
add('proof-theory/cut-elimination/interpolation',84,85,85,86,'دلته عمومي خوندي','زموږ يوازينے','482-20','The proof says this is the only choice of interpolant guaranteeing the second sequent. Describing it as a safe general choice omitted uniqueness.')
add('proof-theory/proof-search/completeness',93,94,93,94,'د راتلونکي\nمورد د موجودېدو په صورت کښې ','','482-40','The atomic propagation sentence has no proviso that a successor exists.')
f='proof-theory/sequent-calculus/invertibility'
add(f,232,234,240,240,'د پېژندنې د بديهي اصل په حالت کښې ','','482-66','The two alternatives of the contraction base case are stated about the axiom without a new restriction to identity.')
add(f,76,77,79,79,'د پېژندنې بديهي اصل','بديهي اصل','482-63','Restore the unqualified axiom hypothesis of the conjunction case.')
add(f,74,75,76,76,'د پېژندنې بديهي اصول','بديهي اصول','482-63','The previous sentence claims the atomic form for axioms in general in the calculus.')
add('proof-theory/sequent-calculus/rules-G3c',79,80,77,77,'د پېژندنې په بديهي','په بديهي','G3c caption','The caption attaches atomicity to the formula in axioms without introducing an identity subclass.')
add('lambda-calculus/syntax/de-bruijn',49,53,53,55,'\n  که يو نوم په لړ کښې څو ځله راشي، له سره يې لومړے ځای اخلو۔\n  همدغه ځای د تر ټولو دننني هم‌نومي تړونکي شاخص دے۔','','484-48','The indexed list example is immediately followed by the description of prepending a variable. The extra first-occurrence and innermost-binder convention is absent.')
dst=Path('run/records/ps/structure/REPAIR_SUPPLEMENT.tsv')
write(dst,'edition file line english before after case reason hunk',rows)
if len(sys.argv)>1:apply(Path(sys.argv[1]),dst)
