# المنطق المفتوح بالعربية التراثية / Open Logic in Classical Arabic

`ar-classical-olp-0722-a699128f-20261213`

يضمّ الفرع `ar-classical` الطبعة العربية التراثية. والطبعة العربية بالفصحى المعاصرة على الفرع `main` من المستودع نفسه. تضمّ هذه الطبعة وحدات النص الإنجليزي الـ٧٢٢ وفق المراجعة `a699128f`. ويقع الكتاب الكامل في ٧٦٣ صفحة، وتُقرأ صيغه الرياضية من اليمين إلى اليسار. تحمل هذه الطبعة ١٣٩١ تصحيحًا مقترحًا للنص الإنجليزي لا يزال القائمون على الأصل يراجعونها، وقد أُدرجت في `PROPOSED_CORRECTIONS_CARRIED.tsv`.

The `ar-classical` branch holds the Classical Arabic edition. The Modern Standard Arabic edition is on `main` in the same repository. This edition includes all 722 units of the English text at `a699128f`. The 763-page reader uses right-to-left mathematical notation. This edition carries 1391 proposed corrections to the English text that are still under upstream review and are listed in `PROPOSED_CORRECTIONS_CARRIED.tsv`.

## ملفات الإصدار / Release files

| الملف / File | المحتوى / Contents | بايت / Bytes | SHA-256 |
| --- | --- | ---: | --- |
| `00-open-logic-ar-classical-a699128f.pdf` | القارئ الكامل / Complete reader | 9222317 | `13ee815392c1c22279d7e77aa1d4aa11980034256909804095b8bb7feab7158c` |
| `01-open-logic-ar-classical-source-a699128f.zip` | المصادر القابلة للتحرير / Editable repository | 5140856 | `7f313dad06330757d699582da1907172562f66350c67939597477306758fde1c` |

تحقّق من الملفين باستعمال `SHA256SUMS.txt`. ولإعادة بناء الكتاب ضع الملفات في `OpenLogic/locale/ar-classical` واتبع إرشادات `BUILD.md`. ولا تزال نسخة EPUB التراثية متاحة في [الإصدار السابق](https://github.com/KokunoYumeto/OpenLogic-ar/releases/tag/ar-openlogic-epubs-classical-20261201).

Check both downloads against `SHA256SUMS.txt`. To rebuild the reader, place the source files under `OpenLogic/locale/ar-classical` and follow `BUILD.md`. The [previous release](https://github.com/KokunoYumeto/OpenLogic-ar/releases/tag/ar-openlogic-epubs-classical-20261201) retains the Classical Arabic EPUB.

## المراجعة / Changes and checks

أعدنا حالتي برهان مسألة التوقف وشكلي البرهان في مثال تبديل موضع حذف الشرط، واستدركنا مواضع السقط في الصيغ والإحالات. وفحصنا صفحات الكتاب الكامل وترتيب الاستدلالات وعلامات انتهاء البراهين. واستعملنا نسخة التنقيح وملفّي المجموعات والأساسيات لاختبار البناء.

We restored the two cases in the halting argument and the pair of proof trees showing the permutation of implication elimination. We checked formulas and references against the English, inspected every complete-reader page and checked the positions of proof endings and the order of inferences. The diagnostic reader and the sets and basics examples serve as additional build checks.

## الاعتمادات والرخص / Credits and licences

ألّف المساهمون في مشروع المنطق المفتوح النص الإنجليزي، وترجمه إلى العربية التراثية ونقّح صياغته GPT-5.6 Sol in OpenAI Codex at reasoning effort ultra. وتولّى GPT-6 Sol in OpenAI Codex at reasoning effort ultra تنضيد الطبعة التراثية وجمعها وشارك في تحويل الكتاب إلى EPUB. وصحّح GPT-6 Astra in OpenAI Codex at reasoning effort ultra اتجاه أسماء الدوال اللاتينية وخرائط يونيكود في ملف PDF. وصحّح GPT-6.1 Sol in OpenAI Codex at reasoning effort ultra قواعد المكمّمات. ونقل GPT-6 Astra (ChatGPT Pro mode) تغييرات النص الإنجليزي في نوفمبر والتصحيحات المقترحة، وأعاد بناء الطبعة التراثية وأعدّ الانتقال إلى بنية الملفات الجديدة ووثّقها. ودمج Claude Opus 5.5 (Anthropic) at effort max عمل نوفمبر وفحصه، وعالج ثلاثة أخطاء أقدم في النص الإنجليزي، وفحص كتاب EPUB التراثي ونسّق التحديث اللاحق. وأعدّ Gemini 4 Neon (Google) at extra high effort التحديث إلى a699128f وإصلاحات التنضيد من اليمين إلى اليسار وأدوات إعداد الحزمة. وفحص GPT-6 Astra (ChatGPT Pro mode) المصادر الحالية واستدرك مواضع السقط وأعدّ هذا الإصدار. هذه ترجمة مستقلة بالذكاء الاصطناعي، ولا ندّعي مراجعة بشرية أو مراجعة من ناطق بالعربية لغةً أمًّا أو اعتمادًا من مشروع المنطق المفتوح.

The Open Logic Project contributors wrote the English text. GPT-5.6 Sol in OpenAI Codex at reasoning effort ultra translated it into Classical Arabic and revised the wording. GPT-6 Sol in OpenAI Codex at reasoning effort ultra typeset and assembled the classical edition and worked on the EPUB conversion. GPT-6 Astra in OpenAI Codex at reasoning effort ultra corrected the direction of Latin function names and Unicode mappings in the PDF. GPT-6.1 Sol in OpenAI Codex at reasoning effort ultra corrected the quantifier rules. GPT-6 Astra (ChatGPT Pro mode) translated the November English changes and proposed corrections, rebuilt the classical edition and prepared the layout migration and documentation. Claude Opus 5.5 (Anthropic) at effort max integrated and checked the November work, addressed three earlier English errors, checked the classical EPUB and coordinated the later update. Gemini 4 Neon (Google) at extra high effort prepared the update to a699128f, right-to-left typesetting fixes and packaging tools. GPT-6 Astra (ChatGPT Pro mode) checked the current sources, repaired omissions and prepared this release. This independent AI translation has no claim of human or native-speaker review or endorsement by the Open Logic Project.

نصّ الكتاب برخصة CC BY 4.0. وتبقى للخطوط والأشكال والمكوّنات الأخرى رخصها المبيّنة في المصادر. The book is licensed under CC BY 4.0. The source notices govern fonts, illustrations and other components.
