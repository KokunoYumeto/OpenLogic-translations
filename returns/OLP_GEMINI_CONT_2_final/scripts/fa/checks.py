# SPDX-License-Identifier: MIT
import sys
sys.path.insert(0,'run/scripts')
from events import *
d=D/'fa';src=d/'structure/current';p=d/'proposals';l=R/'releases/fa'
def log(i,test,t,a,why,state='pass',kind=review):
 add(i,'fa',test,t,a,why,state,kind)
def source():
 span='records/fa/structure/current/'
 assert len(read(src/'IN031.tsv'))==2166
 flags={i['file']:i for i in read(src/'FLAG_REVIEW.tsv')}
 result=collections.defaultdict(list)
 for r in read(src/'RESULTS.tsv'):
  assert int(r['unexplained'])==0
  result[r['file']].append(r)
 inv=read(src/'INVENTORY.tsv');struct=read(src/'STRUCTURE.tsv')
 assert len(inv)==len(struct)==722
 for j,(a,b)in enumerate(zip(inv,struct,strict=True),1):
  n=a['file'];tag=a['unit'];assert n==b['file'] and len(result[n])==3
  keys=('letters','items','displays','inline','footnotes','labels','paragraphs')
  counts=', '.join(f"{k} {b['en_'+k]}/{b['fa_'+k]}"for k in keys)
  why=f"{tag} has {counts}. Its letter ratio relative to the median is {b['ratio_to_median']}. "
  why+=flags[n]['reason']if n in flags else f"The environment comparison and these counts raise no structural flag in {Path(n).stem}."
  log('structure-'+tag,'a699128f structural comparison',n,span+f'STRUCTURE.tsv and INVENTORY.tsv row {j}, '+a['fa_sha256'],why,kind=review if b['flags']else auto)
  for k,z in enumerate(result[n],1):
   test=z['test'];o=z['occurrence_ids'];basis=span+f'IN031.tsv and RESULTS.tsv row {3*j-3+k}'
   reason=f"{tag} has {z['en_total']} English and {z['fa_total']} Persian {test} occurrences."
   if o:
    basis+=', DIFFERENCES.tsv IDs '+o
    reason+=f" In {Path(n).name}, {z['registered']} differences have a register entry, {z['read_in_context']} are resolved by the cited contextual readings and {z['matched_typography']} pair after typographic normalization."
   else:reason+=f" The normalized multisets for {Path(n).name} agree including multiplicity."
   log('031-'+test+'-'+tag,'in_031 '+test,n,basis,reason,kind=review if o else auto)
 edges=read(src/'IMPORTS.tsv')
 assert len(edges)==734 and all(x['en_count']==x['fa_count'] and x['fa_exists']==x['en_exists']=='1' and x['unit'] for x in edges)
 log('reachable','all content and import edges','a699128f and fa',span+'IMPORTS.tsv, INVENTORY.tsv and SUMMARY.json','All 726 olimport and eight subfile edges land on existing Persian units with matching multiplicity. No direct input edge to a content translation is missing. All 722 source units have one translation and one status entry.',kind=auto)
 h=read(R/'ENGLISH_HUNKS_fa.tsv')
 assert len(h)==551
 for r in h:
  log('serial-'+r['id'],'English change '+r['commit']+' '+r['hunk'],r['file']+' '+r['English_lines'],'ENGLISH_HUNKS_fa.tsv '+r['id']+', '+r['edition_file']+' '+r['edition_lines'],r['result'].capitalize()+'. '+r['reason'])
 log('net','reconcile serial and net diffs','2e19d095 to a699128f','records/fa/hunks/CUMULATIVE.tsv, PASSAGE_FILES.tsv and scripts/fa/eh_ledger.py','Across 35 commits touching 351 paths, eleven intermediate changes were superseded or combined. The net table links all 540 terminal hunks to the serial readings. The serial set contains 47 repairs, 108 nontranslation changes and 396 matching renderings.',kind=auto)
def proposals():
 for base,field,ix,test in [('DRAFT_REVIEW','comparison','draft_row','Gemini draft'),('PRIOR_REVIEW','findings_in_scope','prior_row','prior file register'),('ERRATA_REVIEW','findings_at_compared_keys','erratum_row','submitted erratum'),('PROPOSAL_DECISIONS','comparison',None,'proposal passage')]:
  for i,r in enumerate(read(p/(base+'.tsv')),1):
   if ix:
    key=r[ix];assert int(key)==i
    ref=r.get('checked_keys',r.get('compared_keys'))
    a=test.capitalize()+' '+key+' in '+Path(r['file']).name
    if ref:a+=' checked at '+ref
   else:
    a=r['review_key']+' at '+r['en_passage_or_window']+' and Persian '+r['fa_passage_or_window']
    if r['register_row']:a+=' is register entry '+r['register_row']
    else:a+=' has no distinct retained edit here'
   why=a+'. '+r[field]
   log(base.lower()+'-'+str(i),test,r['file'],f'records/fa/proposals/{base}.tsv data row {i}',why)
 for r in read(p/'REVIEW_002.tsv'):
  log('tg002-'+r['hunk'],'replacement PR head',r['hunk']+' EN '+r['english'],'records/fa/proposals/REVIEW_002.tsv Persian '+r['fa'],r['disposition'].capitalize()+'. '+r['reason'])
 ca=read(p/'CARRIED_EDITS.tsv')
 assert len(ca)==1286 and len({r['file'] for r in ca})==400
 log('register','row-by-row quotation check','PROPOSED_CORRECTIONS_CARRIED.tsv','records/fa/proposals/CARRIED_EDITS.tsv, scripts/fa_proposals.py --verify, '+sha(Path('work/locale/fa/PROPOSED_CORRECTIONS_CARRIED.tsv')),'Each of the 1,286 English and Persian excerpt pairs is tied to source coordinates and two passage digests. Of these, 1,076 are covered by the replaced PR set and 210 by additional errata. The union spans 400 source units.',kind=auto)
 log('history','historical correction leads','November Persian revision','records/fa/proposals/HISTORY_FILTER.tsv and REPAIR.tsv','Of 837 historical leads, 680 fall near retained edits and 57 near repairs. These are search windows. The individual decisions in PROPOSAL_DECISIONS.tsv and the before and after text in REPAIR.tsv settle the respective passages.')
def support():
 for name in ['CREDIT_EDITS','PORTABLE','toolchain/TYPESETTING','proof_trials/CHANGES','figure_trials/CHANGES','ending_trials/CHANGES','axiom_trials/CHANGES']:
  for i,x in enumerate(read(d/(name+'.tsv')),1):
   log(name.lower().replace('/','-')+'-'+str(i),'support revision',x.get('path',x.get('file')),f'records/fa/{name}.tsv row {i}',x['reason'])
 log('vendor-glyph','apparent address in font','Scheherazade-Regular.ttf','records/fa/BINARY_REGIONS.tsv and scripts/fa/fa_asset.py --proof','The eight bytes starting at offset 246870 are inside the glyph program for three. Table bounds, sequence digest and name records distinguish the binary run from an address.',kind=auto)
 log('path-first','original distribution scan','1,088 Persian paths and 22 ZIP members','records/fa/asset_preflight/HITS.tsv and ASSETS.tsv','65 location matches and two apparent mail strings flagged 20 paths. The glyph proof resolves one, and PORTABLE.tsv accounts for the other 19. The 23 record_doi fields are permitted.','finding',auto)
 log('credit-live','in_041 section 2 and in_044','current guides and provenance','records/fa/attribution/SUMMARY.json, ROLES.tsv and RELEASE_SOURCES.tsv','The early reflowable records distinguish translation from note localization. The 35 live mentions in three guides have settings. No effort-setting repair was needed in 998 live text files. The 6,130 archival lines remain separately identified.')
 log('mono','named Persian code family','open-logic-config.sty line 149 and open-logic-layout-preamble.tex line 7','records/fa/toolchain/LATIN_MODERN_MONO.tsv','The live font selectors name Latin Modern Mono. The task description mentions DejaVu Sans Mono. The check follows the source selectors, preserving their named family.')
def reader(t,round):
 out=l/'builds'/t
 x=obj(out/'READER_CHECKS.json');pg=read(l/f'PAGE_RECORDS_{t}.tsv')
 assert x['status']=='pass' and len(pg)==x['pages']==x['reviewed_pages']
 assert all(i['verdict']=='pass' and i['pdf_sha256']==x['pdf_sha256'] for i in pg)
 for r in pg:
  log(f'{round}-{t}-view-'+r['page'],'inspected physical page',r['pdf']+' p. '+r['page'],f"PAGE_RECORDS_{t}.tsv, PDF {r['pdf_sha256']}, image {r['image_sha256']}",r['observations'])
 log(f'{round}-{t}-gates','build and page evidence',x['pdf'],f"READER_CHECKS.json for {t}, {x['pdf_sha256']}",f"The {t} run has {x['pages']} pages, {x['ink_geometry']['link_count']} link rectangles, {x['proof_starts']} proofs and {x['left_endings']} left endings. The test examined {x['diagram_paths_screened']} diagram paths and found no unresolved contact.",kind=auto)
if __name__=='__main__':
 if 'source'in sys.argv:source();proposals();support()
 if 'standalone'in sys.argv:
  for t in ['sets','basics']:reader(t,'first')
 if 'printed'in sys.argv:
  for t in ['sets','basics','complete','debug']:reader(t,'final')
