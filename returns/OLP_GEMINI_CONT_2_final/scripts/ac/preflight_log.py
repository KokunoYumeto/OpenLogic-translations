# SPDX-License-Identifier: MIT
from checks import *
import shutil
out=d/'proof_trials/slash-control'
out.mkdir(parents=True,exist_ok=True)
r=[]
for t,n,j in [('complete',347,13),('debug',334,15)]:
 b=D/'superseded/ar-classical-discharge'/t
 a=obj(b/'PROOF.json')
 f,=b.glob('*.pdf')
 assert sha(f)==a['pdf_sha256']
 q=Path('ac_temp')/'reader'/('fast-'+t)/'fig'/f'contact-{n:04d}-{j}.png'
 h=out/(t+'-control.png')
 if not h.exists():shutil.copy2(q,h)
 reason='In the '+t+' printing, the short diagonal crosses the barred numeral zero. The equality between it and the barred one has no stroke.'
 r.append([t,f.name,a['pdf_sha256'],n,h.name,sha(h),reason,'fail'])
 log('eqslash-trial-'+t,'negated equality in representing-relations.tex line 57',t+' page '+str(n),'records/ar-classical/proof_trials/slash-control/'+h.name+' '+sha(h),reason,'fail')
 log('proof-'+t,'initial nonconverged pass',t+' before the identifier edits',str((b/'PROOF.json').relative_to(R))+' '+a['pdf_sha256'],f"The first {t} reader has {a['pages']} pages. It supplies auxiliary files identified by SEEDS.tsv, SHA-256 {a['seed_sha256']}. It was replaced for the two discharge label corrections.",'finding',auto)
write(out/'VIEWS.tsv','target pdf pdf_sha256 page crop image_sha256 observation verdict',r)
s=obj(d/'asset_preflight/SUMMARY.json')
assert (s['failed_assets'],s['local_path'],s['email'])==(8,18,3)
log('initial-asset','examine repository prior to location and contact repairs','1692 paths under ar-classical','records/ar-classical/asset_preflight/HITS.tsv, ASSETS.tsv and SUMMARY.json','Eight paths raised 18 location matches and three apparent contact strings. Two strings are embedded in font programs. The two old guides, three build helpers and one style file need portable wording.','finding',auto)
s=obj(d/'asset_control/SUMMARY.json')
assert s['failed_assets']==0 and s['assets']==1692
log('asset-control','repeat checks after the six privacy repairs','ar-classical repository control','records/ar-classical/asset_control/ASSETS.tsv '+sha(d/'asset_control/ASSETS.tsv'),'No location, address, removed link or prohibited field remains in this 1,692-path control. The final source ZIP is a separate stage check.',kind=auto)
z=read(D/'MEDIA_STORAGE.tsv')
assert len(z)==4039 and sum(int(e['bytes'])for e in z)==626288017
add('media-04','shared','verify retired media','checkpoint 01 to checkpoint 04','records/MEDIA_STORAGE.tsv, scripts/media_storage.py and first-delivery manifests','All 4,039 former images and PDFs have identical SHA-256 in the first saved edition of their bytes. Their working duplicates occupied 626,288,017 bytes. The volume locator table preserves each individual mapping.')
