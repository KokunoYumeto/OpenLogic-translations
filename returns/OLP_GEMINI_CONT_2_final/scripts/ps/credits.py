# SPDX-License-Identifier: MIT
"""Pashto release credits, independently tied to Pashto release records."""
from pathlib import Path
import json,csv,hashlib,collections,re,sys
BASE=Path('trees/ps')
WORK=Path('work/locale/ps')
OUT=Path('run/records/ps/attribution')
TAG='v1.2.0-olp-a699128f'
ONE='GPT-5.6 Sol in OpenAI Codex at reasoning effort ultra'
TWO='GPT-6 Sol in OpenAI Codex at reasoning effort ultra'
THREE='GPT-6.1 Sol in OpenAI Codex at reasoning effort ultra'
PRO='GPT-6 Astra (ChatGPT Pro mode)'
GEM='Gemini 4 Neon (Google) at extra high effort'
OP='Claude Opus 5.5 (Anthropic) at effort max'
AI=(f'The Open Logic Project contributors wrote the English text. {ONE} translated units 1–311 into Pashto. {TWO} translated units 312–608. {THREE} translated units 609–722 and revised earlier material. '
 f'{PRO} carried out the November 2026 synchronization, layout migration, native PDF link work and documentation. {OP} coordinated, integrated and reviewed the earlier work. '
 f'{GEM} prepared the initial update to a699128f, right-to-left typesetting fixes and release package. {PRO} checked the accepted English, restored divergent passages and prepared the current release. '
 'This is an AI translation. No independent human or native-speaker review is claimed.')
PS=(f'د انګرېزي متن ليکوالان د اوپن لاجک پروژې ونډه‌وال دي۔ د پښتو ژباړې ۱–۳۱۱ واحدونه {ONE} ژباړلي دي۔ د ۳۱۲–۶۰۸ واحدونو ژباړه {TWO} کړې ده۔ د ۶۰۹–۷۲۲ واحدونو ژباړه او د پخواني متن بياکتنه {THREE} کړې ده۔ '
 f'د ۲۰۲۶ کال د نومبر بدلونونه، د بڼې لېږد، د پي ډي اېف د تړنو کار او لارښودونه {PRO} برابر کړي دي۔ د پخواني کار همغږي، يوځاے کول او کتنه {OP} کړې ده۔ '
 f'د a699128f لومړنے سمون، له ښي نه کيڼ لوري ته د ليکدود سمونونه او د خپرونې لومړنۍ بسته {GEM} چمتو کړې ده۔ {PRO} له منل شوي انګرېزي متن سره پرتله کړې، توپير لرونکې برخې ئې بېرته ورسره برابرې کړې او اوسنۍ خپرونه ئې چمتو کړې ده۔ '
 'دا د مصنوعي ځيرکتيا ژباړه ده۔ د انسان يا د پښتو د مورنۍ ژبې د ويونکي د خپلواکې کتنې ادعا نۀ کېږي۔')
def sha(x):return hashlib.sha256(x).hexdigest()
def table(name,header,rows):
 with (OUT/name).open('w',encoding='utf-8',newline='') as f:
  w=csv.writer(f,delimiter='\t',lineterminator='\n')
  w.writerow(header.split());w.writerows(rows)
def current():
 edits={}
 for p in ['README.md','README.en.md','CONTRIBUTING.md']:
  lines=(BASE/p).read_text().splitlines(keepends=True)
  for i,s in enumerate(lines):
   if s.startswith('دا پښتو نسخه د Open Logic Project'):
    lines[i]='دا پښتو نسخه د اوپن لاجک پروژې د منل شوي انګرېزي متن ('+chr(96)+'a699128f'+chr(96)+') ټول ۷۲۲ واحدونه رانغاړي۔ هغه وړانديزونه چې لا په اصلي متن کښې نۀ دي منل شوي، په دې نسخه کښې نشته۔\n\n'+PS+'\n'
   elif s.startswith('Send a pull request changing'):
    lines[i]=s.split(' This edition carries ')[0]+' No unmerged proposal is included.\n'
   elif s.startswith('The original credits and licenses remain'):lines[i]=AI+'\n'
   elif s.startswith('Clone upstream OpenLogic,'):
    lines[i]=s.replace('Clone upstream OpenLogic,','Check out upstream OpenLogic at '+chr(96)+'a699128f'+chr(96)+',').replace('xelatex; a command','xelatex. A command')
   elif s.startswith('دا زېرمتون د OpenLogic'):
    lines[i]=s.replace('یو څپرکی','د سټونو څپرکی او د هغه د بنسټونو برخه')
   elif '[Exact migration record]' in s:lines[i]=s.replace('[Exact migration record]','[Historical migration record]')
  z=''.join(lines)
  assert AI in z and (PS in z)==(p!='README.en.md') and '1,112' not in z
  edits[p]=z.encode()
 p='README.ps-Arab-PK.md'
 z=(BASE/p).read_text()
 z=z.replace('[Current native-language and English build instructions]', '[د جوړولو اوسنۍ لارښوونې او د ژباړې نسبت / Current build instructions and translation credits]')
 z=z.replace('New documentation: CC BY 4.0. AI-produced by '+PRO+' and updated by '+GEM+'; no independent human review is claimed.',PS+'\n\n'+AI+'\n\nNew documentation is licensed under CC BY 4.0.')
 assert PS in z and AI in z
 edits[p]=z.encode()
 p='BUILD.md'
 z=(BASE/p).read_text().replace('Requirements:', '## Requirements')
 z+='\n## د خپرونې دوتنې / Release files\n\n'
 z+='په خپرونه کښې بشپړ پښتو کتاب او د سرچينو بسته شته۔ د تېروتنو د موندنې نسخه، د سټونو څپرکی او د بنسټونو برخه د کتنې لپاره جلا جوړېږي۔\n\n'
 z+='The release contains the complete Pashto PDF and the source archive. The debug reader, the sets chapter and the basics section are additional build checks. Their local outputs are '+chr(96)+'open-logic-debug-ps.pdf'+chr(96)+', '+chr(96)+'sets-ps.pdf'+chr(96)+' and '+chr(96)+'basics-ps.pdf'+chr(96)+'. See [the README](README.md) for the source revision and translation credits.\n'
 edits[p]=z.encode()
 p='EDITIONS.tsv'
 z=(BASE/p).read_text().replace('newest_release','release_tag').replace('\turl\n','\tasset_link\n')
 z=z.replace(TAG+'\tTEX','v1.1.2\tTEX').replace(TAG+'\tEPUB','v1.1.2\tEPUB')
 assert all(t.split('\t')[4] in t.split('\t')[7] for t in z.splitlines()[1:])
 edits[p]=z.encode()
 p='SOURCE_CORRECTIONS.md'
 note='# Historical Pashto source review\n\nدا د پخوانيو نسخو د کتنې ثبت دے۔ اوسنۍ خپرونه د انګرېزي منل شوې نسخې '+chr(96)+'a699128f'+chr(96)+' له مخې ده۔\n\nThese notes describe earlier Pashto drafts. Their references, hashes and correction decisions apply to those drafts. The current release follows the accepted English at '+chr(96)+'a699128f'+chr(96)+' and excludes unmerged proposals. See [the current instructions](README.md) and [source status](STATUS.tsv).\n\n---\n\n'
 edits[p]=note.encode()+(BASE/p).read_bytes()
 return edits
def provenance():
 sources=[]
 for fn,i,note in [
 ('edition/README.en.original.md',7,'Earlier releases distinguish November transfer from integration, build and checks.'),
 ('edition/README.en.original.md',9,'The edition identifies the Open Logic contributors, original revision 9620cc73 and component notices.'),
 ('edition/README.en.original.md',11,'Three unit ranges and revision of earlier translations are assigned in OpenAI Codex, all with Ultra reasoning.'),
 ('edition/README.original.md',11,'Pashto release text independently lists the boundaries at 311 and 608 and the revision of earlier material.'),
 ('edition/README.ps-Arab-PK.original.md',11,'The archived native-language release names the same three translators and Ultra at each stage.'),
 ('evidence/sync-20261130/README.md',7,'The November transfer is explicitly described as ChatGPT Pro work.'),
 ('EXPERT_REVIEW.ps-Arab-PK.md',3813,'The expert record independently identifies the first 311 units and the following production stream.'),
 ('README.en.md',next(i for i,s in enumerate((BASE/'README.en.md').read_text().splitlines(),1) if s.startswith('The original credits')),'The incoming edition distinguishes layout and native links, preparation for a699128f and review.'),
 ('README_MIGRATION.json',4,'The saved migration identity confirms ChatGPT Pro mode for the earlier documentation.')]:
  b=(BASE/fn).read_bytes();s=b.decode('utf-8-sig').splitlines()[i-1]
  sources.append([fn,i,sha(b),sha(s.encode()),note])
 table('SOURCES.tsv','input_file line sha256 line_sha256 evidence',sources)
 docs=json.loads((BASE/'README_MIGRATION.json').read_text())
 originals=[]
 for a in docs['originals']+docs['prior_delivered']:
  n=a['path'];b=(WORK/n).read_bytes();assert b==(BASE/n).read_bytes()
  assert sha(b)==a['sha256']
  originals.append([n,len(b),a['sha256'],sha(b)])
 table('PRESERVED.tsv','file bytes migration_sha256 final_sha256',originals)
 rows=[];names={'gpt-6-sol':TWO,'gpt-6.1-sol':THREE}
 for p in sorted((BASE/'evidence').glob('*MODEL_PROVENANCE.json')):
  b=p.read_bytes();a=json.loads(b.decode('utf-8-sig'))
  assert a['reasoning_effort']=='ultra'
  rows.append([p.relative_to(BASE),sha(b),names[a['model']]])
 table('RUNTIME_RECORDS.tsv','file sha256 recorded_setting',rows)
 assert len(rows)==127
 return len(originals),len(rows)
old=re.compile(r'(?i)effort (?:setting )?(?:was |is )?(?:not exposed|unavailable|not recorded|not disclosed)|Astra Pro in ChatGPT|هڅ[هې][^.۔\n]{0,35}ن[هۀ] (?:وه |ده )?(?:ښودل|څرګند|ثبت|معلوم)|د استدلال کچه[^.۔\n]{0,30}ن[هۀ] (?:وه|ده)')
def sweep(edits):
 current_files=[];archived=[];mentions=[]
 for p in sorted(WORK.rglob('*')):
  rel=p.relative_to(WORK)
  if not p.is_file() or any(t in rel.parts for t in ['.git','__pycache__']):continue
  if rel.parts[0] in ('edition','releases','evidence','readers','ps-Arab-PK'):
   if p.suffix.lower() in ('.tsv','.md','.txt','.json','.tex'):
    b=p.read_bytes()
    if b'not exposed' in b or b'ChatGPT' in b or b'effort setting' in b:
     for i,line in enumerate(b.decode('utf8','replace').splitlines(),1):
      if old.search(line):archived.append([rel,i,sha(line.encode())])
   continue
  if p.suffix.lower() in ['.aux','.xdv','.fls','.fdb_latexmk','.out','.log','.toc','.idx','.bbl','.blg','.gz'] and not (BASE/rel).exists():continue
  b=p.read_bytes()
  if rel.as_posix()=='SOURCE_CORRECTIONS.md':
   prev=(BASE/rel).read_bytes();assert b.endswith(prev);b=b[:-len(prev)]
  if b'\0' in b:continue
  s=b.decode('utf-8-sig','replace')
  prior=(BASE/rel).read_bytes().decode('utf-8-sig','replace') if (BASE/rel).is_file() else ''
  if rel.as_posix()=='SOURCE_CORRECTIONS.md':prior=''
  n0=len(old.findall(prior));n1=len(old.findall(s))
  current_files.append([rel,sha(b),n0,n1])
  if rel.as_posix() in edits:
   assert not re.search(r'\b(?:1,112|1112)\b',s)
   for i,line in enumerate(s.splitlines(),1):
    leftover=line
    for name in (ONE,TWO,THREE,GEM,OP,PRO):
     for _ in range(line.count(name)):
      mentions.append([rel,i,name.replace(PRO,'GPT-6 Astra (OpenAI), ChatGPT Pro mode')])
     leftover=leftover.replace(name,'')
    assert not re.search(r'GPT-|Gemini 4|Claude Opus',leftover)
 table('CURRENT_SWEEP.tsv','file scanned_sha256 prior_in041_hits final_in041_hits',current_files)
 table('EARLIER_HITS.tsv','archival_record line final_line_sha256',archived)
 table('SETTINGS.tsv','file line normalized_setting',mentions)
 assert not sum(r[-1] for r in current_files)
 return {'current_text_files':len(current_files),'current_files_with_stale_mode_before':sum(r[-2]>0 for r in current_files),'current_files_changed_for_in041_section_2':sum(r[-2]>0 and r[-1]==0 for r in current_files),'residual_hits':sum(r[-1] for r in current_files),'archival_lines_in_separate_records':len(archived),'archival_files_with_hits':len({r[0] for r in archived}),'checked_current_document_occurrences':len(mentions)}
def main():
 OUT.mkdir(parents=True,exist_ok=True)
 edits=current()
 changed=[]
 for name,data in edits.items():
  p=WORK/name;b=(BASE/name).read_bytes()
  if p.read_bytes()!=data:
   assert '--verify' not in sys.argv and p.read_bytes()==b,name
   p.write_bytes(data)
  assert p.read_bytes()==data
  changed.append([name,sha(b),sha(data)])
 table('DOCUMENTS.tsv','file input_sha256 final_sha256',changed)
 orig,n=provenance()
 report=sweep(edits)
 report.update({'current_documents_updated':len(edits),'earlier_READMEs_identical':orig,'provenance_records_checked':n,'unresolved_credit_settings':0,'scope':'Current repository text. The historical source-correction record is examined only above its archive boundary. The five saved README files and long-term evidence are recorded separately. The earlier sync records and versioned readers are historical.'})
 (OUT/'SUMMARY.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
 print(report)
if __name__=='__main__':main()
