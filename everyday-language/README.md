# The Open Logic Text in everyday language

Most of our translations are in the academic form of their language, as the original is. That form is nobody's mother tongue, and for many readers it is a second obstacle beside the logic. These versions use the language people speak. Every definition, theorem, proof, exercise and formula is there. They stand beside the academic versions and do not replace them.

| Version | What there is |
| --- | --- |
| Dutch (*gewone mensentaal*) | Twelve of the nineteen parts, 803 pages, and three textbooks: [OpenLogic-nl](https://github.com/KokunoYumeto/OpenLogic-nl), [on openmaths.org](https://openmaths.org/editions/open-logic/nl/). The academic version is on the branch `nl`. |
| Hindi and Urdu, a sample | The chapter on sets, one text in two scripts: [Hindi (PDF)](hindi-urdu-sample/sets-everyday-hindi.pdf), [Urdu (PDF)](hindi-urdu-sample/sets-everyday-urdu.pdf), [LaTeX](hindi-urdu-sample/). |

**The Hindi and Urdu sample is a first try, and it has faults.** It puts everyday words in the place of the terms, and it calls a proper subset a "small subset", which is wrong: a proper subset of an infinite set can be just as large. Comments are welcome [as an issue](https://github.com/KokunoYumeto/OpenLogic-translations/issues).

All of this was translated by AI, and no person has checked it.

## One text for Hindi and Urdu

In everyday speech Hindi and Urdu are nearly the same language; in mathematics they have almost no term in common. So the sample was written once, with words both share: सेट / سیٹ (set), चीज़ / چیز (thing), ख़ासियत / خاصیت (property), सबूत / ثبوت (proof), तरतीब / ترتیب (order), गिनती के नंबर / گنتی کے نمبر (natural numbers). About 94% of its words are the same in both versions. The rest differ, such as सदस्य / رکن (element).

The term of the schoolbooks stands in brackets where a thing is first named, so that a reader finds the way to other books. Most of these terms are those of the class 11 mathematics book of India's NCERT, in its Hindi and Urdu editions (chapters 1, 2 and 4): अवयव / عنصر, उपसमुच्चय / ذیلی سیٹ, सम्मिलन / اتحاد, सर्वनिष्ठ / تقاطع, कार्तीय गुणन / کارتیزی حاصل ضرب.

In [hindi-urdu-sample](hindi-urdu-sample/), `common/` has the shared text and the list of words with their Urdu spelling; `common/make.py` makes `devanagari/` and `urdu/` from them. The files are laid out as in [`locale/`](https://github.com/OpenLogicProject/OpenLogic/blob/master/locale/LOCALIZATION.md) of the Open Logic Project and follow its English text at `7e5e3e66`.

## Credits and licence

The Open Logic Text is by the [Open Logic Project](https://openlogicproject.org/) (Richard Zach and other contributors), under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); so are these versions. The Hindi and Urdu sample was written by Claude Opus 5.6 (Anthropic, effort max) for Floris Alderliefste. Who made the Dutch version is in its repository. `make.py` and `words.tsv` are in the public domain (CC0 1.0).
