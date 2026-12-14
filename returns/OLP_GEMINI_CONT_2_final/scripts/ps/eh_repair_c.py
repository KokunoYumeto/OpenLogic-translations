# SPDX-License-Identifier: MIT
"""Recover the truth-constant exercise selectors in the modal truth lemma."""
import eh_repair as v
from eh_repair import EN,commits,part,change,Path,sys,csv,rows
rows.clear()
change(413,(143,145),(144,144),part((EN/commits[412].f).read_text(),143,143),'The conjunction case is spelled correctly. Two preceding selectors for falsity and truth were omitted, hiding this exercise for those configurations.')
if __name__=='__main__':
 with (v.OUT/'REPAIR_C.tsv').open('w',newline='',encoding='utf8') as f:
  w=csv.writer(f,delimiter='\t',lineterminator='\n')
  w.writerow('edition file line english before after case reason hunk'.split());w.writerows(rows)
 if len(sys.argv)>1:v.apply(Path(sys.argv[1]),'--verify' in sys.argv)
