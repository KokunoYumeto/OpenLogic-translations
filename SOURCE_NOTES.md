# Shared English source notes

## Errata harvest — 29 November 2026

[Every record of errors in the English that the translations left](evidence/ENGLISH_ERRATA_HARVEST_20261129.md), classified against 2e19d095: 2,817 issues, of which 1,265 are errors still in the English, corrected in [80 commits](https://github.com/KokunoYumeto/OpenLogic/compare/5985442...bbdc723) on the branch `translation-findings-harvest-20261129` of KokunoYumeto/OpenLogic ([the table](evidence/ENGLISH_ERRATA_HARVEST_20261129.tsv), [the patches](evidence/ENGLISH_ERRATA_HARVEST_PATCHES_20261129.tsv)). AI-produced (GPT-6 Astra, ChatGPT Pro mode); no human has reviewed it. Sent upstream as ten pull requests on 29 November ([#451](https://github.com/OpenLogicProject/OpenLogic/pull/451), [#452](https://github.com/OpenLogicProject/OpenLogic/pull/452), [#453](https://github.com/OpenLogicProject/OpenLogic/pull/453), [#454](https://github.com/OpenLogicProject/OpenLogic/pull/454), [#455](https://github.com/OpenLogicProject/OpenLogic/pull/455), [#456](https://github.com/OpenLogicProject/OpenLogic/pull/456), [#457](https://github.com/OpenLogicProject/OpenLogic/pull/457), [#458](https://github.com/OpenLogicProject/OpenLogic/pull/458), [#459](https://github.com/OpenLogicProject/OpenLogic/pull/459), [#460](https://github.com/OpenLogicProject/OpenLogic/pull/460)); their progress, commit by commit: [UPSTREAM_PRS_20261129.tsv](evidence/UPSTREAM_PRS_20261129.tsv). On 30 November, as Richard Zach asked, replaced by 22 smaller ones with the same changes, style apart from mathematics ([#463](https://github.com/OpenLogicProject/OpenLogic/pull/463) to [#484](https://github.com/OpenLogicProject/OpenLogic/pull/484)); every place with its pull request and what was wrong: [UPSTREAM_PRS_20261130.tsv](evidence/UPSTREAM_PRS_20261130.tsv).

## Cardinal arithmetic and choice — 30 September 2026

[Eight-report adjudication](evidence/SET_THEORY_SOURCE_REVIEW_20260930.md), [machine-readable findings](evidence/SET_THEORY_SOURCE_REVIEW_20260930.json), and [three local fixes](evidence/SET_THEORY_SOURCE_REVIEW_20260930.patch). Seven findings are supported; six already have Tamil aliases. The shared OLSTH-024 / TA-STH-041 malformed-formula claim is withdrawn: actual macro expansion gives an ordinary equinumerosity chain. The patch covers only the positive-exponent condition, sequence-definition referent and Hartogs carrier; separate proof-scope repairs are explained in the report. No additional upstream issue/comment was submitted. Review: OpenAI Codex — GPT-6 Astra, Ultra effort; no human review claimed.

These corrections are shared across Open Logic translations. They are not silent changes to the upstream source: each finding is bound to frozen revision `9620cc73f9c8e0ad003c514a5d3748f29611c4c0`, the raw source manifest, exact file hashes and line locators. Translation editions should cite the stable finding ID, retain the untouched English bytes in provenance, and distinguish source correction from translation choice.

The machine-readable audit is [SHARED_FUNCTIONS_SOURCE_AUDIT_20260904.json](evidence/SHARED_FUNCTIONS_SOURCE_AUDIT_20260904.json).

## Functions audit — 4 September 2026

### OLFUN-001 — left inverse requires an empty-domain qualification

`content/sets-functions-relations/functions/inverses.tex`, lines 62–84, claims that every injection `f: A -> B` has a left inverse. This is false when `A` is empty and `B` is nonempty: the empty map `emptyset -> {0}` is injective, but no map `{0} -> emptyset` exists. The proof itself chooses an element of `A`.

Use the simple corrected theorem “if `A` is nonempty and `f` is injective, then `f` has a left inverse.” The exact condition is that an injective `f: A -> B` has a left inverse iff `A` is nonempty or `B` is empty. State the correction in an adjacent editorial note.

### OLFUN-002 — principal square root is nonnegative

`function-basics.tex`, lines 64–71, calls the selected square root “positive” while defining it on all natural numbers. Open Logic defines the naturals to include zero; the principal square root of zero is zero. Translate this as the “nonnegative (principal) square root.” The preceding statement that each positive integer has two real square roots is correct.

### OLFUN-003 — n/x input typo

`function-basics.tex`, lines 103–107, introduces a natural number `n` and immediately describes the successors of `x`. Use one input variable consistently without changing the alpha-equivalent formula, and record the source typo.

### OLFUN-004 — graph is a relation between A and B

`functions-relations.tex`, lines 24–30 and 61–64, correctly defines the graph as a subset of `A x B` but then calls it a relation “on `A x B`.” Under the project's own definition, a binary relation on `U` is a subset of `U^2`. Use “a relation between `A` and `B`” or “a relation contained in `A x B`.”

### OLFUN-005 — two different restriction operations

The explicit function restriction in `functions-relations.tex`, lines 78–90, is correct: it keeps graph pairs whose input lies in `C`, equivalently `R_f intersect (C x B)`. The earlier relation restriction in `relations/operations.tex`, lines 20–32, is `R intersect C^2` and restricts both coordinates. The later claim that these are exact counterparts is therefore too strong.

For `A={0}`, `B={1}`, `f(0)=1`, and `C={0}`, the function-restriction graph is `{(0,1)}`, whereas `R_f intersect C^2` is empty. Preserve the correct function definition and qualify the analogy in prose or an adjacent note.

## Modal tableaux — 28 September 2026

The [three modal-tableau correction groups](evidence/MODAL_TABLEAUX_SOURCE_CORRECTIONS_20260928.md) merge the matching Tamil and Pashto reports. They repair a wrong signed modal conclusion, two misplaced prefix parentheses and a worked example incorrectly called axiom 5. The report includes permanent source links, a semantic justification and an apply-checked patch against current upstream. These groups have not been sent in a new upstream issue or comment. Audit: OpenAI Codex — GPT-6 Astra, Ultra effort; no independent human review is claimed.

## K-tableau completeness and countermodels — 28 September 2026

The [consolidated completeness/countermodel report](evidence/MODAL_COMPLETENESS_SOURCE_CORRECTIONS_20260928.md) records twelve correction groups already shared by the Tamil and Pashto editions: missing formula operands and prefixes, wrong truth signs and induction variables, a reversed tableau root, and a mislocated witness. One additional successor-prefix clarification is kept separate, not counted as a definite error. Permanent source links, exact replacements, a two-file patch and a reproducible finite semantic checker are included. No new upstream issue/comment was sent. Audit: OpenAI Codex — GPT-6 Astra, Ultra effort; no independent human review is claimed.

## Scope of the earlier Functions audit

This was a bounded source audit, not whole-corpus source certification. It does not independently certify any complete target-language edition. The source archive and all seven named files matched the frozen manifest byte-for-byte; details are in the linked JSON evidence.

## Intuitionistic tableaux — 29 September 2026

The [bounded source review](evidence/INTUITIONISTIC_TABLEAUX_SOURCE_FINDINGS_20260929.md) confirms eleven owner-reported treatments and one additional two-occurrence rule-label inconsistency. A four-file mechanical patch is included. The separately verified arbitrary-prefix-domain counterexample does not refute ordinary common-root entailment, and the patch is not a complete repair of that general scope gap. No new upstream issue/comment. Audit: OpenAI Codex — GPT-6 Astra, Ultra effort; no human review claimed.
