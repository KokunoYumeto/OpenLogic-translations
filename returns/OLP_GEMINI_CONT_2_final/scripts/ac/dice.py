# SPDX-License-Identifier: MIT
"""Retain the recorded zero case. Put the omitted single-die argument back beside it."""
from edit_text import *
def dice():
 p='methods/induction/induction-on-N'
 s=(B/('content/'+p+'.tex')).read_text().splitlines()
 assert 'للرمية الخالية' in s[58]
 a='\n'.join(s[58:60])
 extra=r"""ويثبت أيضًا ${\OLId{latin-looped}{P}}({\OLMathNumeral{1}})$ بالنظر في حجر نرد ذي ${\OLMathNumeral{6}}$ أوجه؛
فله الأوجه الستة كلها، وكل عدد بين ${\OLMathNumeral{1}}$ و~${\OLMathNumeral{6}}$ مرسوم على وجه منها.
فيمكن إذن بحجر واحد رمي أي عدد بين ${\OLMathNumeral{1}}$ و~${\OLMathNumeral{6}}$."""
 replace('one-die',p,59,60,60,68,a+'\n\n'+extra,'ES-FORM-10-15 accounts for the existing empty throw. It does not supply the English inspection of all six faces or the conclusion about one die. Restore that reasoning after the zero case.','omitted one-die proof')
if __name__=='__main__':
 dice()
 apply()
