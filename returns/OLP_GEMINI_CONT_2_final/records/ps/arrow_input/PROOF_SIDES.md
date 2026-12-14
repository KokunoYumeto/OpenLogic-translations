# Relative order of split proof lines

The preceding Pashto complete and diagnostic PDFs are identified by their SHA-256 digests in TABLES_complete_old.tsv and TABLES_debug_old.tsv. They have been moved to run/records/superseded/ps-pairs/builds since the initial inspection. Each TSV records a split line, its English file and line, physical page, position among arrows on the page, and measured horizontal coordinates in PDF points.

The English tree has 369 such lines inside tables. Of the 38 modal rows, the first 18 belong to the selected branch with both modal operators primitive. The first-order table occurs twice. The diagnostic profile omits the four supplemental tables at the end. I compared the physical glyph runs on each of the following pages with the corresponding source, then used check_tables.py for the independent check of each row.

| Source basename | Complete page | Diagnostic page | Split lines per appearance |
| --- | ---: | ---: | ---: |
| propositional-rules.tex, propositional chapter | 101 | 94 | 8 |
| propositional-rules.tex, first-order chapter | 203 | 195 | 8 |
| more-rules.tex | 612 | 589 | 18 |
| rules-G1c.tex | 736 | 704 | 39 |
| rules-G3c.tex | 737 | 705 | 27 |
| rules-G2c.tex | 745 | 713 | 39 |
| rules-N2.tex | 782 | 749 | 38 |
| rules-tN2.tex | 805 | 771 | 22 |
| rules-tN3.tex | 808 | 774 | 22 |
| rules-G1i.tex | 886 | omitted | 37 |
| rules-G3i.tex | 887 | omitted | 29 |
| rules-LK.tex | 888 | omitted | 43 |
| rules-mG3i.tex | 889 | omitted | 27 |

All 357 complete and 221 diagnostic table lines have the expected order. The antecedent ends to the left of the arrow. For every nonempty succedent, its first character lies to the right and matches the character expected from the source. The five intended empty succedents appear on complete pages 886, 887 and 889 at exactly the lines called for in the English. Both sides were measured on each baseline with a vertical tolerance of 0.42 PDF point and a maximum adjacent gap of ten points. The smallest gap between the arrow and a nonempty right side was 4.427 points in the complete and 4.423 in the diagnostic reader. These checks address relative placement and the presence of adjacent material. The separate seven implications linking numbered properties in set theory are prose references. Their reversal is documented in run/records/superseded/ps-arrows.

To repeat the checks on these earlier files, run python -B run/scripts/ps/check_tables.py from the workspace root. To test a new pair after the final build, supply run/releases/ps/builds as the sole argument.

## Earlier Modern Standard Arabic non-table proofs

I also checked the earlier Arabic PDFs in run/records/superseded/ar-tables/builds. In each reader 79 split lines outside tables had their right side on the left of the arrow. These included the repeated propositional rules (15 twice) and structural rules (12 twice), the quantifier rules (8), identity (4), many-valued introduction (7 nonempty cases), and the admissibility exercise (6). Their physical pages are 88–89, 177–178, 190, 454 and 638 in complete, and 78–79, 165–166, 180, 433–434 and 603 in diagnostic. The two intentionally empty right sides in the many-valued introduction are excluded. The complete profile therefore had 431 reversals including 352 in tables. Diagnostic had 300 including 221 in tables. The ordinary displayed mathematical examples were distinguished from split lines. The substitution and its validation are being handled in the Arabic inference checks.
