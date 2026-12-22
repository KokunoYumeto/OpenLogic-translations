# The Open Logic Text in everyday language

Most of our translations are written in the academic form of their language, as the original is. For many readers that form is a second obstacle beside the logic. An everyday-language version says the same thing in the words and sentences people use when they talk. Nothing is left out: every definition, theorem, proof, exercise and formula is there. It stands beside the academic version and does not replace it.

| Version | What there is |
| --- | --- |
| Dutch (*gewone mensentaal*) | Twelve of the nineteen parts, 803 pages, and three textbooks: [OpenLogic-nl](https://github.com/KokunoYumeto/OpenLogic-nl), [on openmaths.org](https://openmaths.org/editions/open-logic/nl/). The academic version is on the branch `nl`. |
| Hindi and Urdu, a sample | The chapter on sets, one text in two scripts: [Hindi (PDF)](hindi-urdu-sample/sets-everyday-hindi.pdf), [Urdu (PDF)](hindi-urdu-sample/sets-everyday-urdu.pdf), [LaTeX](hindi-urdu-sample/). |

**If you read Hindi or Urdu:** is the sample easy to read? Which words or sentences sound odd? Please [open an issue](https://github.com/KokunoYumeto/OpenLogic-translations/issues). Whether the rest of the book follows depends on that. All of this was translated by AI, and no human has checked it.

## How much plainer they are

The same sections in both versions, counted without the formulas:

| | Words per sentence | Sentences of more than 30 words | Words among the 2,000 commonest of film subtitles |
| --- | --- | --- | --- |
| Dutch, academic (342 sections) | 16.1 | 8.0% | 71% |
| Dutch, everyday | 12.1 | 1.7% | 75% |
| Hindi, academic (chapter on sets) | 17.9 | 7.0% | 73% |
| Hindi, everyday | 12.1 | 2.1% | 87% |

These numbers say that the sentences are shorter and the words more common. They do not say whether the text sounds natural or is understood better; only readers can. In a study of plain-language summaries with 2,288 German-speaking readers, those who read everyday wording answered 69% of the questions correctly, against 62% for technical terms with a glossary ([Kerwer et al. 2021](https://doi.org/10.1525/collabra.18898)).

The subtitle counts are those of [FrequencyWords](https://github.com/hermitdave/FrequencyWords) (OpenSubtitles 2018).

## One text for Hindi and Urdu

In everyday speech Hindi and Urdu are nearly the same language; in mathematics they have almost no term in common. So the sample was written once, with words both share: सेट / سیٹ (set), चीज़ / چیز (thing), ख़ासियत / خاصیت (property), सबूत / ثبوت (proof), तरतीब / ترتیب (order), गिनती के नंबर / گنتی کے نمبر (natural numbers). About 94% of its words are the same in both versions. The rest differ, such as सदस्य / رکن (element).

The term of the schoolbooks stands in brackets where a thing is first named, so that a reader finds the way to other books. Most of these terms are those of the class 11 mathematics book of India's NCERT, in its Hindi and Urdu editions (chapters 1, 2 and 4): अवयव / عنصر, उपसमुच्चय / ذیلی سیٹ, सम्मिलन / اتحاد, सर्वनिष्ठ / تقاطع, कार्तीय गुणन / کارتیزی حاصل ضرب.

In [hindi-urdu-sample](hindi-urdu-sample/), `common/` has the shared text and the list of words with their Urdu spelling; `common/make.py` makes `devanagari/` and `urdu/` from them. The files are laid out as in [`locale/`](https://github.com/OpenLogicProject/OpenLogic/blob/master/locale/LOCALIZATION.md) of the Open Logic Project and follow its English text at `7e5e3e66`.

## How to make one

1. Go straight to the plainest complete version, from the English text. A version halfway between academic and everyday language gains little.
2. Collect how people talk: counts of words in film subtitles, recorded conversations. Check each choice of words against them. A style guide alone is not enough: our attempt in English followed one, hardly differed from the original, and was withdrawn.
3. One thought per sentence; the reader is "you"; say what is done and who does it; explain a term when it first comes up, and then use it.
4. Keep every formula, label and reference, and compare them with the English by script.
5. Have the whole text read once more, only for the language.

## Credits and licence

The Open Logic Text is by the [Open Logic Project](https://openlogicproject.org/) (Richard Zach and other contributors), under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); so are these versions. The Hindi and Urdu sample was written by Claude Opus 5.6 (Anthropic, effort max) for Floris Alderliefste. Who made the Dutch version is in its repository. `make.py` and `words.tsv` are in the public domain (CC0 1.0).
