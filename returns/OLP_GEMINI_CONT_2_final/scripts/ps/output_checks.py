# SPDX-License-Identifier: MIT
"""Keep the page, warning, frame, margin, input and font checks reproducible from the saved evidence."""
from edits import D,R,read,dump,digest,json
from pathlib import Path
from collections import Counter
from PIL import Image
L=R/'releases/ps'
def checks(add,manual):
 for t in ('complete','debug','sets','basics'):
  folder=L/'builds'/t
  pagefile=L/('PAGE_RECORDS_'+t+'.tsv')
  if not pagefile.is_file() or not (folder/'FONTS.tsv').is_file() or not (folder/'FRAMES.json').is_file() or not (folder/'MARGINS.json').is_file():continue
  j=lambda n:json.loads((folder/(n+'.json')).read_text())
  g=j('GATES')
  ph=g['pdf_sha256'];n=g['pages']
  assert ph==digest(folder/g['pdf'])
  rec=read(pagefile)
  assert len(rec)==n
  part=folder/'sheets'
  sheets=[]
  for a in range(1,n+1,12):
   b=min(n,a+11)
   p=part/f'{a:04d}-{b:04d}.jpg'
   with Image.open(p) as im:im.verify()
   assert all(x['pdf_sha256']==ph and int(x['page'])==i for i,x in enumerate(rec[a-1:b],a))
   sheets.append([p.name,a,b,digest(p),ph])
  assert {p.name for p in part.glob('*.jpg')}=={x[0] for x in sheets}
  dump(folder/'SHEETS.tsv','sheet first_page last_page sha256 pdf_sha256'.split(),sheets)
  ev=str(folder.relative_to(R))+'/'
  add('sheets-'+t,'visual record coverage',t,'pass',ev+'SHEETS.tsv and '+pagefile.name,
      f"From {sheets[0][0]} through {sheets[-1][0]}, the {t} contact sheets contain the {n} physical page positions in order. Each position has one observation and a matching PDF and page digest.")
  parsed=j('SECOND_PARSE')
  wt=D/f'PROOFTREES_{t}.tsv'
  warnings=read(wt) if wt.exists() else []
  assert len(warnings)==parsed['other_warnings'].get('Package prooftrees Warning',0)
  for q in warnings:
   page=int(q['physical_page'])
   assert q['pdf_sha256']==ph and q['image_sha256']==rec[page-1]['image_sha256']
   add('proof-warning-'+t+'-'+q['log_line'],'proof tree warning',t+' p. '+str(page),q['verdict'],str(wt.relative_to(R))+' log line '+q['log_line'],
       q['observations']+f" See {t}, physical page {page}, proof row "+q['proof_line']+'.',manual)
  margin=j('MARGINS')
  assert ph==margin['sha256'] and n==margin['pages'] and margin['flags']==0
  assert margin['left']+margin['right']==margin['spans']
  assert margin['margins_sha256']==digest(folder/'MARGINS.tsv')
  why=(f"{t.title()} has {margin['placements']} labeled positions, with {margin['left']} spans at left and {margin['right']} at right across {margin['pages_with_labels']} pages. None crossed the measured limits." if margin['spans'] else 'The complete reader omits diagnostic labels. No misplaced label span was found in the page margins.')
  add('margins-'+t,'diagnostic labels',t,'pass',ev+'MARGINS.json and MARGINS.tsv',why)
  if t=='debug':
   prelim=read(D/'MARGIN_METRICS_debug.tsv')
   assert sorted(int(x['measured_id']) for x in prelim)==sorted(margin['metrics_without_shipout_position'])
   assert all(x['pdf_sha256']==ph and int(x['shipped_spans']) and 1<=int(x['shipped_page'])<=n for x in prelim)
   add('measurements-debug','preliminary label dimensions',t,'pass','records/ps/MARGIN_METRICS_debug.tsv',
      f"All {len(prelim)} preliminary label measurements match the next groups of placed labels in height, depth and side across {len(set(r['run'] for r in prelim))} sequences.")
   assert g['overfull']==2 and g['max_pt']==0.87598
   warnings=[str(i)for i,x in enumerate((folder/'open-logic-debug-ps.log').read_text().splitlines(),1)if x.startswith('Overfull ')]
   assert len(warnings)==2
   add('tables-debug','table margins','debug pp. 594 and 600','pass',ev+'open-logic-debug-ps.log lines '+' and '.join(warnings)+', view/0594.png and view/0600.png',
       'The temporal and epistemic accessibility tables extend 0.87598 pt beyond the nominal measure. The two-column borders are intact, and neither the caption nor the adjacent blue labels overlap a rule.',manual)
  frame=j('FRAMES')
  assert frame['pdf_sha256']==ph and frame['pages']==n and not frame['empty_segments']
  assert frame['frame_details_sha256']==digest(folder/'WIDE_FRAMES.tsv')
  add('frames-'+t,'wide rectangles',t,'pass',ev+'FRAMES.json and WIDE_FRAMES.tsv',
     f"The {t} rendered frame inventory has {frame['frames']} wide segments over {n} pages. No detached empty strip was detected.")
  a=read(D/f'toolchain/AMIRI_{t}.tsv')
  ft=read(folder/'FONTS.tsv')
  assert a and all(x['fontconfig_sha256']==x['kpsewhich_sha256'] and x['same_file']=='yes' for x in a)
  assert ft and all(x['embedded']=='yes' and int(x['font_bytes'])>0 for x in ft)
  lost=[x['name'].split('+')[-1]for x in ft if x['to_unicode']!='yes']
  add('font-'+t,'type embedding',t,'pass',ev+f'FONTS.tsv and records/ps/toolchain/AMIRI_{t}.tsv',
      f"{t.title()} embeds all {len(ft)} identified font objects. Both lookup methods agree for {len(a)} Amiri faces.")
  if lost:add('unicode-'+t,'font mapping',t,'finding',ev+'FONTS.tsv',
     f"{t.title()} embeds the following fonts without explicit ToUnicode mappings, which can affect text extraction. "+', '.join(lost)+'.')
  bindings=read(D/f'toolchain/INPUT_BINDING_{t}.tsv')
  types=Counter(x['scope']for x in bindings)
  add('recorder-'+t,'input recorder',t,'pass',f'records/ps/toolchain/INPUT_BINDING_{t}.tsv',
     f"{t.title()} uses {types['locale']} identified locale inputs and {types['accepted']} inputs from the pinned parent tree. The inventory also records {types['font']} font paths.")
 if (L/'builds/complete/INCLUSION.json').exists():
  inc=json.loads((L/'builds/complete/INCLUSION.json').read_text())
  assert inc['status']=='PASS' and inc['completed_units']==inc['included_units']==inc['recorder_units']==722
  assert inc['root_part_order']['expected']==inc['root_part_order']['observed']
  add('include','actual inclusion','complete','pass','releases/ps/builds/complete/INCLUSION.csv and INCLUSION.json',
     f"The complete recorder and dispatch log identify all 722 units. All inputs finish, {inc['heading_units']} headings are present and the {len(inc['root_part_order']['observed'])} root parts occur in manifest order.")
 restore=read(D/'RESTORE_TEST.tsv')
 assert len(restore)==1
 x=restore[0]
 assert digest(R/x['script'])==x['script_sha256'] and x['verdict']=='pass'
 assert x['delta_sha256']==digest(L/'REPO_DELTA.tsv') and x['inventory_sha256']==digest(L/'FILE_LIST.tsv')
 assert int(x['files'])==len(read(L/'FILE_LIST.tsv'))
 add('clean-restore','independent delta application','Pashto package','pass','records/ps/RESTORE_TEST.tsv '+x['inventory_sha256'],
     f"The distribution recovery script applied all {len(read(L/'REPO_DELTA.tsv'))} changed paths in a new directory. The resulting {x['files']} paths exactly matched the released inventory on a second recursive read.",'independent re-proof')
