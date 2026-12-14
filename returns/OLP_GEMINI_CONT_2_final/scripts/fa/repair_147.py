# SPDX-License-Identifier: MIT
"""Restore the accepted historical and mathematical passages in the middle group of changes."""
from edit_text import *
def fix(n,name,l,r,x,y,new,why):
 replace('history-'+str(n),'history/biographies/'+name,l,r,x,y,new,why,'superseded biographical account')
def bio():
 fix(150,'alfred-tarski',45,46,50,51,r"""\citep{Tarski1983} در دسترس‌اند. مقاله‌ها و چکیده‌های منتشرشده‌ی تارسکی در مجموعه‌ای
چهارجلدی گردآوری شده‌اند \citep{Tarski1981}.""",'The collected series is described by its published papers and abstracts. A claim about all original works is broader.')
 fix(152,'bertrand-russell',38,38,43,44,r"""خوشایند» یافته است. او به فعالیت‌های خود در راه صلح ادامه داد و در سال ۱۹۶۱ بار دیگر""",'The account says his activism continued. It does not characterize his views throughout his life.')
 fix('153a','ernst-zermelo',28,28,30,31,r"""احراز کرسی استادی را به دست آورد، اما تا یازده سال بعد به مقام استادیِ تمام نرسید؛""",'Distinguish eligibility from obtaining a full professorship.')
 fix('153b','ernst-zermelo',33,33,35,36,r"""۱۹۲۶ کرسی افتخاری دانشگاه فرایبورگ به او داده شد. در این دوره بر مبانی""",'The honorary appointment is dated 1926.')
 fix('153c','ernst-zermelo',36,41,40,46,r"""در مقاله‌هایش آشکارا از رویکردهای آنان انتقاد کرد. در سال ۱۹۳۵، دانشجویان نازی
او را به این دلیل که سلام هیتلری را درست به جا نیاورده بود گزارش کردند. او پیش از آنکه
مجوز تدریسش لغو شود، از تدریس در فرایبورگ کناره گرفت.

سال‌های پایانی زندگی زرملو با انزوا همراه بود. پس از کناره‌گیری از تدریس در ۱۹۳۵،
همچنان به ریاضیات کاربردی علاقه داشت. به روستا رفت و زندگی ساده‌ای داشت. در ۱۹۴۴ ازدواج کرد و""",'The reported incident precedes voluntary withdrawal from teaching and continuing interest in applied mathematics.')
 fix(155,'georg-cantor',30,33,31,36,r"""سال‌های پایانی زندگی به بیماری روانی مبتلا شد. از سال ۱۸۸۴ در بیمارستان بستری می‌شد و در سال‌های پایانی زندگی، دفعات
بستری شدنش بیشتر شد. انتقادهای شدید از کارش، از جمله به‌هم‌خوردن رابطه‌اش با
ریاضی‌دان لئوپولد کرونکر \OLPLatinParen{Leopold Kronecker}، ممکن است در بروز دوره‌های بیماری‌اش نقش داشته باشد. در این دوره‌ها ممکن بود علاقه‌اش را به ریاضیات از دست بدهد.
کانتور در دوره‌های افسردگی به فلسفه و ادبیات روی می‌آورد و حتی نظریه‌ای منتشر""",'Restore 1884, the tentative link with criticism, and the possible loss of interest during those episodes.')
 fix(157,'gerhard-gentzen',28,31,30,33,r"""به‌عنوان دستیار داوید هیلبرت \OLPLatinParen{David Hilbert} آغاز کرد. او دستگاه‌های
اشتقاق حساب سکوئنت و استنتاج طبیعی را در مقاله‌های
\emph{Untersuchungen \"{u}ber das logische Schlie\ss en I--II
  [پژوهش‌هایی درباره‌ی استنتاج منطقی، بخش‌های اول و دوم]} که در سال ۱۹۳۵ منتشر شدند، ارائه کرد. او در سال""",'Give the publication year and separate the presentation of the systems from his appointment.')
 fix(158,'gerhard-gentzen',42,43,49,50,r"""اشغال آلمان قیام کردند. در ۷ مه ۱۹۴۵، مقام‌های محلی جدید، گنتسن و شماری دیگر از اعضای
دانشگاه را بازداشت کردند. گنتسن به دلیل عضویت در سازمان‌های نازی به""",'The new local authorities took Gentzen and others into custody on 7 May 1945.')
 fix('162a','kurt-goedel',24,25,27,29,r"""گودل در سال ۱۹۲۴ تحصیل در دانشگاه وین را آغاز کرد. رساله‌ی دکتری‌اش را
در سال~۱۹۲۹ به پایان رساند و در سال~۱۹۳۰ مدرک دکتری گرفت. ابتدا قصد داشت فیزیک بخواند، اما به‌زودی""",'Distinguish completing the dissertation from receiving the doctorate a year later.')
 fix('162b','kurt-goedel',29,29,33,33,r"""مرتبه‌ی اول با همانی را اثبات کرد \citep{Godel1929}. در سال ۱۹۳۰،""",'Give the explicit date for the incompleteness results.')
 fix(164,'kurt-goedel',63,65,70,73,r"""آمده است. نوشته‌های منتشرشده‌ی گودل همراه با ترجمه‌ی انگلیسی آن‌ها در دو جلد نخست
\emph{مجموعه‌آثار} او آمده‌اند \citet{Godel1986,Godel1990}. جلد سوم حاوی گزیده‌ای از
نوشته‌های منتشرنشده‌ی اوست و جلدهای چهارم و پنجم به مکاتباتش اختصاص دارند.""",'The series separates published work and translations, selected unpublished work and correspondence across five volumes.')
 fix(147,'alan-turing',39,39,44,46,r"""یکی از همکارانش در بلچلی پارک، خواستگاری کرد. تورینگ اندکی پس از خواستگاری به او""",'The disclosure took place soon after the proposal rather than at the same moment.')
def wording():
 for n,f,l,x,old,new,reason in [
 (173,'computability/computability-theory/equiv-ce-defs',72,72,r'بازمی‌گرداند.}',r'بازمی‌گرداند.}{}','Supply the empty alternative of the TMs switch before the range proof.'),
 (179,'computability/computability',11,11,'در حال حاضر تنها فصل توابع بازگشتی تمرین دارد','هر دو فصل تمرین دارند','Both chapters include exercises.'),
 (212,'incompleteness/introduction/historical-background',46,53,r'کوشی (\lr{Cauchy})د','کوشید','An inserted personal name broke the Persian verb for attempted in the passage on Frege.'),
 (232,'turing-machines/machines-computations/combining-machines',21,23,'در بخش بعد','در فصل بعد','The halting problem occurs in the next chapter.'),
 (258,'turing-machines/undecidability/verification',175,171,r'$S_{\sigma_m}',r'$\Obj S_{\sigma_m}','The exception refers to the same object-language predicate as the displayed formula.'),
 (294,'second-order-logic/sol-and-set-theory/power-of-continuum',113,108,r'\lforall[z][R(x,z) \liff R(y,z)]',r'\lforall[z][(R(x,z) \liff R(y,z))]','Restore the scope of the universal quantifier over the entire biconditional.'),
 ('294-copy','second-order-logic/sol-and-set-theory/power-of-continuum',132,108,r'\lforall[z][R(x,z) \liff R(y,z)]',r'\lforall[z][(R(x,z) \liff R(y,z))]','Give the expanded code uniqueness clause retained under 478-11 the same quantifier scope as its defining occurrence.')]:
  s=(B/'content'/f).with_suffix('.tex').read_text().splitlines()[l-1]
  assert s.count(old)==1
  replace('sync-'+str(n),f,l,l,x,x,s.replace(old,new),reason,'untranslated accepted update')
if __name__=='__main__':
 bio();wording();apply()
