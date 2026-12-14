# SPDX-License-Identifier: MIT
"""Classify three glyph programs and one deflated pixel sequence by parsed byte offsets.
No textual member and no font name or image metadata is exempt.
"""
import sys,struct,hashlib,zlib,re
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent.parent))
import asset_gate as a
from fontTools.ttLib import TTFont
from ledger import read,dump,digest
D=Path('run/records/ar')
probe={
 'OpenLogicMachrekDigits-Regular.otf':(394707,'CFF ','u1D6FE.ss',9,'fcaec2c01fc7057f9461865e99987766524f13583acee606902b2e0c4bfdd309'),
 'Scheherazade-Regular.ttf':(246870,'glyf','three',8,'2ec15a90802c0d0ddc22edb2faba5db7f3e1eb419e7e20957242e0ccf1273308'),
 'XITSMath-Regular.otf':(407274,'CFF ','u1D6FE.ss',9,'fcaec2c01fc7057f9461865e99987766524f13583acee606902b2e0c4bfdd309'),
 'ENGLISH_PARITY_CENTERED_SUPPLEMENT_CONTACT.png':(86885,'IDAT','deflated pixels',6,'48568094db0c988abadfc83d6c1b3348097bef067c9c089a219cbeee33cd089f')}
def delimit(f,k):
 pos,key,glyph,n,h=probe[k]
 if key=='IDAT':
  with f.open('rb') as s:
   assert s.read(8)==b'\x89PNG\r\n\x1a\n'
   while True:
    size=struct.unpack('>I',s.read(4))[0]
    tag=s.read(4)
    lo=s.tell()
    payload=s.read(size)
    assert zlib.crc32(tag+payload)==struct.unpack('>I',s.read(4))[0]
    hi=lo+size
    if lo<=pos<hi:
     assert tag==b'IDAT'
     break
 else:
  with TTFont(f) as font:
   i=font.getGlyphID(glyph)
   j=font.reader.tables[key].offset
   if key=='glyf':
    o=font['loca'].locations
   else:
    idx=font[key].cff.topDictIndex[0].CharStrings.charStringsIndex
    j+=idx.offsetBase
    o=idx.offsets
   lo,hi=j+o[i],j+o[i+1]
   assert not any('@' in x.toUnicode() for x in font['name'].names)
 assert lo<=pos and pos+n<=hi
 with f.open('rb') as s:
  s.seek(pos)
  block=s.read(n)
 assert a.sha(block)==h
 assert a.scan_text(block.decode(),k)['local_path' if key=='IDAT' else 'email']==1
 return lo,hi
mapping={}
def proof():
 data=[]
 for r in read(D/'asset_preflight/ASSETS.tsv'):
  name=r['member'];k=Path(name).name
  if k not in probe:continue
  f=Path('baseline/ar')/name
  assert digest(f)==r['sha256']
  lo,hi=delimit(f,k)
  pos,key,glyph,n,h=probe[k]
  data.append([name,r['sha256'],pos,n,h,key.strip(),glyph,lo,hi])
 assert len(data)==4
 dump(D/'BINARY_REGIONS.tsv','file sha256 offset length sequence_sha256 table payload start exclusive_end'.split(),data)
original=a.strings
def strings(src):
 first=src.read(8)
 src.seek(0)
 if first[:4] not in (b'OTTO',b'\0\1\0\0',b'\x89PNG'):
  yield from original(src)
  return
 checksum=hashlib.file_digest(src,'sha256').hexdigest()
 src.seek(0)
 if checksum not in mapping:
  yield from original(src)
  return
 k=mapping[checksum]
 pos,key,glyph,n,h=probe[k]
 delimit(Path(src.name),k)
 b=0
 for s in original(src):
  if len(s)==n and a.sha(s)==h:
   b+=1
   yield b''
  else:yield s
 assert b==1
def configure():
 regs=read(D/'BINARY_REGIONS.tsv')
 assert len(regs)==4
 mapping.update({r['sha256']:Path(r['file']).name for r in regs})
 a.strings=strings
if __name__=='__main__':
 if sys.argv[1:]==['--proof']:
  proof()
  configure()
  for x in read(D/'BINARY_REGIONS.tsv'):
   f=Path('baseline/ar')/x['file']
   with f.open('rb') as s:
    assert all(not a.scan_text(v.decode(),f.name)['email'] and not a.scan_text(v.decode(),f.name)['local_path'] for v in strings(s))
   print(x['file'],x['table'],x['payload'])
 else:
  configure()
  sys.exit(a.main())
