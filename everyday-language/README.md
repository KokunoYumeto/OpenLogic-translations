# The Open Logic Text in everyday language

Most of our translations are in the academic form of their language, as the original is. That form is nobody's mother tongue, and for many readers it is a second obstacle beside the logic. These versions use the language people speak. Every definition, theorem, proof, exercise and formula is there. They stand beside the academic versions and do not replace them.

| Version | What there is |
| --- | --- |
| Dutch (*alledaags Nederlands*) | The complete text, all seven textbooks, and a booklet with a page to read before each chapter: [OpenLogic-nl](https://github.com/KokunoYumeto/OpenLogic-nl), [on openmaths.org](https://openmaths.org/editions/open-logic/nl/). The academic version is in the same repository, on the branch `nl`. |
| Hindi (*बोलचाल की हिंदी*) | The complete text, all seven textbooks, and a booklet with a page to read before each chapter: [OpenLogic-hi-bolchal](https://github.com/KokunoYumeto/OpenLogic-hi-bolchal), [on openmaths.org](https://openmaths.org/editions/open-logic/hi-bolchal/). The formal version is [open-logic-hi](https://github.com/KokunoYumeto/open-logic-hi). |

**No person has checked them.** Both were made by AI, and neither we nor the models can tell how they read to somebody who grew up with the language. If you do, tell us what is wrong, stiff or hard to follow, or what works: in the issues of [the Dutch](https://github.com/KokunoYumeto/OpenLogic-nl/issues) or [the Hindi](https://github.com/KokunoYumeto/OpenLogic-hi-bolchal/issues) edition, in any language.

## How the words were chosen

A thing is called by an everyday word if there is one that means exactly that. If not, it gets the word that is said in class, and otherwise one we formed ourselves, marked as our own in the edition's list of terms. One thing keeps one name throughout the book. The Dutch gives the academic terms along the way; the Hindi gives the English word in brackets where a thing is first named, since that is the word a reader will meet elsewhere.

## The sample of 22 December: one chapter in Hindi and Urdu

Before the whole Hindi book there was [a sample of one chapter](hindi-urdu-sample/), one text in two scripts: [Hindi (PDF)](hindi-urdu-sample/sets-everyday-hindi.pdf), [Urdu (PDF)](hindi-urdu-sample/sets-everyday-urdu.pdf). **It has faults.** It puts everyday words in the place of the terms, and it calls a proper subset a "small subset", which is wrong: a proper subset of an infinite set can be just as large. For Hindi the edition above has taken its place.

The idea behind it still holds. In everyday speech Hindi and Urdu are nearly the same language; in mathematics they have almost no term in common. About 94% of the words of the sample are the same in both versions, such as सेट / سیٹ (set), चीज़ / چیز (thing), सबूत / ثبوت (proof) and तरतीब / ترتیب (order); the rest differ, such as सदस्य / رکن (element). In the folder, `common/` has the shared text and the list of words with their Urdu spelling, and `common/make.py` makes `devanagari/` and `urdu/` from them.

## Credits and licence

The Open Logic Text is by the [Open Logic Project](https://openlogicproject.org/) (Richard Zach and other contributors), under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); so are these versions. Which model made which part of the Dutch and the Hindi edition is in their repositories. The sample was written by Claude Opus 5.6 (Anthropic, effort max) for Floris Alderliefste. `make.py` and `words.tsv` are in the public domain (CC0 1.0).
