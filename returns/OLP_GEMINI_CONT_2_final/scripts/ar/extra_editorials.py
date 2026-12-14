# SPDX-License-Identifier: MIT
"""Read paired editorial notices from the active MSA tree."""
from sync_rows import *
W=Path('work/locale/ar')
P=OUT.parent/'prose'
skip={'set-theory','sets-functions-relations','applied-modal-logic','normal-modal-logic'}
def items(t):
 return [(1+t[:m.start()].count('\n'),1+t[:m.end()].count('\n'),m[1])for m in re.finditer(r'\\begin\{editorial\}(.*?)\\end\{editorial\}',t,re.S)]
def pairs():
 found=[]
 for p in sorted((EN/'content').rglob('*.tex')):
  if p.relative_to(EN).parts[1] not in skip:continue
  f=str(p.relative_to(EN));e=items(readfile(p));a=items(readfile(W/f))
  assert len(e)==len(a),(f,len(e),len(a))
  found.extend((f,x,y)for x,y in zip(e,a))
 return dict(enumerate(found,1))
if __name__=='__main__':
 for i,(f,(x,y,en),(a,b,ar)) in pairs().items():
  if not sys.argv[1:]:print(i,Path(f).stem,x,a,len(en),len(ar))
  elif int(sys.argv[1])<=i<=int(sys.argv[-1]):print(i,Path(f).stem,x,a,'\n',' '.join(en.split()),'\n',' '.join(ar.split()))

reviews="""The experimental status applies to both temporal and epistemic material.
The Arabic credits Audrey Yap for revising the structure taken from Aldo Antonelli and names both additions.
The temporal logic chapter has the same short notice identifying its subject.
The Arabic identifies Antonelli’s notes on correspondence theory and their place in normal modal logic.
The sequent draft requests more examples and proofs of both soundness and completeness.
The independent soundness proof and the repetition for readers familiar with classical tableaux both lead into the plan for a version switch.
The outstanding requests include extraction of countermodels from unsuccessful tableau searches.
The chapter on the construction of number systems attributes its material to Tim Button’s Open Set Theory.
The chapter on infinite sets names the same author and italicizes the translated title.
The proof section refers readers to the methods directory and retains the default omission.
The note specifies which topics from Button are optional for the logic material, namely number systems and infinity.
The four introductory chapters, complete filename and advice on prerequisites and notation are all present.
The ordinary and alternate cross-references select the longer and faster proofs respectively.
The bijection convention explicitly conflicts with the other definition. Both the repeated examples and the terse presentation are mentioned.
The surjective version starts with the positive integers, then contrasts the bijection with the naturals or an initial segment.
The proof note chooses an enumerability definition according to which section is included.
The alternate argument mentions binary sequences and the power set of naturals, and contrasts bijections and surjections.
The elementary argument uses the power set of positive integers and identifies the more concise version.
The alternate reduction links to the alternate result and the fuller reduction.
The elementary reduction links to the main result and to the more concise version.
Both levels and their interpretations of enumerability are present in the chapter overview.
The second note lists all three pairs of sections, credits Button and describes the version intended for set theory.
The abbreviated chapter explicitly leaves the advanced parts to the complete file.""".splitlines()
def save():
 out=[]
 for i,(f,(x,y,en),(a,b,ar)) in pairs().items():
  out.append(dict(row=i,file=f,english_lines=f'{x}-{y}',arabic_lines=f'{a}-{b}',decision='keep',reason=reviews[i-1]))
 assert len(reviews)==len(out)
 write(P/'EDITORIAL_ROOT.tsv',out)
if __name__=='__main__' and not sys.argv[1:]:save()
