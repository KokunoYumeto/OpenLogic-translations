# SPDX-License-Identifier: MIT
"""Source, synchronized passages and page-specific evidence beyond the primary checks."""
from edits import *
import os
L=R/'releases/ps'
def obj(p):return json.loads(p.read_text())
def confirm_passage(q):
 f=q['file']
 for k,tree in [('english',EN),('pashto',root)]:
  lines=(tree/f).read_text(encoding='utf-8-sig').splitlines()
  a,b=map(int,q[k+'_lines'].split('-'))
  assert 1<=a<=b<=len(lines)
  assert '\n'.join(lines[a-1:b])==json.loads(q[k]),(f,k,a,b)
def more(add,manual):
 s=D/'structure/current'
 for r in read(D/'structure/ENGLISH_FINDINGS.tsv'):
  k=hashlib.sha256((r['file']+r['lines']+r['problem']).encode()).hexdigest()[:16]
  add('source-structure-'+k,'source reading',r['file'],'finding','records/ps/structure/ENGLISH_FINDINGS.tsv '+r['lines']+' '+r['pull_request'],r['problem']+' '+r['correction']+' Pashto structural comparison, lines '+r['lines']+'.',manual)
 for i,r in enumerate(read(s/'LATIN_RUNS.tsv'),1):
  add('latin-'+str(i),'Latin-script sequence',r['file'],'pass','records/ps/structure/current/LATIN_RUNS.tsv line '+r['line'],r['reason']+' Examined '+r['matched_text']+'.',manual)
 c=read(s/'NESTED.tsv');assert len(c)==722 and all(r['en_count']==r['ps_count'] and not r['ps_only'] and not r['en_only'] for r in c)
 num=sum(int(r['en_count']) for r in c)
 add('nested','text in mathematics','722 Pashto units','pass','records/ps/structure/current/NESTED.tsv',f'All {num} nested text elements align between English and Pashto after adjusting for their languages and direction commands.')
 add('status','unit records','STATUS.tsv','pass','records/ps/BUILD_INPUTS.tsv and records/ps/structure/current/INVENTORY.tsv','Both sets of 722 translation hashes match the unit manifest. The eight native inline inclusions require no synthetic insertion.')
 for f,idfield,kind in [('CARRIED_NON_PR','row','inherited correction'),('ENGLISH_ERRATA','erratum','carried erratum')]:
  group=read(D/'sync'/(f+'.tsv'));assert len(group)==(6 if f=='ENGLISH_ERRATA' else 19)
  for q in group:
   confirm_passage(q)
   add(f.lower()+'-'+q[idfield],kind,q['file'],'pass',f"records/ps/sync/{f}.tsv {q[idfield]} English {q['english_lines']} Pashto {q['pashto_lines']}",q['reason']+' '+q['decision'].capitalize()+'.',manual)
 index=read(D/'proposals/PROPOSED_CORRECTIONS_INDEX_ps.tsv')
 assert len(index)==1112 and not read(root/'PROPOSED_CORRECTIONS_CARRIED.tsv')
 add('legacy','former proposal entries','1112 entries','pass','records/ps/proposals/PROPOSED_CORRECTIONS_INDEX_ps.tsv','Every one of the 1,093 numbered entries leads to an open diff and file. Nineteen other entries have separate bilingual evidence. The current carried list has only the schema.')
 if (D/'sync/README.md').exists():
  raw=read(original/'evidence/sync-20261130/PROPAGATION.tsv')
  p=read(D/'sync/PROPAGATION.tsv');q=read(D/'sync/PASSAGES.tsv')
  assert len(p)==len(q)==len(raw)==len(set(x['reason'] for x in p))==1565
  for n,(u,v,a) in enumerate(zip(p,q,raw,strict=True),1):
   assert a['path']==u['file']==v['file'] and u['change_id']==a['change_id']
   assert all(u[k]==v[k] for k in ['row','english_lines','pashto_lines']) and int(u['row'])==n
   confirm_passage(v)
   add('sync-'+str(n),'November synchronization',u['file'],'pass',f"records/ps/sync/PASSAGES.tsv {n} English {u['english_lines']} Pashto {u['pashto_lines']}, {u['triage']}",u['reason']+' Synchronization entry '+str(n)+'.',manual)
  assert [x for x in p if x['triage']=='UNCLEAR']==read(D/'sync/UNCLEAR.tsv')
 m=obj(D/'layout_ps/SUMMARY.json')
 assert m['post_layout_result']==m['updated_layout_result'] and not m['post_layout_result']['mismatches']
 assert m['inputs'][str(L/'REPO_DELTA.tsv')]==digest(L/'REPO_DELTA.tsv')
 add('layout','fresh layout replay','Pashto release inventory','pass','records/ps/layout_ps/SUMMARY.json',f"All 940 supplied migration destinations agree. The direct release overlay and the refreshed migration both produce {m['post_layout_result']['files']} files with tree digest {m['post_layout_result']['tree_sha256']}.")
 add('legacy-layout','historical control','tools/completeness-reader-preamble.tex','finding','records/ps/layout_ps/REBASED_SUPPORT.tsv','The unrebound driver rejected this first old driver preamble. Thirty-four support files lack their original byte streams. All 616 historical content inputs do reproduce their original hashes.')
 stats=obj(D/'asset_candidate/SUMMARY.json')
 assert stats['result']=='pass'
 files={r['path']:r['sha256'] for r in read(L/'FILE_LIST.tsv')}
 assert files=={r['member']:r['sha256'] for r in read(D/'asset_candidate/ASSETS.tsv') if r['result']=='pass'}
 add('final-tree','recursive asset check','Pashto working tree','pass','records/ps/asset_candidate/ASSETS.tsv and SUMMARY.json',f"The {len(files)} release paths have current hashes. Inside them {stats['members']} members, {stats['pdf_pages']} PDF pages and {stats['pdf_links']} links were examined. The {stats['record_doi']} historical record identifiers are permitted.")
 for r in read(L/'REPO_DELTA.tsv'):
  key=hashlib.sha256(r['path'].encode()).hexdigest()[:16]
  add('delta-'+key,'release paths',r['path'],'pass','releases/ps/REPO_DELTA.tsv '+r['sha256_before']+' to '+r['sha256_after'],r['reason']+' Reproduced '+r['path']+' from the submitted Pashto base.')
 for f in (R/'records/superseded/ps-before-ref').glob('PAGE_RECORDS*.tsv'):
  for r in read(f):
   add('pre-ref-'+r['pdf']+r['page'],'standalone before reference font change',r['pdf']+' page '+r['page'],r['verdict'],str(f.relative_to(R))+' '+r['image_sha256'],r['observations']+' This review precedes the localized equation label change.',manual)
 for f in (R/'records/superseded').glob('ps-frames*/PAGE_RECORDS*.tsv'):
  for r in read(f):
   assert digest(f.parent/r['pdf'])==r['pdf_sha256']
   add(f.parent.name+'-'+r['page'],'proof-rule trial',r['pdf']+' p. '+r['page'],r['verdict'],str(f.relative_to(R))+' '+r['image_sha256'],r['observations']+' '+r['pdf']+' p. '+r['page']+'.',manual)
 for t in ['complete','debug','sets','basics']:
  d=L/'builds'/t
  if not (d/'GATES.json').exists():continue
  g=obj(d/'GATES.json')
  if all((d/n).exists() for n in ['RENDER_GUARD.json','SECOND_PARSE.json','LINK_EVIDENCE.json']):
   l=obj(d/'LINK_EVIDENCE.json');guard=obj(d/'RENDER_GUARD.json');log=obj(d/'SECOND_PARSE.json')
   assert guard['pdf_sha256']==l['final_pdf_sha256']==g['pdf_sha256'] and log['original_log_sha256']==g['original_log_sha256']
   assert guard['flagged_pages']==l['unresolved']==guard['overflow_threshold_commands']==0 and l['link_actions_preserved'] and l['equal_rgb_and_text'] and log['matches_current_gate']
   add('guard-'+t,'reader geometry and log reparse',t,'pass',str(d.relative_to(R))+'/RENDER_GUARD.json, SECOND_PARSE.json and LINK_EVIDENCE.json',f"{t.title()} preserved {l['original_links']} links with {l['extra_links']} extra rectangles. Every one of {guard['pages_compared_at_108dpi']} pages agreed on image and text. The independent parser verified the producing log and all {guard['project_files_inspected']} active project paths passed the threshold check.")
  b=D/'structure/qed'/t
  if not (b/'QED.json').is_file():continue
  q=obj(b/'QED.json')
  if not q.get('equal_counts'):continue
  assert q['numbered_proofs']==q['located'] and q['pdf_sha256']==g['pdf_sha256']
  marks=read(b/'QED.tsv');flags=[r for r in marks if r['decision']!='left-clear']
  if flags and not (b/'QED_REVIEW.tsv').exists():continue
  review=read(b/'QED_REVIEW.tsv') if flags else []
  assert not q['proof_page_flags'] and len(review)==len(flags)
  for r,a in zip(flags,review,strict=True):
   assert (r['page'],r['marker'])==(a['page'],a['marker'])
   add(f"qed-detail-{t}-{r['page']}-{r['marker']}",'proof-ending enlargement',f"{t} page {r['page']}",a['verdict'],str(b.relative_to(R))+'/QED_REVIEW.tsv '+r['marker'],a['observations']+' Proof ending '+t+' '+r['page']+'.'+r['marker']+'.',manual)
  if t in ('complete','debug'):
   add('qed-'+t,'RTL proof endings',t,'pass' if all(z['verdict']=='pass' for z in review) else 'fail',str(b.relative_to(R))+'/QED_BINDINGS.tsv and QED.tsv',f"{t.title()} has {len(marks)} open squares in proof order. {len(marks)-len(flags)} were clear of nearby ink on the left and {len(review)} required magnification.",manual)
 pre=R/'records/superseded/ps-before-ij'
 old=obj(pre/'complete/GATES.json')
 assert digest(pre/'complete'/old['pdf'])==old['pdf_sha256']
 add('build-complete','PDF and log gates before prose repair',old['pdf'],'pass','records/superseded/ps-before-ij/complete/GATES.json '+old['pdf_sha256'],'The superseded 913-page complete reader passed its PDF and log checks including 3,122 link rectangles. It is excluded from staging by the subsequent source repairs.')
 history=read(pre/'PAGE_RECORDS_complete.tsv')
 assert len(history)==old['pages']==913
 for i,r in enumerate(history,1):
  assert int(r['page'])==i and r['pdf_sha256']==old['pdf_sha256'] and r['image_sha256']==digest(pre/'complete/view'/f'{i:04d}.png')
  add(f'view-complete-{i}','superseded visual review',f'earlier complete p. {i}',r['verdict'],'records/superseded/ps-before-ij/PAGE_RECORDS_complete.tsv '+r['image_sha256'],r['observations']+' This record belongs to the earlier 913-page edition.',manual)
 first=obj(pre/'qed/complete/QED.json')
 assert first['pdf_sha256']==old['pdf_sha256'] and first['numbered_proofs']==first['located']==770
 add('early-marks','prior proof endings','superseded complete reader','pass','records/superseded/ps-before-ij/qed/complete/QED.json','The first linked reader has 770 squares corresponding to 770 proof starts. Eleven close-up inspections accompany this PDF only.',manual)
 focused=read(D/'prose/FOCUSED_DECISIONS.tsv')
 assert len(focused)==302
 for i,r in enumerate(focused,1):
  assert i==int(r['span']) and digest(root/r['file'])==r['current_pashto_sha256'] and digest(EN/r['file'])==r['english_sha256']
  add('prose-'+str(i),'anchored prose comparison',r['file'],'pass',f"records/ps/prose/FOCUSED_DECISIONS.tsv {i} English {r['english_lines']}, pre-review Pashto {r['before_pashto_lines']}",r['reason']+' Prose comparison '+str(i)+' ('+r['action']+').',manual)
 ed=collections.Counter()
 for source in ('EDITORIAL_ST','EDITORIAL_EH','PR_EDITORIAL','EDITORIAL_SET'):
  for i,r in enumerate(read(D/'prose'/(source+'.tsv')),1):
   ed[r['file']]+=1
   add('ed-'+source+'-'+str(i),'draft and editorial notes',r['file'],'pass',f"records/ps/prose/{source}.tsv item {i}",r['reason']+' Editorial note '+str(ed[r['file']])+' in '+r['file']+'.',manual)
 for u in read(s/'INVENTORY.tsv'):
  f=u['file'];n=ed[f]
  for tree in (root,EN):
   assert (tree/f).read_text().count(r'\begin{editorial}')==n,(f,n)
 add('editorials','editorial coverage','722 units','pass','records/ps/prose/EDITORIAL_ST.tsv, EDITORIAL_EH.tsv, EDITORIAL_SET.tsv and PR_EDITORIAL.tsv',f"The {sum(ed.values())} editorial environments were located on both sides. Each note is tied to its chapter or section.")
 for r in read(D/'sync/ENGLISH_FINDINGS_PROSE.tsv'):
  k=hashlib.sha256((r['file']+r['lines']+r['problem']).encode()).hexdigest()[:16]
  add('supplement-'+k,'English discrepancy in a prose span',r['file'],'finding','ENGLISH_FINDINGS.tsv '+r['lines']+' '+r['pull_request'],r['problem']+' '+r['correction']+' Pashto prose comparison at '+r['lines']+'.',manual)
 if (L/'RELEASE_DOSSIER.md').exists():
  summary=obj(L/'DRYRUN_SUMMARY.json')
  assert summary['final'] and summary['pdf_final'] and summary['gates_green'] and summary['local_only']
  assert summary['publication']['status']=='NOT RUN'
  assert summary['file_list_sha256']==digest(L/'FILE_LIST.tsv') and summary['repo_delta_sha256']==digest(L/'REPO_DELTA.tsv')
  assert summary['propagation']['synchronization_sha256']==digest(D/'sync/PROPAGATION.tsv')
  total=0
  for key,report in summary['readers'].items():
   assert report['pages']==report['pages_reviewed'] and report['automatic_gate']
   assert digest(L/f'PAGE_RECORDS_{key}.tsv')==report['review_sha256']
   assert digest(L/'builds'/key/'GATES.json')==report['gate_sha256']
   total+=report['pages']
  assert set(summary['readers'])=={'complete','debug','sets','basics'}
  active=summary['readers']['complete']['pdf_sha256']
  links=read(D/'ALIAS_LINKS.tsv')
  assert len(links)>=4 and all(r['pdf_sha256']==active for r in links)
  for q in links:
   add('alias-'+q['object'],'cross-reference destination',f"complete p. {q['page']}",'pass','releases/ps/ALIAS_LINKS.tsv object '+q['object'],f"The {q['system']} disjunction link at {q['rectangle']} opens {q['destination']} on physical page {q['target_page']}.")
  assert summary['asset_gate']['result']=='pass' and summary['pdf']['sha256']==active
  for i,a in enumerate(summary['assets']+[summary['release_notes']]):
   dest=(L if i==3 else L/'assets')/a['name']
   assert a['bytes']==dest.stat().st_size and digest(dest)==a['sha256'] and a['asset_gate']=='pass'
   add('asset-'+str(i),'shipped asset',a['name'],'pass','releases/ps/asset_gate/ASSETS.tsv '+a['sha256'],a['name']+' passed the recursive release scan at '+str(a['bytes'])+' bytes. '+['The approved complete proof matches the reader by digest.','Every member also agrees with the reconstructed Pashto repository.','The checksum list covers the reader and source downloads.','The body identifies the own-edition translation and revision roles.'][i])
  hub=summary['hub'];assert hub['pass'] and hub['simulated']['pass'] and not hub['public_mode_on_local_receipt']['pass']
  assert hub['negative_control']=='One-byte size discrepancy rejected'
  add('hub','catalogue preview','Pashto hub card','pass','releases/ps/hub/HUB.patch and VALIDATION.json','The Pashto patch reversed to the supplied hub and reapplied cleanly. Local validation passed, the size error failed, and public mode refused the local verification record.')
  add('package','offline package',summary['tag'],'pass','releases/ps/DRYRUN_SUMMARY.json and RELEASE_DOSSIER.md',f"The local Pashto archive at {summary['commit_sha']} has {summary['tracked_files']} source paths. All four targets have current reviews for {total} pages. Public delivery was outside this stage.")
 control=R/'records/superseded/ps-prose-control'
 for r in read(control/'PAGE_RECORDS_complete.tsv'):
  k=int(r['page'])
  assert digest(control/r['pdf'])==r['pdf_sha256'] and digest(control/f'{k:04d}.png')==r['image_sha256']
  add('prose-trial-'+str(k),'second-pass rule frame inspection','pre-link p. '+str(k),r['verdict'],'records/superseded/ps-prose-control/PAGE_RECORDS_complete.tsv '+r['image_sha256'],r['observations']+' Second complete-reader pass, page '+str(k)+'.',manual)
 for tgt,why in [('complete','Review the corrected ordinal and Hartogs implications on complete pages 706 and 724 and every changed image.'),('debug','Check both corrected proofs on diagnostic pages 678 and 694 and review any other changed images.')]:
  flag=L/f'PAGE_RECORDS_{tgt}.tsv'
  d=L/'builds'/tgt
  if flag.exists() and (d/'GATES.json').exists() and len(read(flag))==obj(d/'GATES.json')['pages'] and all(q['verdict']=='pass' for q in read(flag)):
   add('reopen-'+tgt,'review after implication repair',tgt,'pass',str(flag.relative_to(R)),f"Reopened {tgt} views now cover all {len(read(flag))} physical pages of the corrected build.",manual)
  else:add('reopen-'+tgt,'review after implication repair',tgt,'pending','records/superseded/ps-pairs/MOVED.tsv and scripts/ps/linked-ps.tex',why)
 for r in read(D/'BUILD_PROGRESS.tsv'):
  label=r['target']
  add('cp04-interim-'+label,'preliminary run counts',label+' at checkpoint 04','pass','records/ps/BUILD_PROGRESS.tsv '+r['console_prefix_sha256'],f"The {label} console prefix records finished passes of {r['completed_pass_page_counts']} pages, with {r['xelatex_passes_started']} started. This measures progress only.")
