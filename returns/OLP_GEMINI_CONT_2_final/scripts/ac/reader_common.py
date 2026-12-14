# SPDX-License-Identifier: MIT
"""Classical Arabic physical reader paths and exact image identities."""
import csv,hashlib,os,json,re,sys
from pathlib import Path
import fitz
R=Path('run/records/ar-classical')
L=Path('run/releases/ar-classical')
BOOKS=('complete','debug')
TARGETS=(*BOOKS,'sets','basics')
def sha(p):
    with Path(p).open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def read(path):
    with path.open(newline='')as f:return list(csv.DictReader(f,delimiter='\t'))
def dump(path,header,rows):
    path.parent.mkdir(exist_ok=True,parents=True)
    with path.open('w',newline='')as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n')
        w.writerow(header.split())
        w.writerows(rows)
def load(path):return json.loads(path.read_text())
def save(path,obj):
    path.parent.mkdir(exist_ok=True,parents=True)
    path.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
def paths(t,root=None):
    assert t in TARGETS
    b=Path(root or os.getenv('BUILD_ROOT','acresolved'))/t
    src=b/'locale/ar-classical'
    if t in BOOKS:p=src/('open-logic-'+t+'-ar-classical.pdf')
    else:p=src/'content/sets-functions-relations/sets'/(t+'-ar-classical.pdf')
    return p,b,L/'builds'/t
def ascii_udf(pg):
    words=pg.get_text('words')
    return len(words),[word[4]for word in words if re.search(r'(?a:\budf\b)',word[4],re.I)]
def inspect_page(pg):
    text=pg.get_text()
    nd=sum(c[1]==0 for s in pg.get_texttrace()for c in s['chars'])
    w,placeholders=ascii_udf(pg)
    flags=re.findall(r'-NoValue-|!!(?:[a-zA-Z]*\{|\w+\})|(?<!\w)![A-Z](?:\b|_\d)|\\(?:olimport|printtoken|ollabel|olref|begin\{|end\{)|\ufffd',text)
    return w,nd,flags+placeholders
