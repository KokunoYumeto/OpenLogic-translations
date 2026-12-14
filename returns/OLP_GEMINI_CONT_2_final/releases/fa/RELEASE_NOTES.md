# متن منطق باز به فارسی ایران / Open Logic Text in Iranian Persian

`fa-ir-olp-0722-a699128f-20261213`

این ویرایش هر ۷۲۲ واحد متن انگلیسی پروژه‌ی منطق باز در بازنگری `a699128f` را در بر دارد. کتاب کامل ۸۱۰ صفحه است. این ویرایش ۱۲۸۶ اصلاح پیشنهادی متن انگلیسی را در بر دارد که هنوز در دست بررسی نگهدارندگان متن اصلی‌اند و در پرونده‌ی `PROPOSED_CORRECTIONS_CARRIED.tsv` فهرست شده‌اند.

This edition covers all 722 units of the Open Logic Project’s English text at `a699128f`. The complete reader has 810 pages. This edition carries 1286 proposed corrections to the English text that are still under upstream review and are listed in `PROPOSED_CORRECTIONS_CARRIED.tsv`.

## دریافت و ویرایش / Reading and editing

| پرونده / File | محتوا / Contents | بایت / Bytes | SHA-256 |
| --- | --- | ---: | --- |
| `01-open-logic-fa-complete-a699128f.pdf` | کتاب کامل / Complete reader | 8247796 | `15f82cbb40966802f9c72a40183ce68615cf00771b683e09052132e4b9daec8b` |
| `02-open-logic-fa-repository-a699128f.zip` | مخزن ویرایش‌پذیر / Editable repository | 6008780 | `f9fa5af5d9e272cfa60889f602b5324225ed305159ad76c16b96171e32621d74` |

برای بررسی درستی هر دو پرونده از `SHA256SUMS.txt` استفاده کنید. برای ساخت کتاب با LuaLaTeX، محتوای مخزن را در `OpenLogic/locale/fa` قرار دهید و دستورهای `README.md` را اجرا کنید. نسخه‌های EPUB و HTML از [انتشار پیشین](https://github.com/KokunoYumeto/OpenLogic-fa-ir/releases/tag/fa-ir-olp-0722-complete-r11-20261001) همچنان در دسترس‌اند.

Use `SHA256SUMS.txt` to verify both files. To rebuild the book with LuaLaTeX, place the repository in `OpenLogic/locale/fa` and follow `README.en.md` for the 26.12 layout. The [earlier release](https://github.com/KokunoYumeto/OpenLogic-fa-ir/releases/tag/fa-ir-olp-0722-complete-r11-20261001) retains its EPUB and HTML editions.

## تغییرها و بررسی‌ها / Changes and checks

در سنجش با متن انگلیسی، بخش‌های افتاده را بازگرداندیم و اختلاف‌های گزاره‌ها، برهان‌ها و مثال‌ها را برطرف کردیم. در حروف‌چینی راست‌به‌چپ، ترتیب اجزای شکل‌های برهان و جای علامت پایان برهان را بررسی کردیم. چیدمان هر ۱۵۵۱ صفحه‌ی کتاب کامل، نسخه‌ی اشکال‌زدایی و دو بخش مستقلاً ساخته‌شده را بررسی کردیم. نسخه‌ی اشکال‌زدایی و دو بخش جداگانه برای آزمون ساخت به کار می‌روند.

The comparison with the English text restored omitted passages and corrected mismatches in statements, proofs and examples. The right-to-left layout checks included the order of material in proof figures and the placement of end-of-proof marks. We inspected all 1551 pages across the complete reader, the diagnostic reader and two standalone builds. The diagnostic and standalone PDFs serve as build checks. The complete reader is the only PDF in this release.

## پدیدآورندگان و مجوز / Credits and licence

متن انگلیسی را همکاران پروژه‌ی منطق باز نوشته‌اند. GPT-5.6 Sol in OpenAI Codex at reasoning effort ultra و GPT-6 Astra in OpenAI Codex at reasoning effort ultra نسخه‌های پیشین فارسی را ترجمه، تصحیح و حروف‌چینی کردند. GPT-6 Sol in OpenAI Codex at reasoning effort ultra یادداشت‌های انتشار را به فارسی برگرداند و در بازبینی‌های بعدی و آماده‌سازی نسخه‌های بازچینش‌پذیر مشارکت کرد. Claude Opus 5.5 (Anthropic) at effort max تغییرهای املایی اکتبر را اعمال کرد و ویرایش نوامبر را ساخت، وارسی و منتشر کرد. GPT-6 Astra (ChatGPT Pro mode) هر ۷۲۲ واحد را با متن انگلیسی نوامبر سنجید و بازبینی کرد و انتقال به ساختار جدید و مستندات آن را آماده کرد. Gemini 4 Neon (Google) at extra high effort به‌روزرسانی بر پایه‌ی a699128f، تنظیمات حروف‌چینی راست‌به‌چپ با LuaLaTeX و ابزارهای بسته‌بندی را آماده کرد. GPT-6 Astra (ChatGPT Pro mode) تغییرها و اصلاح‌های پیشنهادی را با منابع انگلیسی سنجید و این انتشار را آماده کرد. این ترجمه‌ی مستقل با هوش مصنوعی انجام شده است. ادعای بازبینی انسانی، بازبینی گویشور بومی یا تأیید پروژه‌ی منطق باز نداریم.

The Open Logic Project contributors wrote the English text. GPT-5.6 Sol in OpenAI Codex at reasoning effort ultra and GPT-6 Astra in OpenAI Codex at reasoning effort ultra translated, corrected and typeset the earlier Persian readers. GPT-6 Sol in OpenAI Codex at reasoning effort ultra localized the release notes and worked on later revisions and reflowable editions. Claude Opus 5.5 (Anthropic) at effort max applied the October spelling changes and built, checked and released the November revision. GPT-6 Astra (ChatGPT Pro mode) revised the 722 units against the November English text and prepared the layout migration and its documentation. Gemini 4 Neon (Google) at extra high effort prepared the update to a699128f, LuaLaTeX adjustments for right-to-left text and packaging tools. GPT-6 Astra (ChatGPT Pro mode) checked the changes and the proposed corrections against the English sources and prepared this release. This independent AI translation has no claim of human or native-speaker review or endorsement by the Open Logic Project.

متن و ترجمه‌ی فارسی با مجوز CC BY 4.0 عرضه می‌شوند. مجوزهای جداگانه‌ی قلم‌ها، عکس‌ها و تصویرها به قوت خود باقی‌اند.

The text and its Persian translation are licensed under CC BY 4.0. The separate notices for fonts, photographs and illustrations remain in effect.
