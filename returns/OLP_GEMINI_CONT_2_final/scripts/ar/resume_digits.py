# SPDX-License-Identifier: MIT
"""Check each mathematical digit in the Machrek reader against the
bundled derivative, the original XITS Math outline and the PDF CMap."""
import csv,fitz,io,json,re,hashlib
from collections import Counter
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.cffLib import CFFFontSet
from fontTools.pens.recordingPen import RecordingPen
from pages import digest
def check(pdf,save=False):
 base=Path('work/locale/ar')
 release=Path('run/releases/ar/builds/complete_machrek')
 rec=Path('run/records/ar/toolchain')
 font='OpenLogicMachrekDigits-Regular'
 src=base/'fonts/vendor/xits-1.302/XITSMath-Regular.otf'
 derivative=base/'fonts'/(font+'.otf')
 with Path('cp/releases/ar/FILE_LIST.tsv').open(newline='') as f:
  prior={r['path']:r['sha256']for r in csv.DictReader(f,delimiter='\t')}
 for p in [derivative,src]:assert digest(p)==prior[str(p.relative_to(base))]
 if save:
  gate=json.loads((release/'GATES.json').read_text())
  assert gate['olp_links'] and gate['automatic_gate'] and gate['profile']=='machrek'
  assert gate['pdf_sha256']==digest(pdf) and pdf.name==gate['pdf']
 results=[]
 with TTFont(derivative) as face,TTFont(src)as xits,fitz.open(pdf)as doc:
  assert xits['head'].unitsPerEm==face['head'].unitsPerEm
  usage=Counter()
  ids=set()
  pages=set()
  for n,page in enumerate(doc,1):
   available={f[0]for f in page.get_fonts(full=True)if f[3].endswith('+'+font)}
   ids.update(available)
   for span in page.get_texttrace():
    if not span['font'].startswith('OpenLogicMachrekDigits'):continue
    assert available and span['chars']
    pages.add(n)
    usage.update((c[0],c[1])for c in span['chars'])
  assert len(ids)==1 and len(usage)==10
  k=next(iter(ids))
  name,ext,kind,data=doc.extract_font(k)
  assert ext=='cid' and kind=='Type0'
  cff=CFFFontSet()
  cff.decompile(io.BytesIO(data),None)
  glyphs=cff[name].CharStrings
  assert len(glyphs.keys())==11 and '.notdef'in glyphs.keys()
  mode,ref=doc.xref_get_key(k,'ToUnicode')
  assert mode=='xref'
  mapping=doc.xref_stream(int(ref.split()[0])).decode('ascii')
  pairs={int(a,16):int(b,16)for a,b in re.findall(r'<([\dA-F]{4})>\s+<([\dA-F]{4})>',mapping.split('beginbfchar')[1].split('endbfchar')[0])}
  assert len(pairs)==10
  for i in range(10):
   token=48+i
   code=0x660+i
   a=face.getBestCmap()[token]
   b=xits.getBestCmap()[code]
   assert a==b==face.getBestCmap()[code]
   gid=face.getGlyphID(a)
   assert usage[token,gid]>0 and pairs[gid]==token
   embedded=glyphs[f'cid{gid:05d}']
   paths=[]
   for shape in (xits.getGlyphSet()[b],face.getGlyphSet()[a],embedded):
    pen=RecordingPen()
    shape.draw(pen)
    paths.append(pen.value)
   assert paths[0]==paths[1]==paths[2] and paths[0]
   assert xits['hmtx'][b]==face['hmtx'][a] and embedded.width==face['hmtx'][a][0]
   shape_digest=hashlib.sha256(json.dumps(paths[0],separators=(',',':')).encode()).hexdigest()
   results.append([digest(pdf),k,f'U+{token:04X}',f'U+{code:04X}',a,gid,embedded.width,usage[token,gid],shape_digest,digest(src),digest(derivative),'pass'])
 print('Machrek digits',sum(usage.values()),'on',len(pages),'pages, all ten outlines, widths and extraction codes match.')
 if save:
  with (rec/'MACHREK_DIGITS.tsv').open('w',newline='') as f:
   w=csv.writer(f,delimiter='\t',lineterminator='\n')
   w.writerow('pdf_sha256 font_object extracted_code visual_code glyph cid advance occurrences outline_sha256 xits_sha256 derivative_sha256 result'.split())
   w.writerows(results)
if __name__=='__main__':
 check(Path('run/releases/ar/builds/complete_machrek/open-logic-complete-machrek-ar.pdf'),True)
