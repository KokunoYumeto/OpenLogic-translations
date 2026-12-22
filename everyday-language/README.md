# The Open Logic Text in everyday language

Open Logic is written in academic English, and most of our translations are in the academic form of their language. That form is nobody's mother tongue. A textbook assumes it without saying so, and that shuts out readers who could follow the logic perfectly well.

These versions start in the language people speak. The formal language comes in along the way, and it is learned like a second language: a term or a formal phrase appears where the text around it already shows what it means, and from then on it is used. The Open Logic Text puts its concepts in an order in which each builds on the ones before; here the words are meant to do the same. Every definition, theorem, proof, exercise and formula is there, and the definitions stay exact. By the end a reader should be able to go on in the academic version, which stays beside this one.

| Version | What there is |
| --- | --- |
| Dutch (*gewone mensentaal*) | Twelve of the nineteen parts, 803 pages, and three textbooks: [OpenLogic-nl](https://github.com/KokunoYumeto/OpenLogic-nl), [on openmaths.org](https://openmaths.org/editions/open-logic/nl/). The academic version is on the branch `nl`. |
| Hindi and Urdu, a sample | The chapter on sets, one text in two scripts: [Hindi (PDF)](hindi-urdu-sample/sets-everyday-hindi.pdf), [Urdu (PDF)](hindi-urdu-sample/sets-everyday-urdu.pdf), [LaTeX](hindi-urdu-sample/). |

**The Hindi and Urdu sample is being rewritten.** It replaces the terms by everyday words instead of leading up to them, and it calls a proper subset a "small subset", which is wrong: a proper subset of an infinite set can be just as large. Comments on the new version will be welcome [as an issue](https://github.com/KokunoYumeto/OpenLogic-translations/issues).

All of this was translated by AI, and no person has checked it. The Dutch version was made before the approach above was written down and has not been checked against it yet.

## One text for Hindi and Urdu

In everyday speech Hindi and Urdu are nearly the same language; in mathematics they have almost no term in common. So the sample was written once, with words both share: सेट / سیٹ (set), चीज़ / چیز (thing), ख़ासियत / خاصیت (property), सबूत / ثبوت (proof), तरतीब / ترتیب (order), गिनती के नंबर / گنتی کے نمبر (natural numbers). About 94% of its words are the same in both versions. The rest differ, such as सदस्य / رکن (element).

The term of the schoolbooks stands in brackets where a thing is first named, so that a reader finds the way to other books. Most of these terms are those of the class 11 mathematics book of India's NCERT, in its Hindi and Urdu editions (chapters 1, 2 and 4): अवयव / عنصر, उपसमुच्चय / ذیلی سیٹ, सम्मिलन / اتحاد, सर्वनिष्ठ / تقاطع, कार्तीय गुणन / کارتیزی حاصل ضرب.

In [hindi-urdu-sample](hindi-urdu-sample/), `common/` has the shared text and the list of words with their Urdu spelling; `common/make.py` makes `devanagari/` and `urdu/` from them. The files are laid out as in [`locale/`](https://github.com/OpenLogicProject/OpenLogic/blob/master/locale/LOCALIZATION.md) of the Open Logic Project and follow its English text at `7e5e3e66`.

## How to make one

1. Start from words the reader has. What people really say can be looked up: recorded conversations, film subtitles.
2. Learned words that add nothing ("codify", "licenses") become ordinary speech, in the whole book.
3. Phrases that carry the precision ("if and only if", "at most one") are introduced as carefully as a concept, and then used.
4. A concept starts with the situation, then gets its name, then its exact definition. After that the name is used.
5. An everyday word never takes the place of an exact one: it brings its own meaning along.
6. Check it in reading order: every word is either ordinary speech or has been introduced before. Compare every formula, label and reference with the English by script.

## Credits and licence

The Open Logic Text is by the [Open Logic Project](https://openlogicproject.org/) (Richard Zach and other contributors), under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); so are these versions. The Hindi and Urdu sample was written by Claude Opus 5.6 (Anthropic, effort max) for Floris Alderliefste. Who made the Dutch version is in its repository. `make.py` and `words.tsv` are in the public domain (CC0 1.0).
