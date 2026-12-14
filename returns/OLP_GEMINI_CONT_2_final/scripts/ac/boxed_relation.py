# SPDX-License-Identifier: MIT
"""Measure the sole explicit negation before a boxed semantic entailment."""
from order_probe import *
LUA='open-logic-relation-ink.lua'
base=Path('acrepair/complete/locale/ar-classical')
def update(s):
 a='and following and following.id == glyph then';assert s.count(a)==1
 b='''and following
       and (following.id == glyph or following.id == hlist) then
      -- Entailment with an explicit negation is followed by a
      -- locally directed TeX box. Its advance belongs to the sign.'''
 return s.replace(a,b)
def prepare(src,v):
 s=(base/LUA).read_text()
 if v=='fixed':s=update(s)
 (src/LUA).write_text(s)
if __name__=='__main__':build('boxed-relation',sys.argv[1],prepare,[201])
def evidence():
 from relations import P,inspect,dump
 import shutil
 observations=[]
 for v in ('ctrl','fixed'):
  src=Path('ac_temp/reader/boxed-relation')/v/'locale/ar-classical'
  dest=P/'boxed'/v
  dest.mkdir(exist_ok=True,parents=True)
  for f in ('proofs.pdf','proofs.tex'):shutil.copyfile(src/f,dest/f)
  summary=inspect('OLP-0201',dest/'proofs.pdf',dest,'control' if v=='ctrl' else 'fixed')
  assert summary['negations']==3 and summary['found']==int(v=='ctrl')
  msg='The two ordinary inequalities have through strokes, but the last negation crosses the end of the Arabic phrase. The semantic tack has no slash.'if v=='ctrl'else 'Both inequalities keep their centered strokes. The last stroke now crosses the two horizontal parts of the semantic tack, clear of the Arabic phrase and neighboring formula.'
  observations.append([v,summary['pdf_sha256'],sha(dest/'sheet-01.png'),msg,'finding'if v=='ctrl'else 'pass'])
 ctrl=Path('ac_temp/reader/boxed-relation/ctrl/locale/ar-classical')/LUA
 fixed=Path('ac_temp/reader/boxed-relation/fixed/locale/ar-classical')/LUA
 assert sha(ctrl)==sha(base/LUA)
 assert update(ctrl.read_text())==fixed.read_text()
 shutil.copyfile(ctrl,P/'boxed/ctrl'/LUA)
 dump(P/'boxed/VIEWS.tsv','trial pdf_sha256 sheet_sha256 observation verdict',observations)
 dump(P/'BOXED_CHANGES.tsv','file before_sha256 after_sha256 reason',[[LUA,sha(ctrl),sha(fixed),'Include an immediately following horizontal box in the advance used to align a zero-width negation. This covers the scoped semantic entailment in OLP-0201. The other 333 measured simple and composite strokes in the interim complete book were already crossing their relations.']])
