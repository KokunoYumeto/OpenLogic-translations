r"""rel4.py <lang> <commit> <tag> <date words>: release notes for the seven-book release of bn, gu, jv or mr -> rel/<lang>_rel_tb7.md and its row in
rel/fork2_releases.tsv (lang, repo, commit, tag, title, prev). Fork 2 (bd601e4e, Claude Opus 5.6 at effort max), 21 Dec 2026."""
import sys,re,importlib
from pathlib import Path
F=Path('F:/olp_lang_20261220'); sys.path.insert(0,str(F)); sys.dont_write_bytecode=True
EN={'SLC':'Sets, Logic, Computation','IC':'Incompleteness and Computability','BD':'Boxes and Diamonds','ST':'Set Theory: An Open Introduction','IL':'Intermediate Logic','WI':'What If?','SPT':'Sequents, Proofs, Types'}
P={'SLC':'slc','IC':'ic','BD':'bd','ST':'settheory','IL':'il','WI':'wi','SPT':'spt'}; D={'SLC':'sets-logic-computation','IC':'incompleteness-computability','BD':'boxes-and-diamonds','ST':'set-theory','IL':'intermediate-logic','WI':'what-if','SPT':'sequents-proofs-types'}
A={'SLC':'Richard Zach','IC':'Richard Zach','BD':'Richard Zach','ST':'Tim Button','IL':'Michael Hallett, Richard Zach','WI':'Audrey Yap, Richard Zach','SPT':'Richard Zach'}
L={
'bn':dict(title='বাংলায় Open Logic Text ও সাতটি পাঠ্যবই ({date})',
 l1='OpenLogic-এর অনুবাদগুলির বিন্যাসে সম্পূর্ণ বাংলা পাঠ ও সাতটি পাঠ্যবই, সংস্করণ {c} থেকে অক্ষরবিন্যস্ত।',
 slc='- *{t}* ({a}: *{en}*-এর অনুবাদ): `{p}-screen-bn.pdf` (পর্দা), `{p}-print-bn.pdf` ও `{p}-print-cover-bn.pdf` (মুদ্রণ)',item='- *{t}* ({a}: *{en}*-এর অনুবাদ): `{p}-screen-bn.pdf`, `{p}-print-bn.pdf`, `{p}-print-cover-bn.pdf`',
 full='- সম্পূর্ণ পাঠ: `open-logic-complete-bn.pdf`',ch='`{prev}`-এর তুলনায় পরিবর্তন:',
 b=['- রিপোজিটরির বিন্যাস এখন OpenLogic-এর স্থানীয়করণগুলির মতো (LOCALIZATION.md)। আগের বিন্যাস `archive/codex-layout-2026-12-21` শাখায় আছে।',
    '- যেসব জায়গায় আগের সংস্করণে আমাদের নিজস্ব সংশোধন বা সংযোজন ছিল, সেখানে পাঠ আবার ইংরেজি পাঠ (Open Logic Project, সংস্করণ 0c87d6b9) অনুযায়ী করা হয়েছে।',
    '- ছয়টি নতুন পাঠ্যবই, `textbooks/<বই>/` ফোল্ডারে: ইংরেজি বইয়ের ফাইল এবং বইয়ের নিজস্ব পাঠের অনুবাদ।'],
 cr='মূল পাঠ [Open Logic Project](https://openlogicproject.org/) ও তার অবদানকারীদের। অনুবাদ ও অক্ষরবিন্যাস কৃত্রিম বুদ্ধিমত্তার কাজ; কোনো মানুষ তা পর্যালোচনা করেননি। *{slc}*-এর নিজস্ব পাঠ: OpenAI Codex (GPT-6.1 Sol ও GPT-6 Astra, reasoning effort ultra; GPT-6.3 Astra, reasoning effort max), বর্তমান ইংরেজি পাঠের সঙ্গে মিলিয়ে দেখেছে Claude Opus 5.6 (Anthropic, effort high); অন্য ছয়টি বইয়ের নিজস্ব পাঠ: Claude Opus 5.6 (Anthropic, effort max), আংশিকভাবে Gemini 4 Neon-এর (Google, effort extra high) খসড়া থেকে; অধ্যায়গুলি যে মডেলগুলি অনুবাদ ও সম্পাদনা করেছে, তাদের নাম [README](https://github.com/KokunoYumeto/{repo}#readme)-এ আছে। লাইসেন্স: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.bn); আলোকচিত্রগুলির নিজস্ব শর্ত আছে, যা বইগুলির শেষে দেওয়া আছে।'),
'gu':dict(title='ગુજરાતીમાં Open Logic Text અને સાત પાઠ્યપુસ્તકો ({date})',
 l1='OpenLogicના અનુવાદોની ગોઠવણીમાં સંપૂર્ણ ગુજરાતી પાઠ અને સાત પાઠ્યપુસ્તકો, આવૃત્તિ {c} પરથી તૈયાર કરેલાં.',
 slc='- *{t}* ({a}: *{en}*નો અનુવાદ): `{p}-screen-gu.pdf` (સ્ક્રીન), `{p}-print-gu.pdf` અને `{p}-print-cover-gu.pdf` (છાપકામ)',item='- *{t}* ({a}: *{en}*નો અનુવાદ): `{p}-screen-gu.pdf`, `{p}-print-gu.pdf`, `{p}-print-cover-gu.pdf`',
 full='- સંપૂર્ણ પાઠ: `open-logic-complete-gu.pdf`',ch='`{prev}`ની સરખામણીમાં ફેરફારો:',
 b=['- રિપોઝિટરીની ગોઠવણી હવે OpenLogicનાં સ્થાનિકીકરણો જેવી છે (LOCALIZATION.md). અગાઉની ગોઠવણી `archive/codex-layout-2026-12-21` શાખામાં છે.',
    '- જ્યાં અગાઉની આવૃત્તિમાં અમારા પોતાના સુધારા કે ઉમેરા હતા, ત્યાં પાઠને ફરી અંગ્રેજી પાઠ (Open Logic Project, આવૃત્તિ 0c87d6b9) પ્રમાણે કરવામાં આવ્યો છે.',
    '- છ નવાં પાઠ્યપુસ્તકો, `textbooks/<પુસ્તક>/`માં: અંગ્રેજી પુસ્તકની ફાઇલો અને પુસ્તકનાં પોતાનાં લખાણોનો અનુવાદ.',
    '- PDF હવે XeLaTeX વડે તૈયાર થાય છે.'],
 cr='મૂળ પાઠ [Open Logic Project](https://openlogicproject.org/) અને તેના યોગદાનકર્તાઓનો છે. અનુવાદ અને અક્ષરગોઠવણી કૃત્રિમ બુદ્ધિમત્તાનું કામ છે; કોઈ માણસે તેની સમીક્ષા કરી નથી. *{slc}*નાં પોતાનાં લખાણો: OpenAI Codex (GPT-6.1 Sol અને GPT-6 Astra, reasoning effort ultra; GPT-6.3 Astra, reasoning effort max), હાલના અંગ્રેજી પાઠ સાથે સરખામણી: Claude Opus 5.6 (Anthropic, effort high); બીજાં છ પુસ્તકોનાં પોતાનાં લખાણો: Claude Opus 5.6 (Anthropic, effort max), અંશતઃ Gemini 4 Neonના (Google, effort extra high) મુસદ્દા પરથી; પ્રકરણોનો અનુવાદ અને સંપાદન કરનારાં મૉડેલોનાં નામ [README](https://github.com/KokunoYumeto/{repo}#readme)માં છે. લાઇસન્સ: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); ફોટોગ્રાફની પોતાની શરતો છે, જે પુસ્તકોના અંતે આપેલી છે.'),
'jv':dict(title='Open Logic Text lan pitung buku ajar ing basa Jawa ({date})',
 l1='Tèks jangkep lan pitung buku ajar ing basa Jawa, disusun saka revisi {c}, kanthi tata letak terjemahan OpenLogic.',
 slc='- *{t}* (terjemahan saka *{en}*, anggitané {a}): `{p}-screen-jv.pdf` (layar), `{p}-print-jv.pdf` lan `{p}-print-cover-jv.pdf` (cithak)',item='- *{t}* (terjemahan saka *{en}*, anggitané {a}): `{p}-screen-jv.pdf`, `{p}-print-jv.pdf`, `{p}-print-cover-jv.pdf`',
 full='- Tèks jangkep: `open-logic-complete-jv.pdf`',ch='Owah-owahan katimbang `{prev}`:',
 b=['- Tata letak repositori saiki padha karo lokalisasi OpenLogic (LOCALIZATION.md). Tata letak sadurungé ana ing cabang `archive/codex-layout-2026-12-21`.',
    '- Ing panggonan-panggonan kang sadurungé isi koreksi utawa tambahané dhéwé, tèks wis dibalèkaké miturut tèks Inggris (Open Logic Project, revisi 0c87d6b9).',
    '- Enem buku ajar anyar ing `textbooks/<buku>/`: berkas-berkas buku Inggris lan terjemahan tèks khususé.'],
 cr='Tèks asliné karya [Open Logic Project](https://openlogicproject.org/) lan para kontributoré. Terjemahan lan tata letak digarap déning kacerdhasan gawéan; durung ana manungsa kang mriksa. Tèks khusus *{slc}*: OpenAI Codex (GPT-6.1 Sol lan GPT-6 Astra, reasoning effort ultra; GPT-6.3 Astra, reasoning effort max), dibandhingaké karo tèks Inggris saiki déning Claude Opus 5.6 (Anthropic, effort high); tèks khusus enem buku liyané: Claude Opus 5.6 (Anthropic, effort max), saka draf gawéané Gemini 4 Neon (Google, effort extra high); jeneng modèl-modèl kang nerjemahaké lan nyunting bab-babé ana ing [README](https://github.com/KokunoYumeto/{repo}#readme). Lisènsi: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); foto-foto duwé katemtuan dhéwé, kang kacathet ing pungkasan buku.'),
'mr':dict(title='मराठीत Open Logic Text आणि सात पाठ्यपुस्तके ({date})',
 l1='OpenLogic च्या भाषांतरांच्या मांडणीत संपूर्ण मराठी मजकूर आणि सात पाठ्यपुस्तके, {c} या आवृत्तीवरून तयार केलेली.',
 slc='- *{t}* ({a}: *{en}* चे भाषांतर): `{p}-screen-mr.pdf` (पडदा), `{p}-print-mr.pdf` आणि `{p}-print-cover-mr.pdf` (छपाई)',item='- *{t}* ({a}: *{en}* चे भाषांतर): `{p}-screen-mr.pdf`, `{p}-print-mr.pdf`, `{p}-print-cover-mr.pdf`',
 full='- संपूर्ण मजकूर: `open-logic-complete-mr.pdf`',ch='`{prev}` च्या तुलनेत बदल:',
 b=['- रिपॉझिटरीची मांडणी आता OpenLogic च्या स्थानिकीकरणांसारखी आहे (LOCALIZATION.md). आधीची मांडणी `archive/codex-layout-2026-12-21` या शाखेत आहे.',
    '- जिथे आधीच्या आवृत्तीत आमच्या स्वतःच्या दुरुस्त्या किंवा भर होती, तिथे मजकूर पुन्हा इंग्रजी मजकुराप्रमाणे (Open Logic Project, आवृत्ती 0c87d6b9) केला आहे.',
    '- सहा पाठ्यपुस्तके `textbooks/<पुस्तक>/` मध्ये: इंग्रजी पुस्तकाच्या फायली आणि पुस्तकाच्या स्वतःच्या मजकुरांचे भाषांतर. त्यांपैकी पाच नवी आहेत; *{il}* आता मूळ पुस्तकाच्या सध्याच्या आवृत्तीनुसार आहे.'],
 cr='मूळ मजकूर [Open Logic Project](https://openlogicproject.org/) आणि त्याच्या योगदानकर्त्यांचा आहे. भाषांतर आणि अक्षरजुळणी कृत्रिम बुद्धिमत्तेने केली आहे; कोणत्याही माणसाने त्याचे पुनरावलोकन केलेले नाही. *{slc}* चे स्वतःचे मजकूर: OpenAI Codex (GPT-6.1 Sol आणि GPT-6 Astra, reasoning effort ultra; GPT-6.3 Astra, reasoning effort max), सध्याच्या इंग्रजी मजकुराशी तुलना: Claude Opus 5.6 (Anthropic, effort high); इतर सहा पुस्तकांचे स्वतःचे मजकूर: Claude Opus 5.6 (Anthropic, effort max), अंशतः Gemini 4 Neon च्या (Google, effort extra high) मसुद्यावरून, आणि *{il}* साठी OpenAI Codex च्या (GPT-6.1 Sol, reasoning effort ultra) भाषांतरावरून; प्रकरणांचे भाषांतर आणि संपादन करणाऱ्या मॉडेलची नावे [README](https://github.com/KokunoYumeto/{repo}#readme) मध्ये आहेत. परवाना: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); छायाचित्रांच्या स्वतःच्या अटी आहेत; त्या पुस्तकांच्या शेवटी दिल्या आहेत.'),
}
# how far the text has been read next to the English, paragraph by paragraph (rounded to hundreds; counted from fork2/full)
CMP={'bn':'- এই প্রকাশের আগে প্রায় {t}টি অনুচ্ছেদের মধ্যে প্রায় {n}টি ইংরেজি পাঠের সঙ্গে এক-এক করে মিলিয়ে দেখা হয়েছে (Claude Opus 5.6, effort high)। বাকিগুলি মিলিয়ে দেখা চলছে; তার সংশোধন পরের প্রকাশে আসবে।',
'gu':'- આ પ્રકાશન પહેલાં આશરે {t} ફકરાઓમાંથી આશરે {n} ફકરા અંગ્રેજી પાઠ સાથે એક પછી એક સરખાવવામાં આવ્યા છે (Claude Opus 5.6, effort high). બાકીના ફકરાઓની સરખામણી ચાલુ છે; તેના સુધારા હવે પછીના પ્રકાશનમાં આવશે.',
'jv':'- Sadurungé rilis iki, udakara {n} saka {t} paragraf wis dibandhingaké siji-siji karo tèks Inggris (Claude Opus 5.6, effort high). Paragraf liyané isih dibandhingaké; koreksiné bakal metu ing rilis sabanjuré.',
'mr':'- या प्रकाशनापूर्वी सुमारे {t} परिच्छेदांपैकी सुमारे {n} परिच्छेद इंग्रजी मजकुराशी एकेक करून ताडून पाहिले आहेत (Claude Opus 5.6, effort high). उरलेल्या परिच्छेदांची तुलना सुरू आहे; तिच्यातून होणाऱ्या दुरुस्त्या पुढील प्रकाशनात येतील.'}
def compared(l):
    import json; E=json.load(open(F/'fork2/full/entries.json',encoding='utf-8')); done={int(p.stem) for p in (F/'fork2/full/EDITS').glob('*.txt')}; T=6684   # paragraphs with running text
    open_=0
    for f in (F/'fork2/full').glob('Q*/*.md'):
        if int(f.stem) in done: continue
        open_+=len(re.findall(r'(?m)^%s: (?!=$)'%l,f.read_text(encoding='utf-8')))
    return (T-open_)//100*100,T//100*100
def main(l,commit,tag,date,prev='v2026-12-21'):
    c=L[l]; repo=importlib.import_module('lang.'+l).REPO; m=F/'min'/l/'textbooks'; T={}
    for B in EN:
        T[B]=(m/D[B]/'README.md').read_text(encoding='utf-8').split('\n',1)[0].lstrip('# ').strip(); assert T[B],B
    f=dict(c='[`%s`](https://github.com/KokunoYumeto/%s/tree/%s)'%(commit[:7],repo,commit),prev=prev,repo=repo,slc=T['SLC'],il=T['IL'])
    o=[c['l1'].format(**f),'']+[c['slc' if B=='SLC' else 'item'].format(t=T[B],a=A[B],en=EN[B],p=P[B]) for B in EN]+[c['full'],'',c['ch'].format(**f),'']+[x.replace('{il}',T['IL']) for x in c['b']]+([CMP[l].format(n=format(compared(l)[0],','),t=format(compared(l)[1],','))] if compared(l)[0]<compared(l)[1] else [])+['',c['cr'].format(**f)]
    (F/'rel'/('%s_rel_fork2.md'%l)).write_bytes(('\n'.join(o)+'\n').encode('utf-8'))
    q=F/'rel/fork2_releases.tsv'; rows=[x for x in (q.read_text(encoding='utf-8').split('\n') if q.exists() else []) if x and not x.startswith(l+'\t')]
    q.write_bytes(('\n'.join(rows+['\t'.join([l,repo,commit,tag,c['title'].format(date=date),prev])])+'\n').encode('utf-8')); print(l,'written')
if __name__=='__main__': main(*sys.argv[1:])
