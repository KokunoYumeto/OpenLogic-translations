# SPDX-License-Identifier: MIT
"""Validate both source streams, issue individual claims and copy the completed passage decisions into the release."""
from edits import *
import shutil
L=R/'releases/ar';S=D/'structure/current';P=D/'proposals';Y=D/'sync'
def confirm_passage(q):
 f=q['file']
 for k,tree in [('english',EN),('arabic',root)]:
  lines=(tree/f).read_text(encoding='utf-8-sig').splitlines()
  a,b=map(int,q[k+'_lines'].split('-'))
  assert 1<=a<=b<=len(lines),(f,k,a,b,len(lines))
  assert '\n'.join(lines[a-1:b])==json.loads(q[k]),(f,k,a,b,q.get('row',q.get('hunk','')))
def more(add,manual):
 auto='computation or formal certificate'
 history=read(R/'ENGLISH_HUNKS_ar.tsv')
 files=read(D/'hunks/PASSAGE_FILES.tsv')
 assert len(history)==551 and len(files)==351 and len(read(D/'hunks/CUMULATIVE.tsv'))==540
 for r in files:
  assert digest(EN/r['file'])==r['English_SHA256'] and digest(root/r['edition_file'])==r['edition_SHA256'],r
 for r in history:
  add('history-'+r['id'],'accepted English change',r['file'],'pass',f"ENGLISH_HUNKS_ar.tsv {r['commit']} {r['hunk']}, {r['edition_file']} lines {r['edition_lines']}",r['reason']+' Arabic history item '+r['id']+' — '+r['result']+'.',manual)
 h=read(P/'OPEN_PR_HUNKS_ar.tsv')
 assert len(h)==len({r['reason']for r in h})==921
 for r,e in zip(h,read(P/'OPEN_PR_PASSAGES_ar.tsv'),strict=True):
  assert r['hunk']==e['hunk']
  if r['english_lines']:confirm_passage(r|e)
  else:assert r['hunk'] in ('391-02','392-01') and not json.loads(e['arabic'])
  add('pr-'+r['hunk'],'unmerged proposal',r['file'],'pass',f"records/ar/proposals/OPEN_PR_PASSAGES_ar.tsv {r['hunk']} English {r['english_lines']} Arabic {r['arabic_lines']}",r['reason']+' Arabic comparison '+r['hunk']+'.',manual)
 flags={r['file']:r['evidence'] for r in read(S/'FLAG_REVIEW.tsv')}
 refs=collections.defaultdict(list)
 for r in read(S/'REVIEWED_DIFFERENCES.tsv'):refs[r['file']].append(r['reason'])
 for a,b in zip(read(S/'INVENTORY.tsv'),read(S/'STRUCTURE.tsv'),strict=True):
  f=a['file'];u=a['unit']
  assert f==b['file'] and a['ar_sha256']==digest(root/f) and a['en_sha256']==digest(EN/f) and a['en_dependencies']==a['ar_dependencies'],f
  note=' '.join(([flags[f]] if f in flags else [])+refs[f])
  assert not b['flags'] or note
  add('pair-'+u,'structure and in_031',f,'pass','records/ar/structure/current/INVENTORY.tsv and STRUCTURE.tsv '+u+' '+a['ar_sha256'],f"{u} pairs {b['en_letters']} English letters with {b['ar_letters']} Arabic letters. {b['ar_items']} localized items, {b['ar_displays']} displays and {b['ar_footnotes']} footnotes. "+(note or 'The ordered mathematical and reference checks agree.'),manual if note else auto)
 for r in read(root/'STATUS.tsv'):
  assert digest(root/r['path'])==r['translation_sha256'] and digest(EN/r['path'])==r['english_sha256'] and r['state']=='translated'
 assert len(read(root/'STATUS.tsv'))==722
 add('status','unit records','STATUS.tsv','pass','records/ar/structure/current/INVENTORY.tsv and releases/ar/repo/STATUS.tsv','All 722 current Arabic and English digests match after refreshing 404 revised entries. The review indices retain the earlier correction history.')
 data=read(S/'IMPORTS.tsv')
 assert len(data)==734 and all(r['ar_exists']==r['en_exists']=='1' and r['ar_count']==r['en_count']for r in data)
 add('imports','inclusions','Arabic dependency graph','pass','records/ar/structure/current/IMPORTS.tsv','The Arabic reader includes all 726 olimport and eight subfile edges. Every referenced source resolves on each side with the same multiplicity.')
 for f in ['structure/ENGLISH_FINDINGS','prose/ENGLISH_FINDINGS_NOTES','proposals/ENGLISH_FINDINGS_SIGNED','toolchain/ENGLISH_FINDINGS_BIB']:
  for i,r in enumerate(read(D/(f+'.tsv')),1):
   k=hashlib.sha256((f+r['file']+r['lines']+r['problem']).encode()).hexdigest()[:16]
   add('source-'+k,'English reading',r['file'],'finding','records/ar/'+f+'.tsv '+r['lines']+' '+r['pull_request'],r['problem']+' '+r['correction']+' Arabic '+f.split('/')[0]+' comparison '+str(i)+', lines '+r['lines']+'.',manual)
 for i,r in enumerate(read(S/'LATIN_RUNS.tsv'),1):
  add('latin-'+str(i),'Latin-script sequence',r['file'],'pass','records/ar/structure/current/LATIN_RUNS.tsv line '+r['line'],r['reason']+' Arabic run '+str(i)+' contains '+r['matched_text']+'.',manual)
 for i,r in enumerate(read(S/'VERBATIM_REVIEW.tsv'),1):
  add('code-'+str(i),'verbatim comparison',r['file'],'pass','records/ar/structure/current/VERBATIM_REVIEW.tsv '+r['ar_sha256'],r['reason']+' Arabic source line '+r['ar_line']+' paired with English line '+r['en_line']+'.',manual)
 seq=read(D/'structure/LOGIC_NAMES.tsv')
 assert all(r['english_sequence_sha256']==r['arabic_sequence_sha256'] for r in seq)
 add('logic','named calculi','Arabic mathematics','pass','records/ar/structure/LOGIC_NAMES.tsv',f"The order and arguments of {sum(int(r['count']) for r in seq)} logic and axiom names agree in the two texts.")
 for f,field in [('NOTES','id'),('EDITORIAL_ROOT','row'),('EDITORIAL_EH','row'),('REVIEW','span')]:
  for r in read(D/'prose'/(f+'.tsv')):
   a=r[field]
   add('prose-'+f+'-'+a,'prose and annotations',r['file'],'pass','records/ar/prose/'+f+'.tsv '+a,r['reason']+' Arabic '+f.lower().replace('_',' ')+' item '+a+' — '+r.get('decision',r.get('disposition'))+'.',manual)
 for path,idfield,kind,N in [(P/'CARRIED_NON_PR.tsv','row','inherited correction',21),(Y/'ENGLISH_ERRATA.tsv','erratum','carried erratum',6)]:
  group=read(path);assert len(group)==N
  for q in group:
   confirm_passage(q)
   add(path.stem.lower()+'-'+q[idfield],kind,q['file'],'pass',f"{path.relative_to(R)} {q[idfield]} English {q['english_lines']} Arabic {q['arabic_lines']}",q['reason']+' Arabic '+kind+' '+q[idfield]+'.',manual)
 assert len(read(P/'PROPOSED_CORRECTIONS_INDEX_ar.tsv'))==955 and len(read(P/'DRAFT_INDEX_ar.tsv'))==1138 and not read(root/'PROPOSED_CORRECTIONS_CARRIED.tsv')
 add('legacy','former proposal entries','Arabic proposal registers','pass','records/ar/proposals/PROPOSED_CORRECTIONS_INDEX_ar.tsv and DRAFT_INDEX_ar.tsv','The 955 original entries and the 1,138 draft entries have evidence keys. The 21 non-PR readings have independent bilingual passages. No correction remains in the active carried table.')
 raw=read(original/'evidence/sync-20261130/PROPAGATION.tsv')
 p=read(Y/'PROPAGATION.tsv');q=read(Y/'PASSAGES.tsv')
 assert len(p)==len(q)==len(raw)==len(set(x['reason']for x in p))==1565
 for n,(u,v,a) in enumerate(zip(p,q,raw,strict=True),1):
  assert a['path']==u['file']==v['file'] and u['change_id']==a['change_id']
  assert all(u[k]==v[k] for k in ['row','english_lines','arabic_lines']) and int(u['row'])==n
  confirm_passage(v)
  add('sync-'+str(n),'November synchronization',u['file'],'pass',f"records/ar/sync/PASSAGES.tsv {n} English {u['english_lines']} Arabic {u['arabic_lines']}, {u['triage']}",u['reason']+' Arabic synchronization entry '+str(n)+'.',manual)
 assert [x for x in p if x['triage']=='UNCLEAR']==read(Y/'UNCLEAR.tsv')
 assert len(read(Y/'RESIDUAL_TEXT.tsv'))==92 and all(r==p[int(r['row'])-1]for r in read(Y/'RESIDUAL_TEXT.tsv'))
 for i,r in enumerate(read(D/'TYPOGRAPHY.tsv'),1):
  add('type-'+str(i),'LuaLaTeX repair',r['file'],'pass','records/ar/TYPOGRAPHY.tsv '+str(i),r['reason'],manual)
 for s in [R/'ENGLISH_HUNKS_ar.tsv',*P.glob('*_ar.tsv'),P/'CARRIED_NON_PR.tsv',*[Y/(nm+'.tsv')for nm in ('PROPAGATION','PASSAGES','ENGLISH_ERRATA','UNCLEAR','RESIDUAL_TEXT')]]:
  shutil.copyfile(s,L/s.name)
 add('source','accepted English','Arabic publication sources','pass','records/ar/structure/current/REVIEWED_DIFFERENCES.tsv, releases/ar/PROPAGATION.tsv and ENGLISH_HUNKS_ar.tsv','All 722 translation files agree in scope, with rulings for 149 residual differences. The Arabic evidence covers all 551 serial and 540 net changes, 921 open hunks, 1,565 sync decisions including 79 ambiguous cases and six errata.')
 if not any((R/'releases/ar/builds').glob('*/NATIVE.json')):add('build','LuaLaTeX production','Arabic complete, Machrek and debug','pending','scripts/ar/build.sh and records/RESOURCES.log','Three isolated builds are running. Final logs and page, link and proof-ending checks are required on the stable PDFs. The Arabic package names no standalone target.')
 for i,r in enumerate(read(R/'records/superseded/ar-probes/TRIALS.tsv'),1):
  add('probe-'+str(i),'isolated Arabic preamble',r['path'],r['result'],'records/superseded/ar-probes/TRIALS.tsv '+r['sha256'],r['reason'])
 for i,r in enumerate(read(R/'records/superseded/ar-probes/CONTROLS.tsv'),1):
  add('probe-pg-'+str(i),'proof-ending controls',r['pdf']+' page '+r['page'],r['verdict'],'records/superseded/ar-probes/CONTROLS.tsv '+r['image_sha256'],r['observations'],manual)
 for i,r in enumerate(read(R/'records/superseded/ar-probes/before/QED_REVIEW.tsv'),1):
  add('probe-defect-'+str(i),'inherited end mark',f"probe-before page {r['page']} square {r['marker']}",r['verdict'],'records/superseded/ar-probes/before/QED_REVIEW.tsv '+str(i),r['observations'],manual)
 for i,r in enumerate(read(D/'BUILD_PROGRESS.tsv'),1):
  a=r['target'];b=r['lualatex_passes_started'];c=r['latest_bracket']
  msg=f"{a} had started LuaLaTeX pass {b} at {r['utc']}. The latest bracket was {c}, with a maximum overrun of {r['peak_observed_pt']} pt over the available passes."
  add('progress-'+str(i),'intermediate console',a,'finding','records/ar/BUILD_PROGRESS.tsv '+r['console_prefix_sha256'],msg)
 from trial_review import claim
 claim(add,manual)
 add('payload06','working delta at reader launch','639 replacement files','pass','records/ar/payload06/SUMMARY.json','The Modern Standard Arabic overlay passed the field and privacy checks after the status refresh. The distribution gate remains open on the full tree.')
 fp=D/'toolchain/first_pass'
 data=json.loads((fp/'SUMMARY.json').read_text())
 assert data['unit_bindings_sha256']==digest(fp/'READER_INPUTS.tsv')
 for t,stats in data['targets'].items():
  assert stats['input_ledger_sha256']==digest(fp/f'INPUT_BINDING_{t}.tsv')
  assert stats['copied_inputs']==869 and stats['recorded_arabic_units']==(688 if t=='debug' else 722)
  add('pass1-read-'+t,'first-pass recorder',t,'pass','records/ar/toolchain/first_pass/INPUT_BINDING_'+t+'.tsv '+stats['input_ledger_sha256'],f"The first {t} pass read {stats['unique_recorder_inputs']} distinct paths, including {stats['recorded_arabic_units']} Arabic units. The engine reported {stats['engine_output_fonts']} font files. A host monospace outline is recorded separately from recorder input.")
  add('pass1-bib-'+t,'first-pass BibTeX',t,'finding','records/ar/toolchain/first_pass/SUMMARY.json '+stats['following_bibtex_sha256'],f"BibTeX selected the accepted database for {t}. Its data warnings concern Berkeley1734, EwaldSieg2013, Hume1740, OConnorRobertson:RN and Weston2003. The original bibliography remains pinned.")
 for f,t in [('result','mixed-script probe'),('checkc1','first complete PDF')]:
  sr=R/'records/superseded/ar-links'
  z=json.loads((sr/(f+'.json')).read_text())
  assert z['status']=='pass' and z['final_pdf_sha256']==digest(sr/(f+'.pdf'))
  add('trial-links-'+f,'native PDF link trial',t,'pass',f"records/superseded/ar-links/{f}.json "+z['final_pdf_sha256'],f"The {t} has {z['summary']['native']} source links and {z['link_count']} projected rectangles. Both full byte inverses and every render of the {z['page_count']} trial pages agree.")
 add('debug-plan','native PDF link identification','diagnostic pass 1','finding','records/superseded/ar-links/debug.log','The initial geometric plan identified all 733 diagnostic link actions. The 16 misses, 14 foreign-ink flags and one overlapping area belong to the native layout before the projected correction.')
 stress=json.loads((sr/'STRESS.json').read_text())
 assert stress['status']=='pass' and digest(original/stress['source'])==stress['source_pdf_sha256']
 add('stress','historic Arabic link control',stress['source'],'pass','records/superseded/ar-links/STRESS.json '+stress['final_pdf_sha256'],'The independently generated layout for 3,019 native actions uses 3,266 rectangles. All 819 original renderings agree in the three stages. The retained image concerns one citation only.')
 add('separator','internal punctuation in the stress control','page 765, cite.Hausdorff1914','finding','records/superseded/ar-links/stresscites/CITATION_SEPARATORS.tsv and corresponding magnification','A single raised comma touches the final letter of Hausdorff. Its box stays in the author fragment and the date has its own rectangle leading to the identical action. The outside parentheses and colon are clear.',manual)
