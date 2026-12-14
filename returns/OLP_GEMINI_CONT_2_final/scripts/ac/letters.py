# SPDX-License-Identifier: MIT
"""Separate letter counts for identifiers and for mathematical markup."""
from text_audit import *
def native(t):
 t=formulas.OLID_GREEK.sub(r"\\\1",t)
 for rx in (formulas.NUM1,formulas.NUM2,formulas.OLID,formulas.RM):t=rx.sub(r'\1',t)
 return t.replace(r'\olfileid[ar-classical]',r'\olfileid')
def comparison(base,source):
 rows=list(csv.DictReader((base/'STRUCTURE.tsv').open(),delimiter='\t'))
 out=[];flag=0
 for r in rows:
  n=r['file']
  a=int(r['en_letters']);b=int(r['ar_letters'])
  c=structural.count_struct(native((source/n).read_text(encoding='utf-8-sig')))['letters']
  isflag='letters' in r['flags']
  flag+=isflag
  out.append([flag if isflag else '',n,a,b,c,r['ratio_to_median']])
 median=statistics.median(r[4]/r[2] for r in out if r[2]>=200)
 with (base/'NORMAL_LETTERS.tsv').open('w')as f:
  w=csv.writer(f,delimiter='\t')
  w.writerow('index file en_letters source_letters normalized_letters raw_ratio normalized_ratio median'.split())
  for r in out:
   v=r[4]/r[2]/median if r[2] else 1
   w.writerow(r+[round(v,5),median])
   if v<.72 and r[2]>=300:print(r[0],r[1],round(v,4))
 print('median',median,'initial flags',flag)
if __name__=='__main__':
 base=P('run/records/ar-classical/structure')
 current='current' in sys.argv
 comparison(base/('current'if current else'base'),P('work/locale/ar-classical' if current else 'trees/ar-classical'))
