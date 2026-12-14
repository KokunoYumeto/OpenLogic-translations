# SPDX-License-Identifier: MIT
"""Render the omitted tokens in the PDF navigation panel from the exact LaTeX headings.
Append one inverse-checked revision, then recompute the linked audit digest only after
all prior PDF objects, links and rendered pages have passed on the updated file.
"""
from edits import *
from pages import pdfpaths
from links_cites import details
from links import fields,raster
import os,gzip,fitz,shutil,tempfile,subprocess
# These strings are TeX commands. Translate them to the fonts' characters only
# when writing the PDF text string. The source and the printed page are untouched.
codes={'alpha':945,'beta':946,'eta':951,'omega':969,'Sigma':931,'aleph':8501}
def outline(doc,toc):
 entries={}
 for line in toc.read_text().splitlines():
  m=re.match(r'\\contentsline \{section\}\{\\numberline \{([0-9.]+)\}(.*)\}\{[0-9]+\}\{([^{}]+)\}%',line)
  if m:entries[m[3]]=(m[1],m[2])
 changes=[]
 for i,(level,old,page,d)in enumerate(doc.get_toc(False),1):
  key=d.get('nameddest')
  if key not in entries:continue
  sec,source=entries[key];new=old;why=''
  if '"060C'in old:
   assert old.count('"060C')==source.count(r'\char "060C')
   new=old.replace('"060C','،');why='Render the character command as the Arabic comma.'
  elif 'axiomatizable'in old:
   assert '!!^{axiomatizable}'in source
   arabic=re.search(r'\\settexttoken\{axiomatizable\}\{([^{}]+)\}',(root/'open-logic-config.sty').read_text())[1]
   new=old.replace('axiomatizable',arabic);why='Use the token expansion printed at the head of this section.'
  elif sec in ('16.4','17.4'):
   assert '  'in old
   new=' '.join(old.split());why='Remove the second space left by the empty article token.'
  elif sec in ('36.3','42.6','42.8','42.9','42.10','43.2','43.3','43.4','43.5','52.2','67.1','71.5'):
   names=re.findall(r'\\(alpha|beta|eta|omega|Sigma|aleph)\b',source);assert names
   glyphs=''.join(chr(codes[x]) for x in names)
   if sec=='36.3':new=old.replace('- ','-'+glyphs+' ')
   elif sec=='52.2':new=old.replace(' -',' '+glyphs+'-')
   elif sec=='67.1':
    assert old.endswith(' V') and r'V_\alpha' in source
    new=old+'_'+glyphs
   elif '  'in old:new=old.replace('  ',' '+glyphs+' ')
   else:
    assert old.endswith(' ')
    new=old+glyphs
   why='Render the omitted math from '+', '.join(re.findall(r'\$[^$]+\$',source)[-1:])+' in the navigation title.'
  if why:
   assert new!=old and new.strip()==new and '  'not in new
   changes.append((i,d['xref'],sec,key,page,old,new,why))
 assert len(changes)==17,[(r[2],r[3])for r in changes]
 return changes
def apply(t):
 src,b,d=pdfpaths(t)
 pdf=d/src.name
 cert=pdf.with_suffix('.olp-links.json.gz')
 proof=json.loads(gzip.decompress(cert.read_bytes()))
 assert proof['status']=='pass' and proof['final_pdf_sha256']==digest(pdf)
 if 'outline_revision'in proof:
  assert digest(d/'OUTLINE.tsv')==proof['outline_revision']['changes_sha256']
  return
 subprocess.run(['bash','run/scripts/resources.sh','Arabic outline and all objects '+t],check=True)
 hold=R/'records/superseded/ar-outline-trees'/t;hold.mkdir(parents=True,exist_ok=True)
 old=hold/pdf.name
 for x in (pdf,cert):
  if not (hold/x.name).exists():shutil.copyfile(x,hold/x.name)
  assert digest(x)==digest(hold/x.name)
 if (d/'GATES.json').exists():
  for x in d.iterdir():
   if x.name not in [pdf.name,cert.name,'NATIVE.json','OUTLINE.tsv','OUTLINE.json']:
    x.rename(hold/x.name)
  for x in (D/'toolchain').glob('*_'+t+'.*'):x.rename(hold/x.name)
  for x in [D/('ALIAS_LINKS_'+t+'.tsv')]:
   if x.exists():x.rename(hold/x.name)
 if (D/'links'/t).exists() and not (hold/'links').exists():(D/'links'/t).rename(hold/'links')
 with tempfile.TemporaryDirectory(dir=b)as tmp:
  revised=Path(tmp)/pdf.name
  shutil.copyfile(old,revised)
  with fitz.open(revised)as doc:
   changes=outline(doc,src.with_suffix('.toc'))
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
  dump(d/'OUTLINE.tsv','bookmark xref section destination page native_title rendered_title reason'.split(),changes)
  revision=dict(previous_sha256=digest(old),previous_bytes=old.stat().st_size,previous_certificate_sha256=digest(cert),title_count=len(changes),pages=len(proof['pages']),changes_sha256=digest(d/'OUTLINE.tsv'),script_sha256=digest(Path(__file__)),all_existing_objects_identical_except_listed_titles=True,unchanged_link_actions_and_108dpi_images=True)
  proof['outline_revision']=revision
  proof['inverses']='Truncate at outline_revision.previous_bytes to recover the link-projected file. Truncate that file at marked_bytes and source_bytes for the two earlier forms.'
  assert proof['final_bytes']==revision['previous_bytes'] and revised.stat().st_size>revision['previous_bytes']
  proof['final_bytes']=revised.stat().st_size
  proof['final_pdf_sha256']=digest(revised)
  zipped=Path(tmp)/cert.name
  zipped.write_bytes(gzip.compress(json.dumps(proof,ensure_ascii=False,separators=(',',':'),allow_nan=False).encode(),mtime=0))
  assert json.loads(gzip.decompress(zipped.read_bytes()))==proof
  os.replace(revised,pdf);os.replace(zipped,cert)
  (d/'OUTLINE.json').write_text(json.dumps(dict(final_sha256=digest(pdf),**revision),indent=2)+'\n')
  details(pdf,D/'links'/t)
  print(t,'updated titles',len(changes),digest(pdf),flush=True)
if __name__=='__main__':apply(sys.argv[1])
