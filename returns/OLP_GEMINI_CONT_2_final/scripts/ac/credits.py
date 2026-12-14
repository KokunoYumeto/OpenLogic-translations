# SPDX-License-Identifier: MIT
"""Attribution from the Classical Arabic releases and dated driver. Reconcile live disclosures."""
from pathlib import Path
import csv,hashlib,re,json,sys,ast
BASE=Path('trees/ar-classical')
WORK=Path('work/locale/ar-classical')
D=Path('run/records/ar-classical')
OUT=D/'attribution'
SOURCE_TAG='ar-classical-olp-0722-a699128f-20261211'
TAG=SOURCE_TAG[:-8]+'20261213'
REPO='https://github.com/KokunoYumeto/OpenLogic-ar'
ONE='GPT-5.6 Sol in OpenAI Codex at reasoning effort ultra'
TWO='GPT-6 Sol in OpenAI Codex at reasoning effort ultra'
THREE='GPT-6 Astra in OpenAI Codex at reasoning effort ultra'
FOUR='GPT-6.1 Sol in OpenAI Codex at reasoning effort ultra'
PRO='GPT-6 Astra (ChatGPT Pro mode)'
GEM='Gemini 4 Neon (Google) at extra high effort'
OP='Claude Opus 5.5 (Anthropic) at effort max'
MODELS=(ONE,TWO,THREE,FOUR,PRO,GEM,OP)
AI=(f'The Open Logic Project contributors wrote the English text. {ONE} translated it into Classical Arabic and revised the wording. '
 f'{TWO} typeset and assembled the classical edition and worked on the EPUB conversion. {THREE} corrected the direction of Latin function names and Unicode mappings in the PDF. {FOUR} corrected the quantifier rules. '
 f'{PRO} translated the November English changes and proposed corrections, rebuilt the classical edition and prepared the layout migration and documentation. '
 f'{OP} integrated and checked the November work, addressed three earlier English errors, checked the classical EPUB and coordinated the later update. '
 f'{GEM} prepared the update to a699128f, right-to-left typesetting fixes and packaging tools. '
 f'{PRO} checked the current sources, repaired omissions and prepared this release. This independent AI translation has no claim of human or native-speaker review or endorsement by the Open Logic Project.')
AR=(f'ألّف المساهمون في مشروع المنطق المفتوح النص الإنجليزي، وترجمه إلى العربية التراثية ونقّح صياغته {ONE}. '
 f'وتولّى {TWO} تنضيد الطبعة التراثية وجمعها وشارك في تحويل الكتاب إلى EPUB. وصحّح {THREE} اتجاه أسماء الدوال اللاتينية وخرائط يونيكود في ملف PDF. وصحّح {FOUR} قواعد المكمّمات. '
 f'ونقل {PRO} تغييرات النص الإنجليزي في نوفمبر والتصحيحات المقترحة، وأعاد بناء الطبعة التراثية وأعدّ الانتقال إلى بنية الملفات الجديدة ووثّقها. '
 f'ودمج {OP} عمل نوفمبر وفحصه، وعالج ثلاثة أخطاء أقدم في النص الإنجليزي، وفحص كتاب EPUB التراثي ونسّق التحديث اللاحق. '
 f'وأعدّ {GEM} التحديث إلى a699128f وإصلاحات التنضيد من اليمين إلى اليسار وأدوات إعداد الحزمة. '
 f'وفحص {PRO} المصادر الحالية واستدرك مواضع السقط وأعدّ هذا الإصدار. هذه ترجمة مستقلة بالذكاء الاصطناعي، ولا ندّعي مراجعة بشرية أو مراجعة من ناطق بالعربية لغةً أمًّا أو اعتمادًا من مشروع المنطق المفتوح.')
def read(p):
 with p.open(encoding='utf-8-sig',newline='')as f:return list(csv.DictReader(f,delimiter='\t'))
def table(p,h,r):
 with p.open('w',newline='')as f:
  w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(h.split());w.writerows(r)
def sha(b):return hashlib.sha256(b).hexdigest()
N=len(read(WORK/'PROPOSED_CORRECTIONS_CARRIED.tsv'))
def number(n):return str(n).translate(str.maketrans('0123456789','٠١٢٣٤٥٦٧٨٩'))
CARRY_EN=f'This edition carries {N} proposed corrections to the English text that are still under upstream review and are listed in `PROPOSED_CORRECTIONS_CARRIED.tsv`.'
CARRY_AR=f'تحمل هذه الطبعة {number(N)} تصحيحًا مقترحًا للنص الإنجليزي لا يزال القائمون على الأصل يراجعونها، وقد أُدرجت في `PROPOSED_CORRECTIONS_CARRIED.tsv`.'
BRANCH_EN='The `ar-classical` branch holds the Classical Arabic edition. The Modern Standard Arabic edition is on `main` in the same repository.'
BRANCH_AR='يضمّ الفرع `ar-classical` الطبعة العربية التراثية. والطبعة العربية بالفصحى المعاصرة على الفرع `main` من المستودع نفسه.'
stale=re.compile(r'(?:effort\s+)?(?:(?:setting|level|label)\s+)?(?:was |is )?not (?:separately )?(?:exposed|disclosed)|effort setting was not|Astra Pro in ChatGPT|لم (?:يُعرض|تُعرض|يظهر).{0,38}الجهد|لا تعرض الجلسة مستوى جهد',re.I)
def guides(f,s):
 s=s.replace(SOURCE_TAG,TAG).replace('Clone upstream OpenLogic, then clone this repository','Clone upstream OpenLogic at `a699128f`, then clone the `ar-classical` branch of this repository')
 lines=s.splitlines()
 if f.startswith('README'):
  lines[1:1]=['',BRANCH_EN]if f=='README.en.md'else['',BRANCH_AR,BRANCH_EN]
 for i,l in enumerate(lines):
  if l.startswith('The original credits and licenses remain'):lines[i]=('' if f=='README.en.md' else AR+'\n\n')+AI
  elif f=='CONTRIBUTING.md' and l.startswith('هذه النسخة'):lines[i]=BRANCH_AR+' '+CARRY_AR
  elif 'تحمل هذه النسخة 603' in l:lines[i]=(BRANCH_AR+' '+CARRY_AR+'\n\n'+BRANCH_EN+' '+CARRY_EN)if f=='BUILD.md'else 'تضمّ الطبعة وحدات الكتاب الـ٧٢٢ وفق المراجعة `a699128f`. '+CARRY_AR
  elif 'This edition carries 603' in l:lines[i]=l.split('This edition carries')[0]+CARRY_EN
  elif 'System / TeX Live Latin fonts' in l:lines[i]=l+' Install `DejaVu Sans Mono` for Arabic typewriter text in `open-logic-classical-runtime.tex`.'
  elif l.startswith('استنسخ هذا المستودع'):lines[i]=l.replace('استنسخ هذا المستودع','استنسخ الفرع `ar-classical` من هذا المستودع')
  elif l.startswith('## Current release:')or l.startswith('## الإصدار الحالي'):lines[i]=l.replace(': [',' · [')
 s='\n'.join(lines)+'\n'
 assert s.count(AI)==s.count(CARRY_EN)==1 and s.count(AR)==s.count(CARRY_AR)==int(f!='README.en.md') and SOURCE_TAG not in s
 return s
reasons={'README.md':'Identify both branches in the opening lines. Update the reader tag, bilingual carried count and historical division of translation and typesetting work.',
 'README.en.md':'Name the main branch for Modern Standard Arabic and specify the Classical branch when cloning. Refresh its attribution, count and tag.',
 'BUILD.md':'Add the required DejaVu Sans Mono family and identify the layout, revised source and packaging contributors in both languages.',
 'CONTRIBUTING.md':'Point contributors to ar-classical and the English revision and use the translator attribution of the December classical release.'}
def change(f,s):
 if f in reasons:return guides(f,s)
 s=re.sub(r'GPT-6 Astra(?: Pro)? \(OpenAI\); ChatGPT Pro mode; effort not separately exposed',PRO,s)
 s=s.replace('GPT-6 Astra Pro (OpenAI)، ChatGPT Pro mode',PRO).replace('AI_MODEL = "GPT-6 Astra Pro (OpenAI)"','AI_MODEL = "GPT-6 Astra"').replace('AI_EFFORT = "not separately exposed"','AI_EFFORT = "ChatGPT Pro mode"')
 return s
def main():
 OUT.mkdir(parents=True,exist_ok=True)
 rows=[];ar=[];hits=[];edited=[];mentions=[];engine=[]
 assert N==1391
 for p in sorted(WORK.rglob('*')):
  if not p.is_file()or set(p.parts)&{'.git','__pycache__'}:continue
  f=p.relative_to(WORK).as_posix()
  b=p.read_bytes()
  if b'\x00'in b:continue
  if f.startswith('edition/')or f in ['README_MIGRATION.json','source/locale/ar-classical/PROVENANCE_20261130.txt']:
   ar.append((f,sha(b),len(stale.findall(b.decode('utf-8','replace')))))
   continue
  old=(BASE/f).read_bytes()if (BASE/f).exists() else b''
  t=old.decode('utf-8','replace')
  orig=len(stale.findall(t))
  if f in reasons or orig:
   s=change(f,t.replace('\r\n','\n'))
   new=(s.replace('\n','\r\n')if b'\r\n'in old else s).encode()
   assert new!=old and b.replace(b'1390 proposed',b'1391 proposed').replace((number(1390)+' تصحيح').encode(),(number(1391)+' تصحيح').encode()) in (old,new),f
   if f.endswith('.py'):ast.parse(s)
   if f.endswith(('.tex','.lua')):
    def effective(x):return b'\n'.join(line if not line.startswith((b'% AI-produced:',b'-- AI-produced:'))else b'' for line in x.splitlines())
    assert effective(old)==effective(new)
    engine.append([f,sha(old),sha(new),sha(effective(new)),len(new.splitlines())])
   if new!=b:
    assert '--verify'not in sys.argv
    p.write_bytes(new)
   b=new
   edited.append([f,sha(old),sha(b),reasons.get(f,'Use the documented Pro mode in the '+Path(f).stem+' disclosure at '+', '.join(str(i)for i,z in enumerate(t.splitlines(),1)if stale.search(z))+'.')])
  text=b.decode('utf8','replace')
  post=len(stale.findall(text))
  if post:hits.append(f)
  rows.append([f,sha(b),orig,post])
  if f in reasons or f=='README_BUILD_AR.md':
   for i,l in enumerate(text.splitlines(),1):
    for item in MODELS:
     mentions.extend((f,i,item)for n in range(l.count(item)));l=l.replace(item,'')
    assert not re.search(r'GPT-\d|Gemini [34]|Claude Opus',l),(f,i)
 assert not hits,hits
 table(D/'CREDIT_EDITS.tsv','file before_sha256 after_sha256 reason',edited)
 table(OUT/'CURRENT_SWEEP.tsv','file scanned_sha256 prior_in041_hits final_in041_hits',rows)
 table(OUT/'ARCHIVAL_SWEEP.tsv','archival_record scanned_sha256 historical_lines',ar)
 table(OUT/'SETTINGS.tsv','file line normalized_setting',mentions)
 table(OUT/'COMMENT_ONLY.tsv','file original_sha256 current_sha256 non_disclosure_digest lines',engine)
 hist=Path('src/editions/ar/RELEASES.json')
 r=[x for x in json.loads(hist.read_text())if 'classical' in x['tag']]
 assert len(r)>=3
 table(OUT/'RELEASE_SOURCES.tsv','release date notes_sha256 assets',[[x['tag'],x['published'],sha(x['notes'].encode()),len(x['assets'])] for x in r])
 a=next(x['notes']for x in r if x['tag'].endswith('epubs-classical-20261201'))
 assert all(s in a for s in ['GPT-5.6 Sol','GPT-6 Sol','GPT-6 Astra','GPT-6.1 Sol','Claude Opus 5.5','الترجمة والصياغة'])
 files=[hist,Path('src/editions/ar-classical/MESSAGES_SINCE_20261125.txt'),BASE/'edition/previous-drivers/open-logic-complete-ar-classical-eastern-rtl.tex',BASE/'source/locale/ar-classical/PROVENANCE_20261130.txt',BASE/'README.en.md',Path('src/ar-classical/package_ar_classical_release.py')]+[Path('src/messages_to_gemini/GEMINI_OLP_in_'+n+'.md')for n in ['041','043','044']]
 table(OUT/'SOURCES.tsv','input sha256',[(str(p),sha(p.read_bytes()))for p in files])
 table(OUT/'ROLES.tsv','model_and_setting work evidence',zip(MODELS,['Translation and inherited wording','Classical typesetting and assembly, EPUB conversion','Direction of function names and Unicode mapping','Quantifier-rule corrections','November sync, classical rebuild, migration and this run','Initial a699128f revision and LuaLaTeX packaging','Integration, earlier errata, EPUB checks and coordination'],['Classical driver line 61 and the 26 September and 1 December releases','26 September and 1 December classical releases','28 September PDF and 1 December credits','1 December quantifier entry','Classical provenance, f2171d2c, d2421c37 and current run instructions','d2421c37 lines 22–23 and the incoming release script','Classical provenance, 1 December release and d2421c37 lines 23–24']))
 result=dict(current_text_files=len(rows),current_files_with_stale_mode_before=sum(bool(r[-2]) for r in rows),current_files_changed_for_in041_section_2=sum(bool(r[-2])and not r[-1] for r in rows),residual_hits=sum(r[-1]for r in rows),archival_lines_in_separate_records=sum(r[-1]for r in ar),current_documents_updated=len(edited),model_mentions_in_guides=len(mentions),comment_only_files=len(engine),reader_text_edits=0)
 print(result);(OUT/'SUMMARY.json').write_text(json.dumps(result,indent=2)+'\n')
if __name__=='__main__':main()
