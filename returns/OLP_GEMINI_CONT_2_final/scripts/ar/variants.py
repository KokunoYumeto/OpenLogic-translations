# SPDX-License-Identifier: MIT
"""Check navigation by named destination and verify the optional mathematical digit font directly in the PDF."""
from pages import *
from edits import D,dump,read
from collections import Counter
def check(p,q,d):
 d.mkdir(exist_ok=True,parents=True)
 ids={'international':digest(p),'machrek':digest(q)}
 with fitz.open(p) as a,fitz.open(q)as b:
  x,y=a.resolve_names(),b.resolve_names()
  assert x.keys()==y.keys()
  shifts=Counter();moved=[]
  for n in sorted(x):
   i,j=x[n]['page'],y[n]['page']
   assert 0<=i<len(a) and 0<=j<len(b)
   if i!=j:moved.append([n,i+1,j+1])
   shifts[j-i]+=1
  dump(d/'NAMED_SHIFTS.tsv','destination international_page machrek_page'.split(),moved)
  nav=[]
  for k,(s,r) in enumerate(zip(a.get_toc(),b.get_toc(),strict=True),1):
   assert s[:2]==r[:2] and s[1].strip() and 0<s[2]<=len(a) and 0<r[2]<=len(b)
   nav.append([k,*s,r[2],r[2]-s[2]])
  dump(d/'BOOKMARKS.tsv','index level title international_page machrek_page page_difference'.split(),nav)
  stats={'pdf_sha256':ids,'anchors':len(x),'anchor_page_differences':shifts,'outline':len(nav),'outline_page_changes':sum(bool(r[-1]) for r in nav)}
  tests=[]
  for t,doc in [('international',a),('machrek',b)]:
   count=Counter()
   flags=[]
   for i,pg in enumerate(doc,1):
    chars=[c for s in pg.get_texttrace()if s['font'].startswith('OpenLogicMachrekDigits') for c in s['chars']]
    assert all(c[1] for c in chars)
    if chars:
     glyphs=Counter(c[0] for c in chars)
     count.update(glyphs)
     tests.append([i,len(chars),' '.join(f'U+{k:04X}={v}' for k,v in sorted(glyphs.items()))])
    txt=pg.get_text()
    if '??' in txt:flags.append(i)
   assert bool(count)==(t=='machrek')
   stats[t]={'profile_glyphs':sum(count.values()),'profile_codes':{f'U+{k:04X}':v for k,v in count.items()},'paired_question_marks':flags}
  dump(d/'PROFILE_DIGITS.tsv','page glyphs code_counts'.split(),tests)
  stats['digit_pages']=len(tests)
  (d/'SUMMARY.json').write_text(json.dumps(stats,indent=2)+'\n')
  print('anchors',stats['anchors'],shifts,'bookmarks moved',stats['outline_page_changes'],'digit pages',len(tests),'glyphs',stats['machrek']['profile_glyphs'],'question pairs',stats['international']['paired_question_marks'],stats['machrek']['paired_question_marks'])
if __name__=='__main__':
 if '--trial' in sys.argv:
  check(*[next(Path('ar_temp/fixed2',t).glob('*.pdf')) for t in ('complete','complete_machrek')],D/'toolchain/variants_trial')
 else:
  files=[]
  for t in ('complete','complete_machrek'):
   p,b,d=pdfpaths(t)
   assert digest(d/p.name)==json.loads((d/'GATES.json').read_text())['pdf_sha256']
   files.append(d/p.name)
  check(*files,D/'toolchain/variants')
