# SPDX-License-Identifier: MIT
"""Render the omitted tokens in the PDF navigation panel from the exact LaTeX headings.
Append one inverse-checked revision, then recompute the linked audit digest only after
all prior PDF objects, links and rendered pages have passed on the updated file.
"""
from reader_common import *
from links import fields,raster
from outline_archive import ROOT
from outline_titles import outline
import gzip,shutil,tempfile,subprocess
def apply(t):
 src,b,d=paths(t)
 pdf=d/src.name
 cert=pdf.with_suffix('.olp-links.json.gz')
 proof=json.loads(gzip.decompress(cert.read_bytes()))
 assert proof['status']=='pass' and proof['final_pdf_sha256']==sha(pdf)
 if 'outline_revision'in proof:
  assert sha(d/'OUTLINE.tsv')==proof['outline_revision']['changes_sha256']
  return
 subprocess.run(['bash','run/scripts/resources.sh','Classical Arabic outline and all objects '+t],check=True)
 hold=ROOT/t/'builds';hold.mkdir(parents=True,exist_ok=True)
 old=hold/pdf.name
 for x in (pdf,cert):
  if not (hold/x.name).exists():shutil.copyfile(x,hold/x.name)
  assert sha(x)==sha(hold/x.name)
 with tempfile.TemporaryDirectory(dir=b)as tmp:
  revised=Path(tmp)/pdf.name
  shutil.copyfile(old,revised)
  with fitz.open(revised)as doc:
   changes=outline(doc,src.with_suffix('.toc'));menu=doc.get_toc(False)
   assert changes and len({r[1]for r in changes})==len(changes)
   for i,x,sec,key,p,title,new,why in changes:
    assert title!=new and new.strip()==new and why
    assert menu[i-1][1:3]==[title,p]
    assert menu[i-1][3]['xref']==x
   for i,x,sec,key,p,title,new,why in changes:
    kind,ref=doc.xref_get_key(x,'Title')
    if kind=='xref':assert doc.xref_object(int(ref.split()[0])).lower()==fitz.get_pdf_str(title).lower()
    else:assert (kind,ref)==('string',title)
    doc.xref_set_key(x,'Title',fitz.get_pdf_str(new))
   doc.saveIncr()
  with revised.open('rb')as f:assert hashlib.sha256(f.read(old.stat().st_size)).hexdigest()==proof['final_pdf_sha256']
  expected={row[1]:row[6]for row in changes}
  with fitz.open(old)as a,fitz.open(revised)as c:
   assert not c.is_repaired and a.resolve_names()==c.resolve_names()
   for x in range(1,a.xref_length()):
    if x in expected:
     assert fields(a,x,{'Title'})==fields(c,x,{'Title'}) and c.xref_get_key(x,'Title')==('string',expected[x])
    else:
     assert a.xref_object(x)==c.xref_object(x),x
     if a.xref_is_stream(x):assert a.xref_stream_raw(x)==c.xref_stream_raw(x)
   for x in range(a.xref_length(),c.xref_length()):assert c.xref_get_key(x,'Type')[1]=='/XRef'
   for u,v in zip(a.get_toc(False),c.get_toc(False),strict=True):
    assert u[0]==v[0]and u[2:]==v[2:]and v[1]==expected.get(u[3]['xref'],u[1])
   print(t,'outline and objects',len(expected),a.xref_length(),flush=True)
   for u,v,r in zip(a,c,proof['pages'],strict=True):
    assert u.get_links()==v.get_links() and u.read_contents()==v.read_contents()
    assert raster(v)==r['RGB_sha256'],v.number
  dump(d/'OUTLINE.tsv','bookmark xref section destination page native_title rendered_title reason',changes)
  revision=dict(previous_sha256=sha(old),previous_bytes=old.stat().st_size,previous_certificate_sha256=sha(cert),title_count=len(changes),pages=len(proof['pages']),changes_sha256=sha(d/'OUTLINE.tsv'),script_sha256=sha(Path(__file__)),title_script_sha256=sha(Path(__file__).with_name('outline_titles.py')),toc_sha256=sha(src.with_suffix('.toc')),all_existing_objects_identical_except_listed_titles=True,unchanged_link_actions_and_108dpi_images=True)
  proof['outline_revision']=revision
  proof['inverses']='Truncate at outline_revision.previous_bytes to recover the link-projected file. Truncate that file at marked_bytes and source_bytes for the two earlier forms.'
  assert proof['final_bytes']==revision['previous_bytes'] and revised.stat().st_size>revision['previous_bytes']
  proof['final_bytes']=revised.stat().st_size
  proof['final_pdf_sha256']=sha(revised)
  zipped=Path(tmp)/cert.name
  zipped.write_bytes(gzip.compress(json.dumps(proof,ensure_ascii=False,separators=(',',':'),allow_nan=False).encode(),mtime=0))
  assert json.loads(gzip.decompress(zipped.read_bytes()))==proof
  os.replace(revised,pdf);os.replace(zipped,cert)
  (d/'OUTLINE.json').write_text(json.dumps(dict(final_sha256=sha(pdf),**revision),indent=2)+'\n')
  data=pdf.read_bytes()
  assert data[:revision['previous_bytes']]==old.read_bytes()
  assert data[:proof['source_bytes']]==src.read_bytes()
  assert hashlib.sha256(data[:proof['marked_bytes']]).hexdigest()==proof['marked_pdf_sha256']
  print(t,'updated titles',len(changes),sha(pdf),flush=True)
if __name__=='__main__':
 assert __debug__
 apply(sys.argv[1])
