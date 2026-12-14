# SPDX-License-Identifier: MIT
"""Propose local repairs against the post-sync text, leaving all Arabic source files untouched."""
from eh_parse import commits
from st_inspect import *
import st_audit as scan
OUT=D.parent/'hunks'
rows=[];draft={}
def txt(s,x):
 if isinstance(x,int):x=(x,x)
 if isinstance(x,tuple):return '\n'.join(s.splitlines()[x[0]-1:x[1]])
 return x
def eng(i,x):return txt(src(i,E),x)
def ar(i,x):return txt(after(i),x)
def ch(i,e,b,a,why,h=None,case=None):
 f=file(i); s=after(i)
 h=h or 'in031 '+str(i)
 b=txt(s,b);en=eng(i,e)
 if isinstance(a,(tuple,int)):a=eng(i,a)
 assert b and s.count(b)==1,(i,b[:120],s.count(b))
 assert b!=a and draft.get(f,s).count(b)==1,(i,b[:100])
 draft[f]=draft.get(f,s).replace(b,a,1)
 case=case or ('missing or divergent passage' if re.search(r'[\u0600-\u06ff]',b+a) else 'formula differs')
 rows.append(['ar',f,s[:s.index(b)].count('\n')+1,*[json.dumps(q,ensure_ascii=False) for q in (en,b,a)],case,why,h])
def output(fileout):
 assert len(set(r[-2] for r in rows))==len(rows)
 for f,t in draft.items():
  for k,rx,fn in [('f',scan.formulas.MATH_SEG,scan.nmath),('r',scan.reference,scan.norm),('l',scan.label,scan.norm)]:
   a,b=scan.compare(scan.extract(src(f,E),rx,fn),scan.extract(t,rx,fn))
   if a or b:print(f.split('/')[-1],k,len(a),len(b),[r[:2]for r in a[:2]],[r[:2] for r in b[:2]])
 write(OUT/fileout,'edition file line english before after case reason hunk',rows)
 print(len(rows),'proposals across',len(draft),'files')
def serial(i,e,b,a,why):
 h=commits[i-1];ch(h.f,e,b,a,why,f'{h.commit}/{h.id}')
if __name__=='__main__':
 ch(201,(30,32),r'المرة محل~$k$،',r'المرة محل~$n$،','The second instantiation in the accepted introduction names the other variable. Preserve this slip in the Arabic text.','PROPAGATION C:144 induction 1')
 ch(201,(60,61),(55,56),r"""\item \emph{أساس الاستقراء} $P(1)$، أي إنه بحجر نرد واحد فقط يمكن
  رمي أي عدد بين $1$ و$6$.""",'The stated basis is the one-die case. The alternative zero-dice basis belongs to the proposed correction.','PROPAGATION C:144 induction 2')
 ch(201,(65,68),(60,61),r"""نثبت (1) بفحص حجر نرد ذي $6$ أوجه. فله الأوجه الستة كلها، ويظهر
كل عدد بين $1$ و~$6$ على أحد الأوجه. ومن ثم يمكن رمي أي عدد بين
$1$ و~$6$ باستعمال حجر نرد واحد.""",'The proof must inspect all six faces and infer that every number in the indicated interval is available. The empty throw proves another claim.',commits[11].commit+'/12')
 ch(201,(122,127),(110,115),(122,127),'Restore the trailing equality signs in the accepted three intermediate rows of the fraction calculation.','in031 201.4')
 serial(137,104,(100,101),r'  \iftag{defTrue}{\ycomma !!{truth}~$\ltrue$}{}.}{}','The outer conditional must also govern the terminal period. Otherwise a solitary full stop appears when the list of defined symbols is suppressed.')
 serial(153,(40,42),'فترك التدريس قبل أن تُسحب رخصته فيه.','فترك التدريس في فرايبورغ قبل أن تُسحب رخصته فيه.','The retirement sentence omits the location of the 1935 withdrawal. The earlier honorary appointment mentions Freiburg separately.')
 serial(158,(49,50),'واحتجزت\nالسلطات المحلية الجديدة غنتسن وغيره من أساتذة الجامعة.','وفي 7 مايو 1945 احتجزت\nالسلطات المحلية الجديدة غنتسن وغيره من أعضاء الجامعة.','The change names the day of detention in May and covers other members of the university. The draft limited them to professors and omitted the date.')
 ch(109,(16,20),(17,21),r"""كلما اقتربت~$\beta$ اقترابًا اعتباطيًا من~$0$، «اقترب بلا حد» مقدار
$f'(c)$ من الميل الذي نريده. ولذلك لا نحتاج
إلى النظر فيما يحدث \emph{عند}~$\beta = 0$؛ بل يكفينا النظر في
\emph{نزوع} $f'(c)$ حين تقترب~$\beta$ من~$0$.""",'Both mentions in the accepted account use the derivative at the fixed point. The varying difference quotient is an unmerged replacement.','PROPAGATION 1545')
 ch(109,37,37,37,'The accepted limit display uses an unpunctured neighborhood. The strict lower bound in the local formula comes from the proposed repair.','PROPAGATION 1546')
 ch(108,20,(18,21),r"""يجب أن نعرّف دالة~$h$ بوصفها نهاية متتالية من الدوال
$h_1$، $h_2$، $h_3$، \dots\@ نصف البناء
أولًا، ثم نبيّن أنه يملأ الفضاء، ثم نبيّن أنه منحنى.""",'The opening enumerates three approximations. The assertion of continuity and specified map types here anticipated a different proof.','PROPAGATION 1541.1')
 ch(108,22,(23,24),r"""نجعل مدى الدالة~$h$ مربع الوحدة~$\unitsquare$. وهذا أول
تقريب للدالة~$h$، أي~$h_1$:""",'The source speaks of the range and names the first approximation without a domain and codomain declaration.','PROPAGATION 1541.2')
 ch(108,34,39,r'البناء، أي~$h_2$:','The second stage of the construction is identified by its indexed name alone.','PROPAGATION 1541.3')
 ch(108,59,68,r'ننتقل الآن إلى~$h_3$. فكما صُنعت','The third figure likewise starts with the third approximant, without the additional mapping assertion.','PROPAGATION 1541.4')
 ch(108,(83,89),(95,117),r"""نرى الآن النمط العام لتعريف $h_{n+1}$ انطلاقًا من $h_n$.
وأخيرًا نعرّف المنحنى~$h$ \emph{نفسه} بالنهاية النقطية لهذه الدوال
المتعاقبة~$h_1$،~$h_2$، \dots\@ أي، لكل~$x \in \unitsquare$:
"""+eng(108,(87,89)).rstrip(),'The pointwise-limit paragraph uses the square as printed. The alternative parameterization via four contractions and closed cells has no accepted counterpart.','PROPAGATION 1542')
 ch(108,(90,106),(119,166),r"""نبيّن الآن أن هذا المنحنى يملأ الفضاء. فعند رسم المنحنى~$h_n$ نفرض
شبكة~$2^n \times 2^n$ على~$\unitsquare$. وبحسب مبرهنة فيثاغورس،
قطر كل خلية في الشبكة طوله
"""+eng(108,(93,95))+r"""
ومن الواضح أن~$h_n$ يمر بكل خلية من خلايا الشبكة. ومن ثم تبعد كل نقطة
في~$\unitsquare$ عن نقطة ما على~$h_n$ مسافةً مقدارها $2^{(\frac{1}{2}-n)}$
\emph{على الأكثر}. وقد عرّفنا~$h$ بوصفه نهاية الدوال~$h_1$،~$h_2$،
~$h_3$، \dots\@ لذلك فإن أقصى مسافة تبعدها أي نقطة عن~$h$ تُعطى بما يأتي:
"""+eng(108,(101,103))+r"""
أي إن كل نقطة في~$\unitsquare$ تبعد مسافة~$0$ عن~$h$. وبعبارة أخرى،
تقع كل نقطة من~$\unitsquare$ \emph{على} المنحنى. وهكذا يملأ~$h$ الفضاء!{}""",'The English space-filling argument appeals to diagonals and a limiting maximum distance. The added uniform convergence, continuity and subsequence arguments displace that passage.')
 ch(108,(117,148),(176,187),r"""وهذا تعريف حدسي إلى حد بعيد: فالمنحنى، حدسيًا، تصوير «أملس» يأخذ
خطًا معياريًا إلى المستوى~$\Real^2$. ودالتنا~$h$ تصوير بالفعل من~$\unitline$
إلى~$\Real^2$. فلا يبقى علينا إلا أن نبيّن أن~$h$ متصلة. وقد عرّفنا
الاتصال في~\olref[limits]{sec} باستعمال ترميز~$\epsilon$/$\delta$.
ونريد، بلغة عادية، أن نثبت ما يأتي: \emph{إذا عيّنتَ نقطة~$p$
في~$\unitsquare$، ومعها أي درجة دقة مطلوبة~$\epsilon$، أمكننا إيجاد
جزء مفتوح من~$\unitline$ بحيث تكون~$h(x)$ على مسافة أقل من~$\epsilon$
من~$p$ لأي~$x$ في ذلك الجزء المفتوح.}

فافترض إذن أنك عيّنتَ~$p$ و$\epsilon$. وهذا بمثابة رسم دائرة
مركزها~$p$ ونصف قطرها~$\epsilon$ على~$\unitsquare$. (قد تتجاوز
الدائرة حافة~$\unitsquare$، لكن ذلك لا يهم.) وتذكّر الآن أننا حين
وصفنا الدالة~$h_n$ رسمنا شبكة~$2^n \times 2^n$ على~$\unitsquare$.
ومن الواضح أنه مهما صغرت~$\epsilon$ فثمة~$n$ بحيث تقع خلية ما من
الشبكة~$2^n \times 2^n$ على~$\unitsquare$ بكاملها داخل الدائرة التي
مركزها~$p$ ونصف قطرها~$\epsilon$.

فخذ إذن هذا~$n$، وليكن~$I$ أكبر جزء مفتوح من~$\unitline$ تصوّره~$h_n$
بكامله داخل الخلية المعنية. (ومن الواضح أن~$(a,b)$ موجود، إذ سبق أن
لاحظنا أن~$h_n$ يمر بكل خلية من خلايا الشبكة~$2^n\times 2^n$.)
ويكفي الآن أن نبيّن أنه كلما كان~$x \in I$ وقعت النقطة~$h(x)$ في
الخلية نفسها. ولبيان \emph{هذا} يكفي أن نبيّن أن~$h_m(x)$ يقع في
الخلية نفسها لأي~$m > n$. لكن هذا واضح. فإذا تأملنا ما يحدث
للدالة~$h_m$ عندما يكون~$m > n$، رأينا أن «الجزء نفسه» بالضبط من فاصل
الوحدة يُصوَّر إلى الخلية ذاتها؛ وكل ما نفعله هو أننا نصوّره إلى تلك
المنطقة على نحو يزداد تمددًا وتعرجًا.""",'The continuity argument was replaced by a reference back to a different proof. Restore the description of the circle, the largest open part, and the behavior of each subsequent approximation.','PROPAGATION 1543')
 output('REPAIR_HISTORY.tsv')
