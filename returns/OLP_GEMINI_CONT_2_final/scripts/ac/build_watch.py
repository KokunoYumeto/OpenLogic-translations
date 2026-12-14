# SPDX-License-Identifier: MIT
"""Retain the log, recorder and PDF of every LuaLaTeX output."""
from pathlib import Path as P
import sys,subprocess,time,re,shutil
dest=P(sys.argv[1]);name=sys.argv[2]
import fitz
passes=0
match=None
with (dest/'console').open('wb') as f:
 proc=subprocess.Popen(sys.argv[3:],stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
 for line in proc.stdout:
  f.write(line)
  if line.startswith((b'[',b'!',b'Latexmk:',b'Output written')):f.flush()
  if line.startswith(b'Output written on '):
   assert not match
   match=re.match(rb'Output written on (\S+) \((\d+) pages?, (\d+) bytes',line)
   assert match
  # Output written precedes the PDF trailer flush. Wait for the driver's handoff.
  if b'Latexmk: Getting log file' in line:
   assert re.search(rb'OL-LAYOUT-RUNTIME-GUARDS=PASS;count=[0-9]+',line)
   with fitz.open(name+'.pdf') as proof:
    assert not proof.is_repaired and len(proof)
    count=len(proof)
   passes+=1
   folder=dest/'passes'/str(passes)
   folder.mkdir(parents=True)
   pdf=P(name+'.pdf')
   assert pdf.exists()
   for ext in ('pdf','fls','log','aux','toc','bbl','out','pcr','prb','thm','coverage.csv'):
    src=P(name+'.'+ext)
    if src.is_file():shutil.copyfile(src,folder/src.name)
   assert (folder/pdf.name).stat().st_size==pdf.stat().st_size
   print(time.strftime('%FT%TZ',time.gmtime()),dest.name,passes,count,'pages',flush=True)
   match=None
 rc=proc.wait()
 if rc:sys.exit(rc)
assert not match and passes and 'Latexmk: All targets'in (dest/'console').read_text(errors='replace')
