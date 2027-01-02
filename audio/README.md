# The Open Logic Text as sound

Complete Chapter 1 (**Sets**, 4 sections, 19 minutes 15 seconds total in English) is now recorded with read-along web pages, standalone MP3s, and spoken-word scripts, alongside the 83-chapter script readiness manifest against upstream `OpenLogicProject/OpenLogic` (`d156c9f97f`, 1 January 2027):

- **[Chapter 1 — Sets (Index Page)](https://kokunoyumeto.github.io/OpenLogic-translations/audio/Sets.html)** ([Sets.html](Sets.html))
  1. **Extensionality** (4 min 17 s): [Read-along player](https://kokunoyumeto.github.io/OpenLogic-translations/audio/Extensionality.html) · [Extensionality.mp3](Extensionality.mp3) · [Extensionality.txt](Extensionality.txt)
  2. **Subsets and Power Sets** (4 min 21 s): [Read-along player](https://kokunoyumeto.github.io/OpenLogic-translations/audio/Subsets_and_Power_Sets.html) · [Subsets_and_Power_Sets.mp3](Subsets_and_Power_Sets.mp3) · [Subsets_and_Power_Sets.txt](Subsets_and_Power_Sets.txt)
  3. **Some Important Sets** (3 min 07 s): [Read-along player](https://kokunoyumeto.github.io/OpenLogic-translations/audio/Some_Important_Sets.html) · [Some_Important_Sets.mp3](Some_Important_Sets.mp3) · [Some_Important_Sets.txt](Some_Important_Sets.txt)
  4. **Unions and Intersections** (7 min 30 s): [Read-along player](https://kokunoyumeto.github.io/OpenLogic-translations/audio/Unions_and_Intersections.html) · [Unions_and_Intersections.mp3](Unions_and_Intersections.mp3) · [Unions_and_Intersections.txt](Unions_and_Intersections.txt)
- **[83-Chapter Spoken Script Audit Manifest](chapters_83_audio_manifest.tsv)**: chapter-by-chapter comparison of the cleaned spoken scripts (600 editorial notes stripped) against `OpenLogicProject/OpenLogic` `master` (`d156c9f97f`).

In each read-along page, the sentence being read is highlighted, clicking or tapping any sentence plays from that point, and mathematical formulas can be toggled between symbolic notation and spoken words. Audio is embedded directly inside each `.html` page so a saved copy works offline.

The whole text can also be read aloud by your device's built-in voice in the [accessible English edition](https://kokunoyumeto.github.io/OpenLogic-translations/accessible/en/). Feedback and bug reports are welcome via [GitHub issues](https://github.com/KokunoYumeto/OpenLogic-translations/issues).

## Credits and licence

The source text is the [Open Logic Text](https://openlogicproject.org/people/) (`OpenLogicProject/OpenLogic`, commit `d156c9f97f0068cf964f5d8e6048b1a693c7ed23`). These recordings are an independent derivative adaptation and were not produced by the Open Logic Project.

- **Spoken formulas & Section 1.1 trial**: OpenAI Codex (GPT-6.3 Astra at reasoning effort max, building on the GPT-5.6 Sol accessible edition) and Whisper word-alignment check by Anthropic Claude Opus 5.6 (at effort max).
- **Sections 1.2–1.4 synthesis, Whisper verification & 83-chapter script audit**: Google Gemini 4 Hydrogen (at medium effort) under Google Gemini 4 Carbon (at high effort), 2 January 2027. Every new section passed CPU `faster-whisper` alignment (`corr >= 0.9989`) and JSDOM player verification (`0` errors).
- **Synthetic voice**: Kokoro-82M (Apache 2.0), voice `af_sarah`.
- **Licence**: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), matching the Open Logic Text.
