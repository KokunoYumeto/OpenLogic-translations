# SPDX-License-Identifier: MIT
"""Record the auxiliary-file comparison and preserve each intervening pass.
Run after proof_run.sh for each of the three CP09 continuations."""
from pathlib import Path as P
import csv,json,re,sys,shutil,hashlib
from pages import digest,redact
import fitz
D=P('run/records/ar')
A=D/'proof_tables'
earlier=P('cp/records/superseded/ar-tables')
def read(p):
 with p.open(newline='')as f:return list(csv.DictReader(f,delimiter='\t'))
def save(p,headers,rows):
 with p.open('w',newline='')as f:
  w=csv.writer(f,delimiter='\t',lineterminator='\n')
  w.writerow(headers.split());w.writerows(rows)
def comparison(pdf):
 """Leave both PDFs untouched. Ignore only one pair of engine dates and one paired file identifier."""
 data=pdf.read_bytes()
 date=r"D:\d{14}[+-]\d{2}'\d{2}'".encode()
 data,n=re.subn(rb'/CreationDate \(('+date+rb')\) /ModDate \(\1\)',b'/CreationDate (DATE) /ModDate (DATE)',data)
 data,m=re.subn(rb'/ID \[ <([0-9A-F]{32})> <\1> \]',b'/ID [ <ID> <ID> ]',data)
 assert n==m==1,(pdf.name,n,m)
 return hashlib.sha256(data).hexdigest()
def store(t):
 assert t in ['complete','complete_machrek','debug']
 base=P('arproofs')/t
 job='open-logic-'+t.replace('_','-')+'-ar'
 src=base/'locale/ar'
 out=A/t
 console=(base/'console').read_text(errors='replace')
 assert 'Latexmk: All targets' in console and (t=='debug' or (base/'COVERAGE_AUDIT.json').exists())
 count=len(re.findall(r"^Run number [0-9]+ of rule 'lualatex'",console,re.M))
 evidence=re.findall(r'^Output written on (\S+) \((\d+) pages?, (\d+) bytes',console,re.M)
 assert len(evidence)==count>0
 seeds={r['auxiliary']:r['sha256']for r in read(A/'INPUTS.tsv') if r['target']==t}
 assert seeds=={line.split()[1]:line.split()[0]for line in (base/'starting-aux.sha256').read_text().splitlines()}
 result=[];passes=[];comparisons=[]
 for name,h in seeds.items():
  assert digest(out/name)==h
  final=digest(src/name)
  result.append([t,count,name,h,final,'identical'if h==final else 'changed'])
 for i,(name,pages,size) in enumerate(evidence,1):
  trial=P('ar_temp')/f'proof{i}'/t/name
  pdf=src/name if i==count else trial
  if i==count and trial.is_file():assert digest(src/name)==digest(trial)
  log=pdf.with_suffix('.log')
  buf=log.read_text(errors='replace')
  event=re.search(r'Output written on (\S+) \((\d+) pages?, (\d+) bytes',buf)
  assert event and event.groups()==(name,pages,size)
  assert pdf.stat().st_size==int(size)
  with fitz.open(pdf)as doc:assert len(doc)==int(pages) and not doc.is_repaired
  if i<count:
   archive=D.parent/'superseded'/f'ar-tree{i}'/t
   archive.mkdir(exist_ok=True,parents=True)
   for f in (pdf,pdf.with_suffix('.aux')):
    dst=archive/f.name
    if dst.exists():assert digest(dst)==digest(f)
    else:shutil.copyfile(f,dst)
   short=archive/log.name
   short.write_text(redact(buf))
   assert str(P.cwd())not in short.read_text()
   save(archive/'PASS.tsv','pdf sha256 pages log_sha256 saved_log_sha256',[[name,digest(pdf),pages,digest(log),digest(short)]])
  passes.append([t,i,pages,size,digest(pdf),digest(log),digest(pdf.with_suffix('.aux')),'native' if i==count else 'intermediate'])
  comparisons.append([t,i,digest(pdf),comparison(pdf)])
 save(out/'CONVERGENCE.tsv','target passes file supplied_sha256 resulting_sha256 comparison',result)
 save(out/'PRINT_RUN.tsv','target pass pages bytes pdf_sha256 log_sha256 aux_sha256 state',passes)
 save(out/'PRINT_COMPARISON.tsv','target pass pdf_sha256 sha256_excluding_dates_and_id',[*comparisons])
 print(t,'Native streams and PDF structure stable except dates and paired file ID:',len({r[-1]for r in comparisons})==1)
 print(t,'verified',count,'native passes. Final',pages,'pages,',sum(r[-1]=='identical'for r in result),'of',len(result),'original auxiliary files identical.')
if __name__=='__main__':
 for arg in sys.argv[1:]:store(arg)
