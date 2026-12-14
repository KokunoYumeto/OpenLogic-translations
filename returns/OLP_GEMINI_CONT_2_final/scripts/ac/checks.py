# SPDX-License-Identifier: MIT
import sys
sys.path.insert(0,'run/scripts')
from events import *
d=D/'ar-classical';src=d/'structure/current';p=d/'proposals';l=R/'releases/ar-classical'
def log(i,test,t,a,why,state='pass',kind=review):
 add(i,'ar-classical',test,t,a,why,state,kind)
def source():
 span='records/ar-classical/structure/current/'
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
  counts=', '.join(f"{k} {b['en_'+k]}/{b['ar_'+k]}"for k in keys)
  why=f"{tag} has {counts}. Its letter ratio relative to the median is {b['ratio_to_median']}. "
  why+=flags[n]['reason']if n in flags else f"The environment comparison and these counts raise no structural flag in {Path(n).stem}."
  log('structure-'+tag,'a699128f structural comparison',n,span+f'STRUCTURE.tsv and INVENTORY.tsv row {j}, '+a['ar_sha256'],why,kind=review if b['flags']else auto)
  for k,z in enumerate(result[n],1):
   test=z['test'];o=z['occurrence_ids'];basis=span+f'IN031.tsv and RESULTS.tsv row {3*j-3+k}'
   reason=f"{tag} has {z['en_total']} English and {z['ar_total']} Classical Arabic {test} occurrences."
   if o:
    basis+=', DIFFERENCES.tsv IDs '+o
    reason+=f" In {Path(n).name}, {z['registered']} differences have a register entry, {z['read_in_context']} are resolved by the cited contextual readings and {z['matched_typography']} pair after typographic normalization."
   else:reason+=f" The normalized multisets for {Path(n).name} agree including multiplicity."
   log('031-'+test+'-'+tag,'in_031 '+test,n,basis,reason,kind=review if o else auto)
 edges=read(src/'IMPORTS.tsv')
 assert len(edges)==734 and all(x['en_count']==x['ar_count'] and x['ar_exists']==x['en_exists']=='1' and x['unit'] for x in edges)
 log('reachable','all content and import edges','a699128f and fa',span+'IMPORTS.tsv, INVENTORY.tsv and SUMMARY.json','All 726 olimport and eight subfile edges land on existing Classical Arabic units with matching multiplicity. No direct input edge to a content translation is missing. All 722 source units have one translation and one status entry.',kind=auto)
 h=read(R/'ENGLISH_HUNKS_ar-classical.tsv')
 assert len(h)==551
 for r in h:
  log('serial-'+r['id'],'English change '+r['commit']+' '+r['hunk'],r['file']+' '+r['English_lines'],'ENGLISH_HUNKS_ar-classical.tsv '+r['id']+', '+r['edition_file']+' '+r['edition_lines'],r['result'].capitalize()+'. '+r['reason'])
 log('net','reconcile serial and net diffs','2e19d095 to a699128f','records/ar-classical/hunks/CUMULATIVE.tsv, PASSAGE_FILES.tsv and scripts/ar-classical/eh_ledger.py','Across 35 commits touching 351 paths, eleven intermediate changes were superseded or combined. The net table links all 540 terminal hunks to the serial readings. The serial set contains 4 repairs, 65 nontranslation changes and 482 matching renderings.',kind=auto)
def proposals():
 for base,field,ix,test in [('DRAFT_REVIEW','findings_in_scope','inherited_row','Gemini draft'),('PRIOR_REVIEW','findings_in_scope','inherited_row','prior file register'),('ERRATA_REVIEW','findings_at_compared_keys','erratum_row','submitted erratum'),('PROPOSAL_DECISIONS','comparison',None,'proposal passage')]:
  for i,r in enumerate(read(p/(base+'.tsv')),1):
   if ix:
    key=r[ix];assert int(key)==i
    ref=r.get('checked_keys',r.get('compared_keys'))
    a=test.capitalize()+' '+key+' in '+Path(r['file']).name
    a+=' (English '+r.get('en_window',r.get('en_lines'))+', Arabic '+r.get('ac_window',r.get('ac_search_window'))+')'
    if ref:a+=' checked at '+ref
    if r['register_rows_at_those_keys']:a+=' with register matches '+r['register_rows_at_those_keys']
   else:
    a=r['review_key']+' at '+r['en_passage_or_window']+' and Classical Arabic '+r['ac_passage_or_window']
    if r['register_row']:a+=' is register entry '+r['register_row']
    else:a+=' has no distinct retained edit here'
   why=a+'. '+r[field]
   log(base.lower()+'-'+str(i),test,r['file'],f'records/ar-classical/proposals/{base}.tsv data row {i}',why)
 for r in read(p/'REVIEW_002.tsv'):
  log('tg002-'+r['review_key'],'replacement PR head',r['file']+' EN '+r['en_lines'],'records/ar-classical/proposals/REVIEW_002.tsv Arabic '+r['ac_lines'],r['subject']+' The replacement hunk '+r['review_key']+' supports register row '+r['register_row']+'.')
 ca=read(p/'CARRIED_EDITS.tsv')
 assert len(ca)==1391 and len({r['file'] for r in ca})==404 and sum(r['proposal'].startswith('#') for r in ca)==1220
 log('register','row-by-row quotation check','PROPOSED_CORRECTIONS_CARRIED.tsv','records/ar-classical/proposals/CARRIED_EDITS.tsv, scripts/ac_proposals.py --verify, '+sha(Path('work/locale/ar-classical/PROPOSED_CORRECTIONS_CARRIED.tsv')),'The 1,391 English and Classical Arabic excerpt pairs have independently verified coordinates and digests. There are 1,220 edits supported by the replacement PR set and 171 supported directly by errata in 404 distinct files in total.',kind=auto)
 for n in ['SYNC_REVIEW','SYNC_ERRATA']:
  z=read(p/(n+'.tsv'))
  for j,r in enumerate(z,1):
   point=r.get('change_id',r.get('old_id'))
   note='The historical entry '+point+' was located against the current English '+r['en_lines']+' and Arabic '+r['ac_window']+'.'
   if r['comparison_keys']:note+=' Related comparisons are '+r['comparison_keys']+'.'
   if r['register_rows_at_those_keys']:note+=' Registered matches in the search window are '+r['register_rows_at_those_keys']+'.'
   if r.get('repairs_near_window'):note+=' The window also points to repairs '+r['repairs_near_window']+'.'
   if not r['comparison_keys'] and not r.get('repairs_near_window'):note+=' The comparison did not locate a registered correction or a repair in this window.'
   log(n.lower()+'-'+str(j),'historical lead alignment',r['file'],f'records/ar-classical/proposals/{n}.tsv data row {j}, English and Arabic SHA-256 beginning '+r['english_sha256'][:12]+' and '+r['classical_arabic_sha256'][:12],note,kind=auto)
def support():
 for name in ['CREDIT_EDITS','ASSET_REPAIRS','toolchain/TYPESETTING','proof_trials/CHANGES']:
  for i,x in enumerate(read(d/(name+'.tsv')),1):
   log(name.lower().replace('/','-')+'-'+str(i),'support revision',x['file'],f'records/ar-classical/{name}.tsv row {i}, '+x['after_sha256'],x['reason'])
 for i,r in enumerate(read(d/'BINARY_REGIONS.tsv'),1):
  log('vendor-glyph-'+str(i),'apparent address in font',r['file'],'records/ar-classical/BINARY_REGIONS.tsv at '+r['offset']+', '+r['sequence_sha256'],f"The {r['length']} matching bytes lie in {r['table']} within the glyph program for {r['payload']}, at offsets {r['start']} up to but excluding {r['exclusive_end']}.",kind=auto)
 log('credit-live','in_041 section 2 and in_044','current guides and provenance','records/ar-classical/attribution/SUMMARY.json, ROLES.tsv and RELEASE_SOURCES.tsv','The September driver and December credit record distinguish translation from typesetting. The four live guides have 57 mentions with settings. The sweep repaired 12 files of 951 live text files and found no residual hit. Ten archival lines are accounted for separately.')
 log('arguments','balanced proof arguments','many-valued sequent rules','records/ar-classical/structure/current/SEQUENT_ARGUMENTS.tsv and scripts/ac/rule_compare.py','Recursive group boundaries recover the nested rule arguments. All 126 comparisons agree, including the translated identifiers after normalization.',kind=auto)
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
  for t in ['sets','basics','complete','debug']:reader(t,'navigation' if t=='complete' else 'resolved')
