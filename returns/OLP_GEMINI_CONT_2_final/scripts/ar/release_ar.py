# SPDX-License-Identifier: MIT
"""Public release notes for the two Modern Standard Arabic readers."""
from credits import AI,AR,TAG,REPO,EPUB_TAG

def notes(pdfs,archive,readers,commit,sentences,standalone):
    targets = ['complete','complete_machrek','debug']
    assert len(commit)==40
    for k in targets:
        v=readers[k]
        assert v['automatic_gate'] and v['olp_links'] and v['pages']==v['pages_reviewed']
    intl,mach=pdfs['international'],pdfs['machrek']
    assert all(pdfs[k]['pages']==readers[t]['pages'] for k,t in [('international','complete'),('machrek','complete_machrek')])
    total=sum(g['pages'] for g in [*readers.values(),*standalone.values()])
    maximum=max(g['max_pt'] for g in [*readers.values(),*standalone.values()])
    names=['الأرقام الدولية · International notation','الأرقام المشرقية · Machrek notation','المستودع القابل للتحرير · Editable repository']
    rows='\n'.join(f"| {name} | `{p['asset']}` | {p['bytes']:,} | `{p['sha256']}` |" for name,p in zip(names,[intl,mach,archive]))
    return f"""# مشروع المنطق المفتوح بالعربية الفصحى المعاصرة

## Open Logic in Modern Standard Arabic

تضمّ هذه الطبعة الوحدات الـ722 على النص الإنجليزي المعتمد في `a699128f`. اختر ملفًا واحدًا من ملفّي الكتاب. عدد صفحات النسخة الدولية {intl['pages']} وعدد صفحات نسخة المشرق {mach['pages']}. يختلف عرض الأرقام في الصيغ الرياضية وقد تختلف مواضع بعض العناوين بين الملفّين. تضمّ الحزمة الثالثة ملفات المصدر.

يضمّ فرع [main]({REPO}/tree/main) الطبعة العربية الفصحى المعاصرة، وخُصّص فرع `ar-classical` للطبعة العربية التراثية. هذا الإصدار خاصّ بالطبعة المعاصرة. ويمكن الرجوع إلى [الإصدار السابق]({REPO}/releases/tag/{EPUB_TAG}) للاطّلاع على ملفات EPUB الثلاثة والطبعة التراثية السابقة.

Both readers contain all 722 units of Open Logic 26.12 at the [accepted English revision](https://github.com/OpenLogicProject/OpenLogic/tree/a699128f273f258ed289b7219c29db3a037c4877). Choose the first PDF for international digits in mathematical expressions or the second for Arabic-Indic digits. The international reader has {intl['pages']} pages and the Machrek reader has {mach['pages']}. A few headings fall on adjacent pages, so use each reader’s own contents and links.

This release updates Modern Standard Arabic on [main]({REPO}/tree/main). The separate Classical Arabic edition uses the `ar-classical` branch. The [previous release]({REPO}/releases/tag/{EPUB_TAG}) contains the earlier Classical Arabic reader and the three EPUBs.

## التنزيلات · Downloads

| Edition or source | File | Bytes | SHA-256 |
|---|---|---:|---|
{rows}

Verify the three downloads with `SHA256SUMS.txt`. The archive contains the localization in the common layout. For the shared English sources, use the pinned revision above and place the localization at `OpenLogic/locale/ar`. The release tag is `{TAG}`.

## التحقق · Verification

رُوجعت المراجع والصيغ والعناوين ومواقعها في ملفات الكتاب، وفُحصت صفحات النسختين ونسخة التشخيص. وشمل الفحص أيضًا فصل المجموعات وقسمه الأول عند بناء كل منهما على حدة. {sentences[0]}

The source review covered the import graph, structural differences, labels, references, formulas, accepted changes and earlier proposed corrections. {sentences[1]} The release also restores the order of Latin names, the direction of parentheses around equation labels and references, spacing in figures and tables, and titles in the PDF navigation panel.

The two complete LuaLaTeX builds, the {readers['debug']['pages']}-page diagnostic build and the standalone chapter and section passed the link and page checks. All {total:,} pages have visual inspection records. Where the same page number has the same image digest as an earlier inspection, that inspection stands. Each final log has zero TeX errors, missing characters, undefined references or citations, duplicate labels and boxes exceeding two points. The greatest excess was {maximum:g} points. Some Type 1 math fonts lack explicit Unicode maps, so a copied formula may differ from its display. Consult the editable source for exact notation. The diagnostic reader is retained with the verification material.

## سجلات المراجعة السابقة · Earlier review records

لإعادة اختبارات مراجعة سبتمبر 2026 أو التحقق من حزمها، استعمل الملفات المحفوظة في المراجعة `3fb1de48cf72`. ولا يحتاج بناء النسختين الحاليتين إلى تلك الحزم.

To reproduce the September 2026 review or verify its original checksums, use the archived inputs at `3fb1de48cf72`. In particular, the September replay and publication checks use `90-ARABIC-REVIEW-COMPLETE-SOURCE.zip` from that snapshot. Both current readers build independently of those archives.

## الترجمة والترخيص · Translation and license

{AR}

{AI}

The Open Logic Project text and translation are licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Original notices and the separate licenses of fonts, photographs and software apply.
"""
