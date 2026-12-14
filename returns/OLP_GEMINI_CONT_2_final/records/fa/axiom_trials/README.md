# Persian proof-ending check in the arithmetization chapter

The first complete print had a square above the right edge of the derivation-code equivalence. Page 379 of that provisional PDF and the control page of unit OLP-0288 show the same placement. It persisted after two isolated passes.

TRIALS.tsv gives the comparison. The isolated driver and the content unit have the same hashes in all six runs. Each setting used two LuaLaTeX passes. The omitted chapters leave unrelated references unresolved in these partial tests. Page 2 is preserved for each setting.

The unmodified Lua adapter for this comparison is the superseded layout in records/superseded/fa-endings/old-layout.lua. Each adapter-addition.lua is the matching suffix for its setting. The retained setting 3 changes the spacing inside this one display and preserves readable text-size mathematics. The square aligns with the left margin of the body and a clear gap separates it from the first letter. CHANGES.tsv records the exact installed adapter. The printed textbook input is untouched.

FIRST_PRINT_VIEWS.tsv points to the inspected pages of the two provisional jobs. The missing square in the cardinal arithmetic argument and the diagnostic margin note crossing the Banach–Tarski reference occurred before positions stabilized. The first-print proof tables, link flags, and PDF and auxiliary files are retained here. In the second complete print with the old layout the 774 numbered proofs all regained their markers. The square on page 379 remained on the right. See second-complete/QED.tsv and its auxiliary binding. The separate final-reader gates require agreement of each numbered proof with an end mark, correct margin positions and full link clearance.

The chapter and section builds were repeated after the support change. RETAINED_VIEWS.tsv in each new standalone build binds its images to the previously inspected pages at the same physical numbers. The preceding copies and inspection sheets are in records/superseded/fa-endings.

Code is MIT licensed. Textual records are under CC BY 4.0.
