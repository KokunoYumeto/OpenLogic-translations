# SPDX-License-Identifier: MIT
"""Convert the heading tokens the PDF-string writer dropped into viewer display strings.
Only the navigation pane uses plain PDF strings. LaTeX remains the source of mathematics.
"""
import re
from pathlib import Path
def outline(doc,toc):
 entries={}
 for line in toc.read_text().splitlines():
  m=re.match(r'\\contentsline \{section\}\{\\numberline \{([\d.]+)\}(.*)\}\{[\d]+\}\{([^{}]+)\}%',line)
  if m:entries[m[3]]=(m[1],m[2])
 cfg=Path('work/locale/ar-classical/open-logic-config.sty').read_text()
 arabic=re.search(r'\\settexttoken\{axiomatizable\}\{([^{}]+)\}',cfg)[1]
 changes=[]
 for i,(level,old,page,d)in enumerate(doc.get_toc(False),1):
  key=d.get('nameddest')
  if key not in entries:continue
  sec,source=entries[key]
  code='.'.join(str(int(n))for n in sec.split('.'))
  new=old;why=''
  if r'\OLArabicSetGlyph' in source:
   for g in re.findall(r'\\OLArabicSetGlyph \{([A-F0-9]+)\}',source):
    assert g in new
    new=new.replace(g,chr(int(g,16)) if g!='0660' else chr(0x2070))
   why='Convert each encoded set letter from its hexadecimal glyph name and retain the raised zero where it occurs.'
  elif r'\OLId' in source:
   ids=re.findall(r'\\OLId \{([^{}]+)\}\{([^{}]+)\}',source)
   assert ids
   for kind,letter in ids:
    assert kind+letter in new
    glyph=chr(945) if letter=='alpha' else letter
    if letter=='alpha' and code=='67.1':glyph='_'+glyph
    new=new.replace(kind+letter,glyph)
   why='Keep the declared identifiers and omit the internal alphabet selectors from the bookmark.'
  elif '"060C'in old:
   assert old.count('"060C')==source.count(r'\char "060C')
   new=old.replace('"060C','،');why='Render both Arabic comma commands as punctuation.'
  elif 'axiomatizable'in old:
   assert '!!^{axiomatizable}'in source
   new=old.replace('axiomatizable',arabic);why='Expand the token using the Classical Arabic configuration.'
  elif code in ('16.4','17.4'):
   assert '  'in old
   new=' '.join(old.split());why='Close the doubled space at an empty article token.'
  elif code in ('36.3','42.9','42.10','43.2','43.3','43.4','43.5','52.2','71.5'):
   codes={'beta':946,'eta':951,'omega':969,'Sigma':931,'aleph':8501}
   names=re.findall(r'\\(beta|eta|omega|Sigma|aleph)\b',source);assert names
   glyphs=''.join(chr(codes[x]) for x in names)
   if code=='36.3':new=old.replace('- ','-'+glyphs+' ')
   elif code=='52.2':new=old.replace(' -',' '+glyphs+'-')
   elif '  'in old:new=old.replace('  ',' '+glyphs+' ')
   else:
    assert old.endswith(' ')
    new=old+glyphs
   why='Recover the omitted '+', '.join(names)+' command from the printed heading.'
  if why:
   assert new!=old and new.strip()==new and '  'not in new,(sec,new)
   changes.append((i,d['xref'],sec,key,page,old,new,why))
 assert len(changes)=={826:23,734:21}[len(doc.get_toc())],[(r[2],r[3])for r in changes]
 return changes
if __name__=='__main__':
 import fitz
 for t in ('complete','debug'):
  pdf=next(Path('acresolved',t,'passes/2').glob('*.pdf'))
  with fitz.open(pdf)as f:
   edits=outline(f,pdf.with_suffix('.toc'))
   print(t,len(edits))
   if t=='complete':
    for e in edits: print(e[0],e[-2])
