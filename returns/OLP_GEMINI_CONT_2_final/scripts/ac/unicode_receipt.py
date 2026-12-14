# SPDX-License-Identifier: MIT
"""Compare the isolated Classical Arabic mapping trials, then apply the tested preamble."""
from unicode_probe import *
from probe_record import record
def compare():
 comments=['1 The sequent grid keeps the left-directed arrows level between contexts. Both columns of labels clear the rules.',
 '26 Five red pairs of numbered endpoints retain the antecedent on the right. Both end squares stand to the left.',
 '27 The two steps connecting the propositions read right to left, below the separated clauses. Both squares are clear of ink.',
 '28 The proof conversions use leftward arrows beyond the trees. The lettered rule labels and Arabic indices remain separate.',
 '42 Nine valuation rows line up under the split formula. Both lower unary tables and the isolated formulas above are clear.']
 root=Path('ac_temp/reader')
 variants=[('probe2','ctrl'),('probe2','fixed'),('probe3','fixed')]
 seen=[];rows=[];comp=[]
 for a,b in variants:
  p=root/a/b/'locale/ar-classical'
  record(a,b,comments if (a,b)!=variants[1] else [])
  with fitz.open(p/'proofs.pdf') as d:
   assert len(d)==43
   for i,pg in enumerate(d,1):
    tr=[(r['font'],*c)for r in pg.get_texttrace() for c in r['chars']]
    loc=[(c[0].lower(),c[3]) for c in tr]
    if not seen or len(seen)<43:seen.append(loc)
    assert seen[i-1]==loc
    missing=collections.Counter(c[0] for c in tr if c[1]==65533)
    total_missing=sum(missing.values())-missing['Scheherazade-Regular']
    count=sum(c[1]==8656 for c in tr)
    if a=='probe3':assert not total_missing
    rows.append([a,b,i,len(tr),count,total_missing,missing['Scheherazade-Regular'],hashlib.sha256(str(loc).encode()).hexdigest()])
    if i in (1,26,27,28,42) and (a,b)!=variants[1]:
     assert sha(R/'proof_trials'/a/b/('page-%03d.png'%i))==sha(root/(b+str(i)+'.png'))
   part=rows[-43:]
   comp.append([a,b,sha(p/PRE),sha(p/'proofs.pdf'),len(d),*(sum(z[k]for z in part)for k in range(3,7))])
 dump(R/'proof_trials'/'CMAP_BY_PAGE.tsv','trial version page traces left_double_arrows missing_symbol_maps native_ligature_continuations lowercase_font_origins_sha256',rows)
 dump(R/'proof_trials'/'CMAP.tsv','trial version preamble_sha256 pdf_sha256 pages traces left_double_arrows missing_symbol_maps native_ligature_continuations',comp)
 assert comp[-1][5:]==[50479,533,0,46] and comp[0][6:8]==[0,2483]
 test=root/'probe3/fixed/locale/ar-classical'/PRE
 src=LOCALE/PRE
 assert test.read_text()==patched() and sha(src) in (comp[0][2],comp[-1][2])
 dump(R/'proof_trials'/'CHANGES.tsv','file before_sha256 after_sha256 reason',[[PRE,comp[0][2],comp[-1][2],'On the pinned LuaHBTeX, sparse compatibility overrides leave 2483 symbol positions unmapped in the 43-page trial. Use glyph names on this engine. All 50479 lowercased font-name and origin pairs match, with 533 sequent and implication arrows now extracted correctly. The separate 46 native ligature continuations are unchanged.']])
 src.write_text(test.read_text())
 print(comp)
if __name__=='__main__':compare()
