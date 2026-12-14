# مشروع المنطق المفتوح بالعربية الفصحى المعاصرة

## Open Logic in Modern Standard Arabic

تضمّ هذه الطبعة الوحدات الـ722 على النص الإنجليزي المعتمد في `a699128f`. اختر ملفًا واحدًا من ملفّي الكتاب. عدد صفحات النسخة الدولية 765 وعدد صفحات نسخة المشرق 765. يختلف عرض الأرقام في الصيغ الرياضية وقد تختلف مواضع بعض العناوين بين الملفّين. تضمّ الحزمة الثالثة ملفات المصدر.

يضمّ فرع [main](https://github.com/KokunoYumeto/OpenLogic-ar/tree/main) الطبعة العربية الفصحى المعاصرة، وخُصّص فرع `ar-classical` للطبعة العربية التراثية. هذا الإصدار خاصّ بالطبعة المعاصرة. ويمكن الرجوع إلى [الإصدار السابق](https://github.com/KokunoYumeto/OpenLogic-ar/releases/tag/ar-openlogic-epubs-classical-20261201) للاطّلاع على ملفات EPUB الثلاثة والطبعة التراثية السابقة.

Both readers contain all 722 units of Open Logic 26.12 at the [accepted English revision](https://github.com/OpenLogicProject/OpenLogic/tree/a699128f273f258ed289b7219c29db3a037c4877). Choose the first PDF for international digits in mathematical expressions or the second for Arabic-Indic digits. The international reader has 765 pages and the Machrek reader has 765. A few headings fall on adjacent pages, so use each reader’s own contents and links.

This release updates Modern Standard Arabic on [main](https://github.com/KokunoYumeto/OpenLogic-ar/tree/main). The separate Classical Arabic edition uses the `ar-classical` branch. The [previous release](https://github.com/KokunoYumeto/OpenLogic-ar/releases/tag/ar-openlogic-epubs-classical-20261201) contains the earlier Classical Arabic reader and the three EPUBs.

## التنزيلات · Downloads

| Edition or source | File | Bytes | SHA-256 |
|---|---|---:|---|
| الأرقام الدولية · International notation | `01-open-logic-ar-international-a699128f.pdf` | 8,475,878 | `cc2ede922a7a841646e26e7d6161393492923c042f96654cbedb0ec6266f28ed` |
| الأرقام المشرقية · Machrek notation | `02-open-logic-ar-machrek-a699128f.pdf` | 8,498,037 | `77c57a73c38e2c9b1faa51e7a73064480e32a024e113c8a17d718f83117ae971` |
| المستودع القابل للتحرير · Editable repository | `03-open-logic-ar-repository-a699128f.zip` | 156,645,926 | `1527aee10506bf24ed01abeabff922320e7ac212de9e630a2aa3ecdb62361ca1` |

Verify the three downloads with `SHA256SUMS.txt`. The archive contains the localization in the common layout. For the shared English sources, use the pinned revision above and place the localization at `OpenLogic/locale/ar`. The release tag is `ar-olp-0722-a699128f-20261213`.

## التحقق · Verification

رُوجعت المراجع والصيغ والعناوين ومواقعها في ملفات الكتاب، وفُحصت صفحات النسختين ونسخة التشخيص. وشمل الفحص أيضًا فصل المجموعات وقسمه الأول عند بناء كل منهما على حدة. يحمل هذا الإصدار 13 تصحيحًا مقترحًا للنص الإنجليزي لا تزال قيد المراجعة في المشروع الأصلي، وهي مدرجة في `PROPOSED_CORRECTIONS_CARRIED.tsv`.

The source review covered the import graph, structural differences, labels, references, formulas, accepted changes and earlier proposed corrections. This edition carries 13 proposed corrections to the English text that are still pending upstream review, listed in `PROPOSED_CORRECTIONS_CARRIED.tsv`. The release also restores the order of Latin names, the direction of parentheses around equation labels and references, spacing in figures and tables, and titles in the PDF navigation panel.

The two complete LuaLaTeX builds, the 698-page diagnostic build and the standalone chapter and section passed the link and page checks. All 2,235 pages have visual inspection records. Where the same page number has the same image digest as an earlier inspection, that inspection stands. Each final log has zero TeX errors, missing characters, undefined references or citations, duplicate labels and boxes exceeding two points. The greatest excess was 0.87598 points. Some Type 1 math fonts lack explicit Unicode maps, so a copied formula may differ from its display. Consult the editable source for exact notation. The diagnostic reader is retained with the verification material.

## سجلات المراجعة السابقة · Earlier review records

لإعادة اختبارات مراجعة سبتمبر 2026 أو التحقق من حزمها، استعمل الملفات المحفوظة في المراجعة `3fb1de48cf72`. ولا يحتاج بناء النسختين الحاليتين إلى تلك الحزم.

To reproduce the September 2026 review or verify its original checksums, use the archived inputs at `3fb1de48cf72`. In particular, the September replay and publication checks use `90-ARABIC-REVIEW-COMPLETE-SOURCE.zip` from that snapshot. Both current readers build independently of those archives.

## الترجمة والترخيص · Translation and license

ألّف المساهمون في مشروع المنطق المفتوح النص الإنجليزي، وترجمه إلى العربية الفصحى المعاصرة GPT-5.6 Sol in OpenAI Codex at reasoning effort ultra. ووثّق GPT-6 Sol in OpenAI Codex at reasoning effort ultra اختيارات الترجمة وفهرسها وأتمّ كتاب EPUB السابق. وأعاد GPT-6.1 Sol in OpenAI Codex at reasoning effort ultra مقابلة النصين، وصحّح موضعين في قواعد المكمّمات، وأعاد بناء النسختين المعياريتين، وتحقّق من التصحيحين في كتب EPUB. وترجم GPT-6 Astra (ChatGPT Pro mode) تغييرات النص الإنجليزي في نوفمبر 2026، ثم أعدّ الانتقال إلى البنية الجديدة ووثّقها. وتولّى Claude Opus 5.5 (Anthropic) at effort max دمج تحديث نوفمبر وبناء النسختين والتحقّق منهما. وأعدّ Gemini 4 Neon (Google) at extra high effort التحديث الأوّلي إلى a699128f وإصلاحات التنضيد بنظام LuaLaTeX وأدوات إعداد حزمة الإصدار. وقابل GPT-6 Astra (ChatGPT Pro mode) الترجمة بالنص الإنجليزي المعتمد، وأعاد المواضع التي خالفته إلى ما يوافقه، وأعدّ هذا الإصدار. هذه ترجمة بالذكاء الاصطناعي، ولا ندّعي أنّها خضعت لمراجعة بشرية مستقلّة أو لمراجعة مستقلّة من ناطق بالعربية لغةً أمًّا.

The Open Logic Project contributors wrote the English text. GPT-5.6 Sol in OpenAI Codex at reasoning effort ultra translated the original text into Modern Standard Arabic. GPT-6 Sol in OpenAI Codex at reasoning effort ultra documented translation choices, indexed them and completed the earlier EPUB. GPT-6.1 Sol in OpenAI Codex at reasoning effort ultra compared the texts again, corrected two passages on quantifier rules, rebuilt both standard Arabic readers and checked the corresponding EPUB corrections. GPT-6 Astra (ChatGPT Pro mode) translated the November 2026 English changes and later prepared the layout migration and documentation. Claude Opus 5.5 (Anthropic) at effort max integrated, built and checked the November update. Gemini 4 Neon (Google) at extra high effort prepared the initial update to a699128f, LuaLaTeX typesetting fixes and packaging tools. GPT-6 Astra (ChatGPT Pro mode) checked the translation against the accepted English text, restored divergent passages and prepared this release. This is an AI translation. No independent human or native-speaker review is claimed.

The Open Logic Project text and translation are licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Original notices and the separate licenses of fonts, photographs and software apply.
