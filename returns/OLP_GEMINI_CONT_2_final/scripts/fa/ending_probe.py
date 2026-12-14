# SPDX-License-Identifier: MIT
"""Test end-mark placement using the same Persian proof contexts before and after a support-only change."""
from reader_common import *
import order_probe,figure_probe,st_qed,st_qed_aux,shutil
DEST=R/'ending_trials'
UNITS=[44,47,48,93,95,316,431,591,669]
STYLE=order_probe.STYLE
TRACE=br'''
\makeatletter
\AddToHook{begindocument/end}[olp-fa-trace]{%
 \let\OLPFaOldEnd\@endtheorem
 \def\@endtheorem{%
  \typeout{OLP-END=\InTheoType-\arabic{curr\InTheoType ctr}-\arabic{end\InTheoType ctr}-\ifhmode H\fi\ifvmode V\fi-\ifsetendmark T\else F\fi-\the\lastskip}%
  \OLPFaOldEnd}%
}
\DeclareHookRule{begindocument/end}{olp-fa-trace}{after}{olp-fa-rtl-polish}
\makeatother
'''
def prepare(src,variant):
 ctrl=(R/'proof_trials/fixed'/STYLE).read_bytes()+figure_probe.SUFFIX
 (src/STYLE).write_bytes(ctrl+((order_probe.D/'endings.tex').read_bytes()if variant=='fixed'else b'')+TRACE)
def collect(test,install):
 handles=[]
 for v in ['ctrl','fixed']:
  path=Path('fa_temp/reader')/test/v
  s=path/'locale/fa'
  base=DEST/v;base.mkdir(parents=True,exist_ok=True)
  for f in ('proofs.pdf','proofs.tex','proofs.coverage.csv','proofs.aux'):shutil.copyfile(s/f,base/f)
  logs=[]
  for i in (1,2):
   f=path/f'pass-{i}.log';log=f.read_text()
   assert 'Output written on proofs.pdf' in log and 'Missing character:' not in log and 'Overfull ' not in log
   logs.append([i,sha(f),0,0])
  dump(base/'PASSES.tsv','pass log_sha256 missing_character overfull',logs)
  pdf=base/'proofs.pdf';st_qed.check(pdf,base)
  try:st_qed_aux.check(pdf,pdf,base)
  except ValueError:
   if v=='fixed':raise
  info=load(base/'QED.json');assert info['numbered_proofs']>0
  style=(s/STYLE).read_bytes();assert style.endswith(TRACE)
  h=hashlib.sha256(style[:-len(TRACE)]).hexdigest()
  handles.append([v,sha(pdf),sha(base/'proofs.tex'),sha(base/'proofs.coverage.csv'),info['numbered_proofs'],info['located'],info['decision_counts'].get('inspect-side',0),h])
 assert handles[0][2:5]==handles[1][2:5] and handles[0][-2]>0 and handles[1][-2]==0
 dump(DEST/'TRIALS.tsv','layout pdf_sha256 driver_sha256 coverage_sha256 proof_starts endmarks inspect_side page_layout_sha256',handles)
 if install:
  a=order_probe.LOCALE
  assert sha(a/STYLE)==handles[0][-1]
  (a/STYLE).write_bytes(style[:-len(TRACE)])
  assert sha(a/STYLE)==handles[1][-1]
  dump(DEST/'CHANGES.tsv','file before_sha256 after_sha256 reason',[[STYLE,handles[0][-1],sha(a/STYLE),'Use physical left after centered displays and aligned rows. Supply the missing end mark after punctuation in the proof of irrationality in reals.tex.']])
if __name__=='__main__':
 test,v=sys.argv[1:]
 if v in ('collect','install'):collect(test,v=='install')
 else:order_probe.build(test,v,prepare,UNITS)
