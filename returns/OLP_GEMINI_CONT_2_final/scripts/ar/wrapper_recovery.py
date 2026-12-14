# SPDX-License-Identifier: MIT
"""Preserve the first wrapper's post-processing failure separately from the producing engine logs."""
from trial_review import *
def resolve(t):
 base=Path('arbuilds',t);folder=Path('ar_temp/shell',t)
 dest=D/'toolchain/wrapper'/t;dest.mkdir(exist_ok=True,parents=True)
 s=(base/'console').read_text()
 assert 'No such file or directory' in s and 'credit-field-loader' in s
 (dest/'ERROR.log').write_text(redact(s))
 a=(folder/'verify.log').read_text()
 assert 'Nothing to do' in a and 'up-to-date' in a
 (dest/'VERIFY.log').write_text(redact(a))
 for f in ['FINISHED.tsv','PRE.sha256']:shutil.copyfile(folder/f,dest/f)
 stats=[r.split()for r in (folder/'PRE.sha256').read_text().splitlines()]
 assert len(stats)==6 and all(digest(base/'locale/ar'/r[1])==r[0] for r in stats)
 rows=(folder/'FINISHED.tsv').read_text().splitlines()
 assert len(rows)==2 and all(r.endswith(' 0')for r in rows)
 if t=='debug':
  full=folder/'console-session'
  assert full.stat().st_size>600000
  raw=full.read_text(errors='replace')
  (dest/'CAPTURE.log').write_text(redact(raw))
  dump(dest/'CAPTURE.tsv','bytes sha256 passes full_end_seen'.split(),[[full.stat().st_size,digest(full),raw.count("of rule 'lualatex'"),'yes' if 'Latexmk: All targets' in raw else 'no']])
 else:shutil.copyfile(base/'COVERAGE_AUDIT.json',dest/'COVERAGE_AUDIT.json')
def claim(add):
 for d in sorted((D/'toolchain/wrapper').glob('*')):
  t=d.name
  add('wrapper-'+t,'first cohort shell',t,'fail',str(d.relative_to(R))+'/ERROR.log '+digest(d/'ERROR.log'),f"After LuaLaTeX the first {t} job resumed an edited shell input at an obsolete offset. Its attempt to execute a TeX argument replaced the wrapper console. This was a shell error after the PDF was written.")
  add('verified-'+t,'post-build stability',t,'pass',str(d.relative_to(R))+'/VERIFY.log, FINISHED.tsv and PRE.sha256',f"The {t} records for LuaLaTeX and BibTeX both show zero exit status. An incremental latexmk verification reported all targets up to date. All six files, including the PDF and the producing engine log, kept their original hashes. "+('The debug transcript was captured separately.' if t=='debug' else 'These are superseded readers with the known reference failures.'))
if __name__=='__main__':
 for t in sys.argv[1:]:resolve(t)
