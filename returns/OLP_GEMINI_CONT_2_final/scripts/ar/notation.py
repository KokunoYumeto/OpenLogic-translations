# SPDX-License-Identifier: MIT
"""Compare declarations and textual logic names which the math-delimited scanner does not inspect."""
from sync_ledger import *
W=Path('work/locale/ar')
pt='content/proof-theory/'
nd=pt+'natural-deduction/'
edits=[
('content/normal-modal-logic/tableaux/rules-for-K.tex',11,11,r'\olsection{قواعد \Log{K}}',r'\olsection{قواعد \Ax{K}}','The rules section uses the axiom notation in the heading, including the English choice of typeface.'),
('content/normal-modal-logic/tableaux/rules-for-K.tex',167,167,r'\caption{القواعد الجهوية لـ~\Log{K}.}',r'\caption{القواعد الجهوية لـ~\Ax{K}.}','The corresponding table caption also uses the axiom command. Its label and position remain fixed.'),
(nd+'grafting.tex',64,68,r'في~\Log{N2c} (أو~!!{proof} في~\Log{N2i}) لـ'+'\n'+r'$\Gamma_2',r'في~\Log{N1c} (أو~!!{proof} في~\Log{N1i}) لـ'+'\n'+r'$\Gamma_2',r'The inserted proof \(\delta_2\) is called an \(\mathrm{N1}\) proof, even though the receiving proof uses the sequent presentation.'),
(nd+'rules-proofs.tex',131,134,'أشجار منتهية من وقائع الصيغ، تُولّد\nاستقرائيًا من الفروض','أشجار منتهية من المتتاليات، تُولّد\nاستقرائيًا من المسلّمات','The introductory description says sequent trees generated from axioms. Its inconsistency with the inductive definition below also belongs in the translation.'),
(nd+'rules-proofs.tex',199,204,r'\Log{N1c} و\Log{N1i} في~\olref{tab:N1}.',r'\Log{N2c} و\Log{N2i} في~\olref{tab:N1}.',r'The sentence after the definition of immediate subproofs names the \(\mathrm{N2}\) systems while pointing to the first rule table.'),
(nd+'sequents.tex',13,16,r'يبين~!!^a{proof}~$\delta$ في~\Log{N1c} أو~\Log{N1i}',r'يبين~!!^a{proof}~$\delta$ في~\Log{G1c} أو~\Log{G1i}',r'The initial proof is attributed to the \(\mathrm{G1}\) calculi before the transition to the sequent-style natural deduction systems.'),
(pt+'propositions-as-types/proof-terms.tex',126,129,r'إلا إذا اتبعت قواعد~\Log{tN2i}.',r'إلا إذا اتبعت قواعد~\Log{tN2ip}.',r'The correctness criterion ends in \(\mathrm{tN2ip}\), the precise system named by the next table. The shorter name in the introduction is left in place.')]
def make():
 out=[]
 for i,(f,x,y,b,a,reason) in enumerate(edits,1):
  t=readfile(W/f)
  old=b if b in t else a
  assert t.count(old)==1,(i,t.count(old))
  out.append(change(f,1+t[:t.index(old)].count('\n'),local(f,x,y),b,a,reason,'notation '+str(i),'missing or divergent passage' if i==4 else 'formula differs'))
 write(OUT.parent/'prose/REPAIR_NOTATION.tsv',out)
def check():
 regs=r'\\(?:Log|Ax)\s*\{[^{}]+\}'
 summary=[]
 for p in sorted((EN/'content').rglob('*.tex')):
  f=str(p.relative_to(EN));A,B=[re.findall(regs,re.sub(r'(?<!\\)%.*','',readfile(base/f)))for base in (EN,W)]
  assert collections.Counter(A)==collections.Counter(B),(f,A,B)
  if A:summary.append(dict(file=f,count=len(A),english_sequence_sha256=sha('\n'.join(A)),arabic_sequence_sha256=sha('\n'.join(B)),same_sequence=A==B))
 write(OUT.parent/'structure/LOGIC_NAMES.tsv',summary)
 print(len(summary),'affected units',sum(t['count']for t in summary),'occurrences. Reordered:',[t['file']for t in summary if not t['same_sequence']])
if __name__=='__main__':check() if '--check' in sys.argv else make()
