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
  if p.relative_to(EN).parts[1] in skip:continue
  f=str(p.relative_to(EN));e=items(readfile(p));a=items(readfile(W/f))
  assert len(e)==len(a),(f,len(e),len(a))
  found.extend((f,x,y)for x,y in zip(e,a))
 return dict(enumerate(found,1))
if __name__=='__main__':
 for i,(f,(x,y,en),(a,b,ar)) in pairs().items():
  if not sys.argv[1:]:print(i,Path(f).stem,x,a,len(en),len(ar))
  elif int(sys.argv[1])<=i<=int(sys.argv[-1]):print(i,Path(f).stem,x,a,'\n',' '.join(en.split()),'\n',' '.join(ar.split()))

observations=r"""The request for review and expansion still highlights the absence of exercises.
The overview attributes the notes to Jeremy Avigad and attributes exercises to both chapters, even though the narrower chapter note differs.
The credit to Richard Zach for revisions and independent use before arithmetization are both present.
The general reader warning, choice of primitive operators, draft inclusions and links to sample courses and the driver are all retained.
The tag limitations, defined biconditional exception and effect of the FOL switch are explicit.
The chapter credits Avigad, introduces topics for further study and expresses hope for eventual separate parts.
The false FOL setting, substitutions of valuations for structures, present repetition and planned cross-references are described.
The natural deduction note names Gentzen and Prawitz and identifies the prfND switch.
The natural deduction section names provability and consistency as its two definitions.
The reuse instructions call for borrowing the introduction and the appropriate survey for the chosen system.
The sequent calculus notice also names natural deduction, matching the wording of this source unit.
The printed inclusion tag must be prfSC. The previous prfLK names the calculus instead of its actual switch in first-order-logic.tex.
The two definitions are explicitly tied to semantic tableaux here.
The note retains the source’s mention of natural deduction alongside signed tableaux and the prfTab switch.
The historical prelude credits Tim Button and identifies his Open Set Theory text.
The notice says work on signed tableaux remains unavailable, using حوسبة as defined in this chapter’s introduction.
The first-order proof system, recursive functions and both author and reviser are credited.
The whole instruction is still a request to rewrite the section.
The dependency on computability, option to omit the chapter, and lack of revision and exercises are all explicit.
The BHK validity arguments are called confusing and better explanations are requested.
The two semantics are named. Neither of the requested kinds of examples has yet been supplied.
The outstanding need to establish axiom validity and the suggested semantics chapter are visible.
An introduction and explicit statements and proofs of the supporting facts about provability are requested.
The prefixed tableau draft asks for examples, completeness proofs and countermodels from failed searches.
The recursive definition problem for functions of lambda terms and the promise to address it are retained.
The short introduction is attributed to Jeremy. Both the section consolidation and the merger with the fuller chapter are requested.
The redundancy warning and attribution of three chapters to Zesen Qian during the Mitacs internship remain, as does the request for review.
The simplified multiplication term is displayed and an explanation of \(\eta\)-reduction is still a prerequisite.
The compact exponentiation term, base and exponent arguments, and limitation at zero without \(\eta\)-reduction are preserved.
The experimental chapter still requests explanation, proofs, improved organization and examples.
The distinction between the two kinds of terms, the projection of substitutions and assumed reader intuition remain.
The short section on infinite-valued Gödel logic is explicitly a بذرة.
The analogous Łukasiewicz section calls itself a brief beginning and specifies infinitely many values.
The overview describes the propositional many-valued material as a draft.
Writing proofs and induction are the two existing chapters. Additional exercises and the terminology chapter are planned.
The adaptation credits Antonelli, lists omitted topics and calls for motivation and exercises. Andy Arana and issue 65 remain.
Both qualifications of the proof theory material are present, غير مكتملة وتجريبية.
The Curry–Howard draft retains the missing product examples, uncovered conversions, normalization review, typed calculus dependency and emphatic caution.
The overview describes exercises, reuse of the FOL text with its switch off and future work on truth-functional completeness.
The call for more examples and a gentler introduction to induction on formulas survives.
The lists of alphabets, notation, definitions and rules are intended as textbook appendices.
The description identifies this as the beginning of the second-order part.
The warning about missing proofs and exercises, possible defects and request to report them are all present.
The section still calls for substitution on second-order variables before a discussion of derivation systems.""".splitlines()
def save():
 from sync_ledger import change
 d=pairs()
 assert len(observations)==len(d)==44
 out=[]
 for i,(f,(x,y,en),(a,b,ar)) in d.items():
  why=observations[i-1]
  if i==12:
   assert 'prfSC' in en and ('prfSC' in ar or 'prfLK' in ar)
   ln=a+ar.split('prfSC' if 'prfSC' in ar else 'prfLK')[0].count('\n')
   write(P/'REPAIR_EH.tsv',[change(f,ln,en.strip(),'«prfLK»','«prfSC»',why,'Editorial 12')])
  out.append(dict(row=i,file=f,english_lines=f'{x}-{y}',arabic_lines=f'{a}-{b}',decision='restore tag' if i==12 else 'keep',reason=why))
 write(P/'EDITORIAL_EH.tsv',out)
if __name__=='__main__' and not sys.argv[1:]:save()
