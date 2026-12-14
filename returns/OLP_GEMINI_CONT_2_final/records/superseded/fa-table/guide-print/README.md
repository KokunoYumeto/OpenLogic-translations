# متن منطق باز به فارسی ایران

ویرایش فارسی ایران هر ۷۲۲ واحد متن انگلیسی پروژه‌ی منطق باز در بازنگری `a699128f` را در بر دارد. این ویرایش ۱۲۸۶ اصلاح پیشنهادی متن انگلیسی را در بر دارد که هنوز در دست بررسی نگهدارندگان متن اصلی‌اند و در پرونده‌ی `PROPOSED_CORRECTIONS_CARRIED.tsv` فهرست شده‌اند.

متن انگلیسی را همکاران پروژه‌ی منطق باز نوشته‌اند. GPT-5.6 Sol in OpenAI Codex at reasoning effort ultra و GPT-6 Astra in OpenAI Codex at reasoning effort ultra نسخه‌های پیشین فارسی را ترجمه، تصحیح و حروف‌چینی کردند. GPT-6 Sol in OpenAI Codex at reasoning effort ultra یادداشت‌های انتشار را به فارسی برگرداند و در بازبینی‌های بعدی و آماده‌سازی نسخه‌های بازچینش‌پذیر مشارکت کرد. Claude Opus 5.5 (Anthropic) at effort max تغییرهای املایی اکتبر را اعمال کرد و ویرایش نوامبر را ساخت، وارسی و منتشر کرد. GPT-6 Astra (ChatGPT Pro mode) هر ۷۲۲ واحد را با متن انگلیسی نوامبر سنجید و بازبینی کرد و انتقال به ساختار جدید و مستندات آن را آماده کرد. Gemini 4 Neon (Google) at extra high effort به‌روزرسانی بر پایه‌ی a699128f، تنظیمات حروف‌چینی راست‌به‌چپ با LuaLaTeX و ابزارهای بسته‌بندی را آماده کرد. GPT-6 Astra (ChatGPT Pro mode) تغییرها و اصلاح‌های پیشنهادی را با منابع انگلیسی سنجید و این انتشار را آماده کرد. این ترجمه‌ی مستقل با هوش مصنوعی انجام شده است. ادعای بازبینی انسانی، بازبینی گویشور بومی یا تأیید پروژه‌ی منطق باز نداریم.

## ساخت و اصلاح

نسخه‌ی `a699128f` مخزن اصلی OpenLogic را بگیرید و این مخزن را در `OpenLogic/locale/fa` قرار دهید. دو فرمان نخست را در همین پوشه اجرا کنید تا متن کامل و نسخه‌ی اشکال‌زدایی ساخته شوند. فرمان‌های بعدی فصل مجموعه‌ها و بخش نخست آن را جداگانه می‌سازند. برای اصلاح متن، پرونده‌ی مربوط را در `content/` تغییر دهید و درخواست ادغام بفرستید. برای پیشنهاد معادل تازه، پس از بررسی `TERMS.tsv`، اصطلاح و معادل پیشنهادی را در یک مسئله بنویسید.

```sh
latexmk open-logic-complete
latexmk open-logic-debug
cd content/sets-functions-relations/sets
latexmk -lualatex sets
latexmk -lualatex basics
```

## Open Logic Text in Iranian Persian

All 722 units correspond to the English text at `a699128f`. This edition carries 1286 proposed corrections to the English text that are still under upstream review and are listed in `PROPOSED_CORRECTIONS_CARRIED.tsv`.

Check out OpenLogic at `a699128f`. Place this repository in `OpenLogic/locale/fa` and start in that directory. Use TeX Live with LuaLaTeX, latexmk and BibTeX, keep the bundled fonts in `fonts/` and make the DejaVu Sans Mono, Amiri, Latin Modern and TeX Gyre families available to LuaLaTeX. The first two commands build the reader and diagnostic PDF. The last two build a chapter and a section independently.

```sh
latexmk open-logic-complete
latexmk open-logic-debug
cd content/sets-functions-relations/sets
latexmk -lualatex sets
latexmk -lualatex basics
```

Use the corresponding filename for any part, chapter, or standalone section. The files in `include/` are templates loaded by content files.

Send a pull request changing a file under `content/`. For a terminology correction, consult `TERMS.tsv`, identify the token and its `set_in` location, and open an issue saying “term X should be translated as Y”. `STATUS.tsv` records the source revision and hashes.

The Open Logic Project contributors wrote the English text. GPT-5.6 Sol in OpenAI Codex at reasoning effort ultra and GPT-6 Astra in OpenAI Codex at reasoning effort ultra translated, corrected and typeset the earlier Persian readers. GPT-6 Sol in OpenAI Codex at reasoning effort ultra localized the release notes and worked on later revisions and reflowable editions. Claude Opus 5.5 (Anthropic) at effort max applied the October spelling changes and built, checked and released the November revision. GPT-6 Astra (ChatGPT Pro mode) revised the 722 units against the November English text and prepared the layout migration and its documentation. Gemini 4 Neon (Google) at extra high effort prepared the update to a699128f, LuaLaTeX adjustments for right-to-left text and packaging tools. GPT-6 Astra (ChatGPT Pro mode) checked the changes and the proposed corrections against the English sources and prepared this release. This independent AI translation has no claim of human or native-speaker review or endorsement by the Open Logic Project.

## Provenance and earlier instructions

The [Persian release record](edition/README.original.md) describes the earlier translation and revision history.

Use the commands above for this directory layout. The earlier instructions refer to previous versions.

[Contribution guide](CONTRIBUTING.md) · [Terminology](TERMS.tsv) · [Source status](STATUS.tsv) · [Historical migration record](README_MIGRATION.json)

[Persian publication files](EDITIONS.tsv)

[CITATION.cff](CITATION.cff) · [LICENSE.md](LICENSE.md)

[Earlier Persian guide](edition/README.before-instruction-migration.md) · [Earlier English guide](edition/README.en.before-instruction-migration.md)

The new documentation is licensed under CC BY 4.0.

## پرونده‌های خروجی / Output filenames (26.12)

- `open-logic-complete-fa.pdf`
- `open-logic-debug-fa.pdf`

The complete and diagnostic builds use the suffix `-fa`. The diagnostic PDF is for local checks.

<!-- olp-release:begin -->
## پرونده‌های انتشار / Release files

`fa-ir-olp-0722-a699128f-20261213`

- `01-open-logic-fa-complete-a699128f.pdf` — متن کامل فارسی / complete text, Persian (`latexmk open-logic-complete` → `open-logic-complete-fa.pdf`)
- `02-open-logic-fa-repository-a699128f.zip` — مخزن کامل این انتشار / this release's complete repository
- `SHA256SUMS.txt` — SHA-256

پرونده‌های انتشار پیشین [`fa-ir-olp-0722-complete-r11-20261001`](https://github.com/KokunoYumeto/OpenLogic-fa-ir/releases/tag/fa-ir-olp-0722-complete-r11-20261001) — از جمله خوانشگرهای EPUB و HTML — در همان انتشار در دسترس می‌مانند. The files of the earlier release [`fa-ir-olp-0722-complete-r11-20261001`](https://github.com/KokunoYumeto/OpenLogic-fa-ir/releases/tag/fa-ir-olp-0722-complete-r11-20261001), including its EPUB and HTML readers, remain available in that release.
<!-- olp-release:end -->
