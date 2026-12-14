# SPDX-License-Identifier: MIT
"""Repeat standalone checks after the display adjustment, transferring only exact numbered images."""
from reader_common import *
import pages,reader_checks,shutil
def carry(t):
 p,b,d=paths(t)
 assert b.parent==Path('fafinal')
 old=Path('run/records/superseded/fa-endings')
 earlier=old/'releases/fa'
 a=load(earlier/'builds'/t/'GATES.json')
 x=load(d/'GATES.json')
 assert a['pages']==x['pages'] and x['automatic_gate'] and a['automatic_gate']
 before=read(earlier/f'PAGE_RECORDS_{t}.tsv')
 receipt=[]
 for n,(r,s) in enumerate(zip(before,read(d/'IDENTITY.tsv'),strict=True),1):
  assert r['page']==s['page']==str(n)
  assert a['pdf_sha256']==r['pdf_sha256'] and x['pdf_sha256']==s['pdf_sha256']
  assert r['verdict']=='pass'
  f=f'{n:04d}.png'
  assert r['image_sha256']==s['image_sha256']==sha(earlier/'builds'/t/'view'/f)==sha(d/'view'/f)
  receipt.append([n,r['pdf_sha256'],s['pdf_sha256'],s['image_sha256'],sha(earlier/f'PAGE_RECORDS_{t}.tsv')])
 assert len(receipt)==a['pages']
 dump(d/'RETAINED_VIEWS.tsv','page earlier_pdf_sha256 pdf_sha256 image_sha256 earlier_page_records_sha256',receipt)
 shutil.copyfile(old/'review'/t/'notes001.txt',b/'review'/'notes001.txt')
 pages.bind(t)
 for x,y in zip(before,read(L/f'PAGE_RECORDS_{t}.tsv'),strict=True):
  assert all(x[k]==y[k]for k in x if k!='pdf_sha256')
 import st_qed_notes
 st_qed_notes.inspect(d/p.name,R/"structure/qed"/t,"record")
 reader_checks.detail_records(t)
 reader_checks.gate(t)
if __name__=='__main__':
 for t in sys.argv[1:]:carry(t)
