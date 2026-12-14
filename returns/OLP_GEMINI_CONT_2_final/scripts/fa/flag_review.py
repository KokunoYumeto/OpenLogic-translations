# SPDX-License-Identifier: MIT
import sys
sys.path.insert(0,'run/scripts')
from events import *
folder=D/'fa/structure/base'
s=obj(folder/'SUMMARY.json')
assert s['english']==s['persian']==s['metadata']==722 and s['unpaired']==0 and not s['missing_import_targets'] and not s['missing_unit']
notes=[
('content.tex','10–34','10–22','paragraphs joined','The editorial includes the warning against teaching from that PDF, all primitives and cases, exercises, draft exclusions, sample courses and the sample driver. The two links survive in the single block.'),
('hilbert-curve.tex','80–145','96–171','PR 470','The domain is the unit interval. The aligned definition, uniform estimate, continuity at the chosen parameter and shrinking diagonal bound reappear in the longer grid and compactness argument. Multiple approximants now share a single inline expression.'),
('alpha.tex','237–261','234–267','PR 484','The old multline with its inner aligned chain is replaced by freshening all binders from the inside out, followed by the free-leaf substitution and binding-tree uniqueness argument for arbitrary representatives.'),
('translations.tex','158–182','167–180','PR 483','The conjunction case derives the sequent with succedent Delta directly. Its possible empty value accounts for the missing separate weakening tree. The next display begins disjunction elimination.'),
('type-preservation.tex','98–112','112–131','repair fa-progress','The closed-term proof omits the local reduction of the subproof and its typed conclusion. The earlier two PR 483 edits survive. The full correspondence and progress conclusion are recorded in the repair.'),
('rules-mG3i.tex','84','84','unique destination','The multi-succedent table has its own tab:mG3i. The tab:G3c key already belongs to rules-G3c.tex at line 81.'),
('compactness.tex','34','33','unique destination','The noncompactness theorem has thm:sol-not-compact. The separate undecidability result already owns thm:sol-undecidable at line 15 of undecidability-and-axiomatizability.tex.'),
('reduction-alt.tex','106','106','unique destination','The alternate exercise uses the red-alt namespace. The same natural-number exercise key without alt is already defined by reduction.tex line 111.')]
out=[]
for x,r in zip(notes,[r for r in read(folder/'STRUCTURE.tsv')if r['flags']],strict=True):
 f=r['file'];n,eng,fa,case,why=x
 assert f.endswith('/'+n)
 out.append([f,r['flags'],eng,fa,case,why])
 add('initial-'+n,'fa','structural flag '+r['flags'],f+' '+fa,'records/fa/structure/base/FLAG_REVIEW.tsv, English '+eng,why,'finding'if n=='type-preservation.tex'else'pass',review)
write(folder/'FLAG_REVIEW.tsv','file flags english_lines initial_persian_lines disposition reason',out)
add('initial-inventory','fa','translation and import inventory','722 Persian units','records/fa/structure/base/INVENTORY.tsv '+sha(folder/'INVENTORY.tsv'),'All 726 olimport calls and eight subfiles point to translated units. No missing content path. The median letter ratio is 0.96424.')
add('initial-in031','fa','initial formula, label and reference comparison','2,166 tests','records/fa/structure/base/IN031.tsv '+sha(folder/'IN031.tsv'),'The 327 formula differences, 26 reference differences and five label differences count affected files per test. The final passage classification is in progress.',status='finding')
x=D/'fa/asset_preflight'
z=obj(x/'SUMMARY.json')
assert z['failed_assets']==20
add('asset-first','fa','first distribution scan','1,088 input files and 22 nested items','records/fa/asset_preflight/HITS.tsv '+sha(x/'HITS.tsv'),'The supplied repository has 20 flagged objects. They include historical records, embedded paths in test drivers, an archived style contact and a binary font match. Each requires an explicit disposition before staging.',status='fail')
for j,r in enumerate(read(D/'fa/toolchain/TYPESETTING.tsv'),1):
 if j==1:add('macro-first','fa','initial build of the four named targets',r['file'],'records/fa/toolchain/TYPESETTING.tsv '+r['before_sha256'],r['evidence']+'. '+r['reason'],status='fail')
