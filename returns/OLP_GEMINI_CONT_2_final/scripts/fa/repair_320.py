# SPDX-License-Identifier: MIT
"""Content repairs for the Persian comparison of English serial changes 320 to 496."""
from edit_text import *
from eh_link import commits,after
def history(i,l,old,new,why,kind='accepted English hunk'):
 h=commits[i-1]
 before=(B/h.f).read_text().splitlines()[l-1]
 assert before.count(old)==1,(i,l)
 replace('hunk-'+str(i),h.f[8:-4],l,l,*after(h),before.replace(old,new),why,kind)
history(321,34,'[p.~37]','[pp.~39--40]','The cited pages for the vicious-circle passage must match the corrected reference. The separate proposed change to the subsequent discussion stays in place.','incorrect page reference')
history(327,32,'تصور انباشتی و تکراری‌ای که از مجموعه‌ها وصف کرده‌ایم','تصور انباشتی و تکراریِ مجموعه‌ها','The accepted justification names the cumulative iterative conception directly. Omit the relative clause left from the earlier English.')
history(393,37,'(صدق)}.}{}','(صدق)}{}.}{}','Give the truth-constant guard its empty alternative before the closing full stop, which terminates the outer list.','incomplete tag arguments')
history(398,50,r'\lnot B',r'\lnot !B','Mark the immediate operand as the same formula metavariable used in the induction calculation.','different formula')
history(409,30,r'% \emph{Rule T}: If',r' \emph{قاعده‌ی~$T$}:','The old percent sign swallowed the Rule T heading. Restore its translated name before the existing conditional.','missing item title')
history(423,38,r'\ST_x(!C))}$.}{}',r'\ST_x(!C))$.}}{}','Close the displayed mathematical expression within the biconditional case argument. Both braces now follow the math delimiter.','misplaced math delimiter')
history(452,56,r'M_n \bredone',r'M_n','The next line already starts with the reduction arrow. Keep the accepted single transition.','duplicated reduction sign')
history(461,71,'نمونه‌ای بسیار ساده، توابع ثابت‌اند.','توابع ثابت نمونه‌هایی بسیار ساده‌اند.','The opening now describes constant functions as plural examples. The corrected indexed function in the following example is unchanged.')
history(479,28,'[][01]',r'[][0\,1]','In the full de Bruijn term separate the two indices as in the explanation of the inner application.','ambiguous index spacing')
for i,n,where in [(486,80,'outside'),(488,118,'in')]:
 history(i,n,' = '+chr(92)*2,' '+chr(92)*2,'The free-variable calculation for a variable '+where+' the free-variable set starts the next line with equality. Remove only the redundant first sign.','duplicated equality sign')
history(493,60,r'=\ollabel{eq:1}',r'\ollabel{eq:1}','The second numbered expression supplies the equality. End the first expression at its equation label.','duplicated equality sign')
f='lambda-calculus/syntax/de-bruijn'
replace('index-list',f,65,65,67,67,r'  که در آن~$\Gamma$ باز فهرستی از متغیرهاست که از صفر نمایه‌گذاری شده،','The reverse translation assumes a list indexed from zero. The added finiteness and distinctness hypotheses do not occur in the English. The separate first-occurrence convention for the forward map remains.','unrecorded qualification')
replace('index-scope',f,70,71,71,72,'  برگزید.\n','The definition ends after choosing a variable absent from the list. Omit the unsupported further condition on the list length and undefinedness.','unrecorded qualification')
f='set-theory/story/predicativity'
replace('pred-scope',f,41,41,44,44,r'\emph{ادراک حملی.} برای هر فرمول~$\phi$ که تنها بر مجموعه‌ها سور می‌بندد، مجموعه‌ی$^\prime$~$\Setabs{x}{\phi(x)}$ وجود دارد.','The formulation restricts quantification to sets. Restrictions on the free variable and a previous type came from the local rewrite.','unrecorded qualification')
replace('pred-consequence',f,44,44,47,47,r'تا هنگامی که مجموعه‌های$^\prime$ مجموعه نباشند، هیچ تناقضی پیش نخواهد آمد.','Recover the conditional conclusion about contradiction. The added restriction to the diagonal argument and the separate caveat were absent from the accepted passage. PR 479 affects the earlier formulation and principle only.','unrecorded qualification')
if __name__=='__main__':apply()
