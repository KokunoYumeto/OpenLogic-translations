# Open Logic — پښتو / Pashto

`v1.2.0-olp-a699128f`

دا پښتو خپرونه د اوپن لاجک پروژې د منل شوي انګرېزي متن `a699128f` ټول ۷۲۲ واحدونه رانغاړي۔ بشپړ کتاب ۹۰۴ مخونه لري۔ په دې پښتو ګڼه کښې د انګرېزي متن ۲۴ وړانديز شوي سمونونه شته چې لا هم د اصلي پروژې تر کتنې لاندې دي او په `PROPOSED_CORRECTIONS_CARRIED.tsv` کښې لست شوي دي۔

This Pashto edition covers all 722 source units in the accepted English revision `a699128f`. The complete reader has 904 pages. This edition carries 24 proposed corrections to the English that are still under upstream review and are listed in `PROPOSED_CORRECTIONS_CARRIED.tsv`.

## لوستل او سمول / Reading and editing

| دوتنه / File | منځپانګه / Contents | بايټونه / Bytes | SHA-256 |
| --- | --- | ---: | --- |
| `01-open-logic-ps-complete-a699128f.pdf` | بشپړ پښتو کتاب / Complete reader | 5611787 | `7b9ed3303fe6add113e613f9387f9600c4e99105133a5dd561fb144edc976569` |
| `02-open-logic-ps-source-a699128f.zip` | د سمولو وړ سرچينې او اسناد / Editable sources and records | 55649162 | `f01e9cf73514f5b94d06b94f28449601002d7d93e6c009e1aef98a1a930170fc` |

د دواړو دوتنو د تاييد دپاره د `SHA256SUMS.txt` شمېرې وکاروئ۔ د سرچينو په بسته کښې د 26.12 بڼې LaTeX دوتنې او په `BUILD.md` کښې د کتاب د جوړولو لارښوونې شته۔ د پخوانۍ خپرونې بشپړ LaTeX او EPUB په هماغه خپرونه کښې موندلے شئ۔

Use `SHA256SUMS.txt` to verify the downloads. The ZIP contains the LaTeX sources in the 26.12 locale layout and build instructions in `BUILD.md`. The [earlier release](https://github.com/KokunoYumeto/openlogic-ps-Arab-PK/releases/tag/v1.1.2) retains its cumulative LaTeX and EPUB.

## کتنه / Checks

د بشپړ کتاب، د تېروتنو د موندنې د نسخې، د سټونو د څپرکي او د بنسټونو د برخې ټول ۱۷۴۴ مخونه کتل شوي دي۔ د څلورو واړو PDF دوتنو د تړنو او مخونو کتنه بريالۍ وه۔ د XeLaTeX د وروستي ځل د چلولو په رپوټونو کښې تېروتنه، ورک تورى، ناتعريف شوې حواله يا ماخذ، تکراري نښه او له ټاکلې پولې څخه تر دوو ټکو زيات وتلے بکس نشته۔ د لوستلو دپاره يوازې د بشپړ کتاب PDF ورکړل شوے دے۔

The visual review covered 1744 pages across the complete reader, the debug reader, the sets chapter and the basics section. All four PDFs passed the link and page checks. The final XeLaTeX logs show no TeX errors, missing characters, undefined references or citations, duplicate labels or boxes overfull by more than 2 pt. The complete PDF is the reader offered here.

## ونډه او جواز / Credits and licence

اصلي متن او پښتو ژباړه د CC BY 4.0 له مخې خپرېږي۔ د انځورونو، عکسونو او ليکبڼو جلا شرطونه او د ونډې يادونې پر ځاے پاتې دي۔

د انګرېزي متن ليکوالان د اوپن لاجک پروژې ونډه‌وال دي۔ د پښتو ژباړې ۱–۳۱۱ واحدونه GPT-5.6 Sol in OpenAI Codex at reasoning effort ultra ژباړلي دي۔ د ۳۱۲–۶۰۸ واحدونو ژباړه GPT-6 Sol in OpenAI Codex at reasoning effort ultra کړې ده۔ د ۶۰۹–۷۲۲ واحدونو ژباړه او د پخواني متن بياکتنه GPT-6.1 Sol in OpenAI Codex at reasoning effort ultra کړې ده۔ د ۲۰۲۶ کال د نومبر بدلونونه، د بڼې لېږد، د پي ډي اېف د تړنو کار او لارښودونه GPT-6 Astra (ChatGPT Pro mode) برابر کړي دي۔ د پخواني کار همغږي، يوځاے کول او کتنه Claude Opus 5.5 (Anthropic) at effort max کړې ده۔ د a699128f لومړنے سمون، له ښي نه کيڼ لوري ته د ليکدود سمونونه او د خپرونې لومړنۍ بسته Gemini 4 Neon (Google) at extra high effort چمتو کړې ده۔ GPT-6 Astra (ChatGPT Pro mode) له منل شوي انګرېزي متن سره پرتله کړې، توپير لرونکې برخې ئې بېرته ورسره برابرې کړې او اوسنۍ خپرونه ئې چمتو کړې ده۔ دا د مصنوعي ځيرکتيا ژباړه ده۔ د انسان يا د پښتو د مورنۍ ژبې د ويونکي د خپلواکې کتنې ادعا نۀ کېږي۔

The text and the Pashto adaptation are licensed under CC BY 4.0. The separate notices and licences for figures, photographs and fonts continue to apply.

The Open Logic Project contributors wrote the English text. GPT-5.6 Sol in OpenAI Codex at reasoning effort ultra translated units 1–311 into Pashto. GPT-6 Sol in OpenAI Codex at reasoning effort ultra translated units 312–608. GPT-6.1 Sol in OpenAI Codex at reasoning effort ultra translated units 609–722 and revised earlier material. GPT-6 Astra (ChatGPT Pro mode) carried out the November 2026 synchronization, layout migration, native PDF link work and documentation. Claude Opus 5.5 (Anthropic) at effort max coordinated, integrated and reviewed the earlier work. Gemini 4 Neon (Google) at extra high effort prepared the initial update to a699128f, right-to-left typesetting fixes and release package. GPT-6 Astra (ChatGPT Pro mode) checked the accepted English, restored divergent passages and prepared the current release. This is an AI translation. No independent human or native-speaker review is claimed.
