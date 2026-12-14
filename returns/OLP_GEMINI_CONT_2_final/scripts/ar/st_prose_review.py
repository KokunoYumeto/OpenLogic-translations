# SPDX-License-Identifier: MIT
"""Reconstruct the independent Arabic prose decisions from the saved preimage of the 15 spans."""
import csv,json
from pathlib import Path as P
D=P('run/records/ar/prose')
EN=P('trees/en')
AR=P('ar_temp/prose')
with (D/'FOCUSED.tsv').open(encoding='utf-8',newline='')as h:F=list(csv.reader(h,delimiter='\t'))
reviews=[];repairs=[]
def block(root,p,a,b):
 return '\n'.join((root/p).read_text(encoding='utf-8-sig').splitlines()[a-1:b])
def decision(i,reason,action='equivalent'):
 r=F[i-1]
 reviews.append([i,*r[2:7],action,reason])
def change(i,a,b,x,y,replacement,reason):
 p=F[i-1][2]
 original=block(EN,p,x,y)
 s=block(AR,p,a,b)
 z=replacement(s) if callable(replacement) else replacement
 assert s!=z and z and (AR/p).read_text().count(s)==1 and original
 assert s.count('{')-s.count('}')==z.count('{')-z.count('}') and s.count('$')%2==z.count('$')%2==0
 repairs.append(['ar',p,a,*[json.dumps(t,ensure_ascii=False) for t in (original,s,z)],'addition beyond the accepted text',reason,f'ST-P-{i:02d} EN {x}-{y}'])
decision(1,'English 41–55 already introduces the search problem, infinite countermodels and the finite model property in the order found in Arabic 38–50. The later box argument at Arabic 101–102 adds a converse beyond English 108.','adjacent addition removed')
change(1,101,102,105,108,lambda t:t.split(' والعكس')[0],'Keep the implication from the filtered model to the original. The accepted example stops at this conclusion without claiming the same argument proves the converse.')
decision(2,'English 295–309 makes the same transition from representing computable functions to a theory of all mathematics. The pronoun تثبته in Arabic 277 shortens one repeated reference to Robinson arithmetic and displaces the matching anchor.')
decision(3,'The proof closes at finite satisfiability. Arabic 105–107 continues by compactness, applies downward Löwenheim–Skolem, and takes the reduct.','restored')
change(3,104,107,110,112,r'''$\Value{c}{N_k}=k+1$. ومن ثم تكون كل مجموعة جزئية منتهية من~$\Gamma$
قابلة للإرضاء.''','Stop after the finite subsets have been shown satisfiable. Leave the unstated countability step for separate reporting on the English.')
decision(4,'English 51–59 and Arabic 48–54 compare both laws. Arabic places each universal qualification after its defined object, which puts the two domain descriptions between different matched formulas.')
decision(5,'The words for adding interpretations and preserving shared symbols translate English 17–19. Arabic places each structure name before the corresponding language name, reversing the order of the two anchors.')
decision(6,'The statement, conclusion and repetition of the strong induction hypothesis follow English 105–110. The length bound follows the bracket count in Arabic and the comparison signs are words.')
decision(7,'The assignment agreement condition of English 25–26 precedes the equivalence of the two satisfaction assertions in Arabic 22–24. Each part occurs once.')
decision(8,'English gives a definition by iterating predecessor. The additional Arabic description of truncation also comments on the source’s lack of qualification.','restored')
change(8,46,49,47,49,r'''ويمكن تعريف الطرح بأنه تطبيق~$\fn{Pred}$ في~$a$ عدد~$b$ من المرات:''','Restore the direct introduction of the subtraction combinator. Omit the intervening account of the zero case and the comment on terminology.')
decision(9,'English follows the third conjunction rule immediately by the question of its admissibility. Arabic inserts a separate explanation of generic left and right rule labels.','restored')
change(9,46,49,49,51,lambda t:t.splitlines()[-1],'Join the displayed rule to the admissibility question without the additional two-label explanation.')
decision(10,'The English moves directly from the second closed tableau to the combined assumptions. The localized text inserts an instruction to freshen both sets of constants.','restored')
change(10,109,111,108,112,lambda t:t.splitlines()[-1],'Retain the original transition from the two closures to the combined assumptions. Omit the new constant-renaming condition.')
decision(11,'Arabic 261–265 puts the bounded class after its sentence name. The following appeal to atomic completeness and double-negation equivalence correspond to English 267–271.')
decision(12,'Arabic 25 and 37 both restrict the sets to nonempty ones. The bold intervening note justifies the change. English 25–35 contains neither restriction nor a corrective note.','restored')
change(12,25,37,25,35,lambda t:('\n'.join(t.splitlines()[:8]+t.splitlines()[-1:])).replace('مجموعة غير خالية','مجموعة'),'Restore the two unrestricted mentions of a set and remove the corresponding correction notice. The empty-set exception is already recorded against the accepted English.')
decision(13,'The inserted instructions address capture avoidance and multiplicities in copies of the proof. English moves from replacement straight to the remaining open assumptions.','restored')
change(13,51,53,52,55,r'''بـ~$x$. ولا يبقى في البرهان''','Keep the substitution and the claim about its open assumptions. Omit the separate fresh-variable procedure and the qualification on multiplicity absent from the source.')
decision(14,'The claim that finitely many prefixes are generated is present in English. The extra depth-decrease and finite-subformula argument is local to Arabic 32–35.','restored')
change(14,32,35,31,34,'''  فقط لكل بادئة، ولا يُولَّد إلا عدد منتهٍ من البادئات الجديدة. ولذلك''','Keep the one-application limit for each prefix and the finiteness assertion. The accepted paragraph does not include a derivation of a depth bound.')
decision(15,'The English phrase vice versa is unconditional here. The Arabic qualification about a nonempty partition and type constraints is removed by the separate U622 review.','covered by REPAIR_U2')
assert len(reviews)==len(F)==15 and len(repairs)==8
for fname,cols,rows in [('REVIEW','span file en_start en_end ar_start ar_end disposition reason',reviews),('REPAIR','edition file line english before after case reason hunk',repairs)]:
 with (D/(fname+'.tsv')).open('w',encoding='utf-8',newline='')as h:
  w=csv.writer(h,delimiter='\t',lineterminator='\n');w.writerow(cols.split());w.writerows(rows)
