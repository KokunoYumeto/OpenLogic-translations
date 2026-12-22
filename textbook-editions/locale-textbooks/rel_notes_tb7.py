# rel_notes_tb7.py : release notes for the seven-book releases of zh, hi, te, tr, ps, pnb, ta, made from each language's previous
# release notes (scratchpad rel_<repo>.json): the commit, the opening line, the six new books after the SLC item, the changes and the
# credit for the six books' own texts. Writes rel/<lang>_rel_tb7.md and rel/tb7_releases.tsv (lang, repo, commit, tag, title).
import json, re, sys
from pathlib import Path
S = Path(sys.argv[1]); F = Path('F:/olp_lang_20261220')
EN = {'IC': 'Incompleteness and Computability', 'BD': 'Boxes and Diamonds', 'ST': 'Set Theory: An Open Introduction',
      'IL': 'Intermediate Logic', 'WI': 'What If?', 'SPT': 'Sequents, Proofs, Types'}
P = {'IC': 'ic', 'BD': 'bd', 'ST': 'settheory', 'IL': 'il', 'WI': 'wi', 'SPT': 'spt'}
L = {
 'zh': dict(repo='open-logic-zh-hans-cn', new='3b403e2db8ff1ccea1c835fa2127ec141bbbd336', tag='v2026-12-21.3',
   title='《开放逻辑文本》简体中文版与七本教科书（2026 年 12 月 21 日，第四版）',
   l1=('简体中文完整版与教科书，', '简体中文完整版与七本教科书，'),
   item='- 《{t}》（*{en}* 的译本）：`{p}-screen-zh.pdf`、`{p}-print-zh.pdf`、`{p}-print-cover-zh.pdf`',
   bullets=['- 新增六本教科书，位于 `textbooks/<书名>/`，采用 LOCALIZATION.md 的结构：英文原书的文件（Open Logic Project 修订号 0c87d6b9），书中自有的文本已译成中文。',
            '- 封面：译名压到封面插图的标题改用较小字号，与 Richard Zach 处理长标题的做法相同。'],
   credit=('教科书自身的前言、各章小结与术语表由 Gemini 4 Neon（Google，极高努力度，extra high effort）翻译；',
           '《集合、逻辑、计算》自身的前言、各章小结与术语表由 Gemini 4 Neon（Google，极高努力度，extra high effort）翻译；其余六本教科书的自有文本由 Claude Opus 5.5（Anthropic，effort xhigh）翻译；')),
 'hi': dict(repo='open-logic-hi', new='7746ee937bd862a0ed8045e837c0f63fa192e221', tag='v2026-12-21.2',
   title='हिन्दी में Open Logic Text और सात पाठ्यपुस्तकें (21 दिसंबर 2026, तीसरी रिलीज़)',
   l1=('हिंदी संपूर्ण पाठ और पाठ्यपुस्तक।', 'हिंदी संपूर्ण पाठ और सात पाठ्यपुस्तकें।'),
   item='- *{t}* (*{en}* का अनुवाद): `{p}-screen-hi.pdf`, `{p}-print-hi.pdf`, `{p}-print-cover-hi.pdf`',
   bullets=['- छह नई पाठ्यपुस्तकें, `textbooks/<पुस्तक>/` में, LOCALIZATION.md की व्यवस्था के अनुसार: अंग्रेज़ी पुस्तक की फ़ाइलें (Open Logic Project का संशोधन 0c87d6b9), और पुस्तक के अपने पाठों का अनुवाद।',
            '- आवरण: जहाँ अनूदित शीर्षक आवरण के चित्र तक पहुँच जाता था, वहाँ उसे छोटे आकार में रखा गया है, जैसा रिचर्ड ज़ैक लंबे शीर्षकों के लिए करते हैं।'],
   credit=('पाठ्यपुस्तक के अपने पाठों का अनुवाद Gemini 4 Neon (Google) ने अतिरिक्त उच्च प्रयास (extra high effort) पर किया है;',
           '*समुच्चय, तर्कशास्त्र, संगणना* के अपने पाठों का अनुवाद Gemini 4 Neon (Google) ने अतिरिक्त उच्च प्रयास (extra high effort) पर किया है; बाकी छह पाठ्यपुस्तकों के अपने पाठों का अनुवाद Claude Opus 5.5 (Anthropic) ने effort xhigh पर किया है;')),
 'te': dict(repo='OpenLogic-te-Telu-IN', new='4aaf48378ee662ed89de559744a75a54391fab58', tag='v2026-12-21.6',
   title='తెలుగులో Open Logic Text మరియు ఏడు పాఠ్యపుస్తకాలు (21 డిసెంబర్ 2026, ఏడవ విడుదల)',
   l1=('తెలుగులో పూర్తి పాఠం, పాఠ్యపుస్తకం:', 'తెలుగులో పూర్తి పాఠం, ఏడు పాఠ్యపుస్తకాలు:'),
   item='- *{t}* (*{en}*కు అనువాదం): `{p}-screen-te.pdf`, `{p}-print-te.pdf`, `{p}-print-cover-te.pdf`',
   bullets=['- ఆరు కొత్త పాఠ్యపుస్తకాలు, `textbooks/<పుస్తకం>/` లో, LOCALIZATION.md అమరికలో: ఇంగ్లీషు పుస్తకపు ఫైళ్లు (Open Logic Project కమిట్ 0c87d6b9), పుస్తకపు సొంత పాఠాల అనువాదంతో.',
            '- ముఖచిత్రాలు: అనువదించిన శీర్షిక ముఖచిత్రంలోని బొమ్మల వరకు దిగిన చోట, రిచర్డ్ జాక్ పొడవైన శీర్షికలకు చేసినట్లే, శీర్షిక చిన్న పరిమాణంలో అమర్చబడింది.',
            '- అధ్యాయ శీర్షికలోని మొదటి పదం కూడా విరగవచ్చు; కాబట్టి అంతఃప్రజ్ఞావాద వంటి పొడవైన పదాలు అంచు దాటవు.'],
   credit=('పాఠ్యపుస్తకపు సొంత పాఠాలను Claude Opus 5.5 (Anthropic, effort max) అనువదించింది;',
           '*సమితులు, తర్కం, గణన* సొంత పాఠాలను Claude Opus 5.5 (Anthropic, effort max) అనువదించింది; మిగిలిన ఆరు పాఠ్యపుస్తకాల సొంత పాఠాలను Claude Opus 5.5 (Anthropic, effort xhigh) అనువదించింది;')),
 'tr': dict(repo='OpenLogic-tr', new='7ed36a2810d8d5d76f574c92c4e63ff014f1cd9c', tag='v2026-12-21.6',
   title='Türkçe Open Logic Text ve yedi ders kitabı (21 Aralık 2026, yedinci sürüm)',
   l1=('Türkçe tam metin ve ders kitabı,', 'Türkçe tam metin ve yedi ders kitabı,'),
   item='- *{t}* (*{en}* kitabının çevirisi): `{p}-screen-tr.pdf`, `{p}-print-tr.pdf`, `{p}-print-cover-tr.pdf`',
   bullets=['- Altı yeni ders kitabı, `textbooks/<kitap>/` içinde, LOCALIZATION.md düzeninde: İngilizce kitabın dosyaları (Open Logic Project, 0c87d6b9 revizyonu) ve kitabın kendi metinlerinin çevirisi.',
            "- Kapaklar: çevrilmiş başlığın kapak resmine kadar indiği yerlerde başlık, Richard Zach'ın uzun başlıklar için yaptığı gibi daha küçük dizildi.",
            '- İlk sözcüğü satıra sığmayan bölüm ve kısım başlıkları («Hesaplanabilirlik», «İspatlayamıyorsanız») artık kenar boşluğunu aşmak yerine heceleniyor.'],
   credit=('ders kitabının kendi metinleri ekstra yüksek çaba düzeyinde Gemini 4 Neon (Google) tarafından;',
           '*Kümeler, Mantık, Hesaplama* kitabının kendi metinleri ekstra yüksek çaba düzeyinde Gemini 4 Neon (Google) tarafından; diğer altı ders kitabının kendi metinleri effort xhigh düzeyinde Claude Opus 5.5 (Anthropic) tarafından;')),
 'ps': dict(repo='openlogic-ps-Arab-PK', new='88e198c3ac2c8384c601e1b935ff120da100d49c', tag='v2026-12-21.4',
   title='Open Logic Text او اووه درسي کتابونه په پښتو (۲۱ ډسمبر ۲۰۲۶، پنځمه نسخه)',
   l1=('پښتو بشپړ متن او درسي کتاب،', 'پښتو بشپړ متن او اووه درسي کتابونه،'),
   item='- *{t}* (د *{en}* ژباړه): `{p}-screen-ps.pdf`، `{p}-print-ps.pdf` او `{p}-print-cover-ps.pdf`',
   bullets=['- شپږ نوي درسي کتابونه، په `textbooks/<کتاب>/` کښې، د LOCALIZATION.md په جوړښت: د انګليسي کتاب فايلونه (د Open Logic Project بياکتنه 0c87d6b9) او د کتاب د خپلو متنونو ژباړه۔',
            '- «relation symbol» اوس په ټولو ځايونو کښې «اړيکيز سمبول» ژباړل شوې ده (پخوا په اوو ځايونو کښې «اړوند سمبول»)۔',
            '- پوښونه: چېرته چې ژباړل شوی سرليک د پوښ تر انځور پورې رسېده، هلته په وړوکي ليک ليکل شوی، لکه څنګه چې ريچرډ زاک د اوږدو سرليکونو لپاره کوي۔'],
   credit=('د درسي کتاب خپل متنونه Claude Opus 5.5 (Anthropic, effort max)؛',
           'د *سټونه، منطق، محاسبه* خپل متنونه Claude Opus 5.5 (Anthropic, effort max)؛ د نورو شپږو درسي کتابونو خپل متنونه Claude Opus 5.5 (Anthropic, effort xhigh)؛')),
 'pnb': dict(repo='OpenLogic-pnb-Arab-PK', new='3315f7a64b7dcc04048c5ab8a478baf829210e0c', tag='v2026-12-21.3',
   title='Open Logic Text تے ست درسی کتاباں پنجابی وچ (21 دسمبر 2026، چوتھی ریلیز)',
   l1=('پنجابی (شاہ مکھی) وچ پورا متن تے درسی کتاب،', 'پنجابی (شاہ مکھی) وچ پورا متن تے ست درسی کتاباں،'),
   item='- *{t}* (*{en}* دا ترجمہ): `{p}-screen-pnb.pdf`، `{p}-print-pnb.pdf` تے `{p}-print-cover-pnb.pdf`',
   bullets=['- چھے نویاں درسی کتاباں، `textbooks/<کتاب>/` وچ، LOCALIZATION.md دی بنتر اُتے: انگریزی کتاب دیاں فائلاں (Open Logic Project دی نظرثانی 0c87d6b9) تے کتاب دے اپنے متناں دا ترجمہ۔',
            '- سرورق: جتھے ترجمہ کیتا عنوان سرورق دی تصویر تیکر اپڑدا سی، اوتھے اوہ نکے اکھراں وچ اے، جیویں رچرڈ زاک لمے عنواناں لئی کردے نیں۔',
            '- سیٹ تھیوری وچ «members» ہُݨ «رکناں» اے، «عنصراں» نئیں۔'],
   credit=('درسی کتاب دے اپنے متن، Gemini 4 Neon (Google) نے extra high effort نال؛',
           '*سیٹ، منطق، حساب* دے اپنے متن، Gemini 4 Neon (Google) نے extra high effort نال؛ باقی چھے درسی کتاباں دے اپنے متن، Claude Opus 5.5 (Anthropic) نے effort xhigh نال؛')),
 'ta': dict(repo='OpenLogic-ta-Taml-IN', new='10a102da550331b9035ba48eeb8e549dc36b339a', tag='v2026-12-21.3',
   title='தமிழில் Open Logic Text மற்றும் ஏழு பாடநூல்கள் (21 டிசம்பர் 2026, நான்காம் பதிப்பு)',
   l1=('தமிழ் முழு உரையும் பாடநூலும்.', 'தமிழ் முழு உரையும் ஏழு பாடநூல்களும்.'),
   item='- *{t}* (*{en}* இன் மொழிபெயர்ப்பு): `{p}-screen-ta.pdf`, `{p}-print-ta.pdf`, `{p}-print-cover-ta.pdf`',
   bullets=['- ஆறு புதிய பாடநூல்கள், `textbooks/<நூல்>/` இல், LOCALIZATION.md அமைப்பில்: ஆங்கில நூலின் கோப்புகள் (Open Logic Project திருத்தப்பதிப்பு 0c87d6b9), நூலுக்கே உரிய உரைகளின் மொழிபெயர்ப்புடன்.',
            '- அட்டைகள்: மொழிபெயர்த்த தலைப்பு அட்டைப் படம் வரை இறங்கிய இடங்களில், ரிச்சர்ட் சாக் நீண்ட தலைப்புகளுக்குச் செய்வதுபோல, தலைப்பு சிறிய அளவில் அமைக்கப்பட்டுள்ளது; துணைத்தலைப்பு 18pt.',
            '- அத்தியாயத் தலைப்பின் முதல் சொல்லும் பிரிக்கப்படலாம்; எனவே முழுமையின்மைக்கான போன்ற நீண்ட சொற்கள் ஓரத்தைத் தாண்டுவதில்லை.'],
   credit=('பாடநூலுக்கே உரிய உரைகளை Claude Opus 5.5 (Anthropic) அதிகபட்ச முயற்சி நிலையில் (effort max) மொழிபெயர்த்தது;',
           '*கணங்கள், தருக்கம், கணக்கீடு* நூலுக்கே உரிய உரைகளை Claude Opus 5.5 (Anthropic) அதிகபட்ச முயற்சி நிலையில் (effort max) மொழிபெயர்த்தது; மற்ற ஆறு பாடநூல்களுக்கே உரிய உரைகளை Claude Opus 5.5 (Anthropic) effort xhigh நிலையில் மொழிபெயர்த்தது;')),
}
rows = []
for lang, c in L.items():
    d = json.loads((S / ('rel_%s.json' % c['repo'])).read_text(encoding='utf-8')); body = d['body'].replace('\r\n', '\n'); prev = d['tagName']
    old = re.search(r'/tree/([0-9a-f]{40})\)', body).group(1)
    body = body.replace(old, c['new']).replace('`%s`' % old[:7], '`%s`' % c['new'][:7])
    assert body.count(c['l1'][0]) == 1, (lang, 'l1'); body = body.replace(c['l1'][0], c['l1'][1])
    assert body.count(c['credit'][0]) == 1, (lang, 'credit'); body = body.replace(c['credit'][0], c['credit'][1])
    lines = body.split('\n')
    i = next(k for k, x in enumerate(lines) if x.startswith('- ') and 'slc-screen-' in x)
    items = []
    for B in ('IC', 'BD', 'ST', 'IL', 'WI', 'SPT'):
        t = (F / 'tb7' / lang / 'readme' / (B + '.md')).read_text(encoding='utf-8').split('\n', 1)[0].lstrip('# ').strip()
        items.append(c['item'].format(t=t, en=EN[B], p=P[B]))
    lines = lines[:i + 1] + items + lines[i + 1:]
    h = next(k for k, x in enumerate(lines) if re.search(r'`v20\d\d-\d\d-\d\d(\.\d+)?`', x) and not x.startswith('- '))
    lines[h] = re.sub(r'`v20\d\d-\d\d-\d\d(\.\d+)?`', '`%s`' % prev, lines[h])
    k = h + 1
    while k < len(lines) and not lines[k].startswith('- '): k += 1
    e = k
    while e < len(lines) and lines[e].startswith('- '): e += 1
    lines = lines[:k] + c['bullets'] + lines[e:]
    (F / 'rel' / ('%s_rel_tb7.md' % lang)).write_bytes(('\n'.join(lines).rstrip('\n') + '\n').encode('utf-8'))
    rows.append('\t'.join([lang, c['repo'], c['new'], c['tag'], c['title'], prev]))
(F / 'rel' / 'tb7_releases.tsv').write_bytes(('\n'.join(rows) + '\n').encode('utf-8'))
print('written', len(rows))
