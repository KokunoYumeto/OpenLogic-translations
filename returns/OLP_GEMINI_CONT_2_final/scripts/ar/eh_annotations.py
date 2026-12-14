# SPDX-License-Identifier: MIT
"""Retire superseded local annotations. The containing English changes are in the accepted history."""
from eh_repair import *
for i,n,why in [(173,70,'The accepted fixed-point construction already supplies the empty alternative. Its separate correction annotation is obsolete.'),(239,186,'The updated doubling-machine exercise now identifies the original example in the accepted text itself.'),(357,57,'The accepted temporal formation rule uses the future operator command. No local replacement of a bare letter remains.'),(405,71,'The rewritten substitution in the accepted result already has the formula marker in the second argument.'),(412,132,'The accepted truth-lemma argument names the equivalence lemma, retiring its former local referral.'),(423,42,'The accepted biconditional case closes its formula inside the induction argument, superseding the repair note.')]:
 if i==239:continue # Already removed in ST repair of unary numbers.
 h=commits[i-1]
 note=ar(h.f,n)
 assert note.lstrip().startswith('% تصحيح')
 serial(i,h.changed,note+'\n','',why)
if __name__=='__main__':output('REPAIR_ANNOTATIONS.tsv')
