# SPDX-License-Identifier: MIT
"""Keep the single-figure test and document stopping the unused printing jobs before any pass finished."""
from pass_notes import *
def record():
 out=path/'ar-figure'
 p=Path('ar_temp/figure/test/locale/ar/fig-example-ar.pdf')
 out.mkdir(parents=True,exist_ok=True)
 data=[]
 shutil.copyfile(p,out/p.name)
 log=p.with_suffix('.log')
 assert 'OLP-LS-DIAGRAM=lower2pt' in log.read_text() and '1 page, 32600 bytes' in log.read_text() and p.stat().st_size==32600
 (out/log.name).write_text(redact(log.read_text()))
 src=R/'releases/ar/builds/debug'
 if not (src/'GATES.json').exists():src=path/'ar-initial/builds/debug'
 g=json.loads((src/'GATES.json').read_text())
 for n,pdf,page,note,result in [
 ('p266.png',src/g['pdf'],266,'Three pairs of dots below the word endings at the right and middle just meet the straight upper edge of the rounded frame.','fail'),
 ('p266b.png',src/g['pdf'],266,'The pointed lower corners of the two enlarged dot pairs at center align with the very top of the heavy horizontal stroke.','fail'),
 ('figprobe.png',p,1,'Two nested circles on each side, curved arrows and an intact caption below. The whole diagram moved down as a unit. The isolated line has different words so this checks the hook only.','pass')]:
  a=Path('ar_temp',n)
  shutil.copyfile(a,out/n)
  data.append([pdf.name,digest(pdf),page,n,digest(a),note,result])
 dump(out/'REVIEW.tsv','pdf pdf_sha256 page image image_sha256 observations verdict'.split(),data)
 for t in ('complete','complete_machrek','debug'):
  b=Path('arprint',t);log=b/'console'
  s=log.read_text(errors='replace')
  assert 'Output written on ' not in s
  dest=D/'progress/arprint'/t
  dest.mkdir(parents=True,exist_ok=True)
  for n in ['build-input.tsv','coverage-input.sha256','starting-aux.sha256']:shutil.copyfile(b/n,dest/n)
  (dest/'console.log').write_text(redact(s))
  (dest/'STOP.json').write_text(json.dumps(dict(target=t,bytes=log.stat().st_size,sha256=digest(log),last_bracket=re.findall(r'^\[(\d+)\]',s,re.M)[-1],state='stopped during first pass after confirming reversed delimiters in the temporal display of the previous diagnostic PDF'),indent=2)+'\n')
if __name__=='__main__':record()
