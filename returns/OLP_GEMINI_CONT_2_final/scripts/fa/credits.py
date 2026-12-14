# SPDX-License-Identifier: MIT
"""Persian credit history, current guides and in_041 sweep. Only the five live guide files are changed."""
from pathlib import Path
import csv,hashlib,re,json,sys,datetime
BASE=Path("trees/fa")
WORK=Path("work/locale/fa")
D=Path("run/records/fa")
OUT=D/"attribution"
HIST=Path("src/editions/fa")
SOURCE_TAG="fa-ir-olp-0722-a699128f-20261211"
TAG=SOURCE_TAG[:-8]+"20261213"
REPO="https://github.com/KokunoYumeto/OpenLogic-fa-ir"
ONE="GPT-5.6 Sol in OpenAI Codex at reasoning effort ultra"
TWO="GPT-6 Astra in OpenAI Codex at reasoning effort ultra"
THREE="GPT-6 Sol in OpenAI Codex at reasoning effort ultra"
PRO="GPT-6 Astra (ChatGPT Pro mode)"
PRO_RECORD="GPT-6 Astra (OpenAI), ChatGPT Pro mode"
GEM="Gemini 4 Neon (Google) at extra high effort"
OP="Claude Opus 5.5 (Anthropic) at effort max"
AI=(
 f"The Open Logic Project contributors wrote the English text. {ONE} and {TWO} translated, corrected and typeset the earlier Persian readers. "
 f"{THREE} localized the release notes and worked on later revisions and reflowable editions. "
 f"{OP} applied the October spelling changes and built, checked and released the November revision. "
 f"{PRO} revised the 722 units against the November English text and prepared the layout migration and its documentation. "
 f"{GEM} prepared the update to a699128f, LuaLaTeX adjustments for right-to-left text and packaging tools. "
 f"{PRO} checked the changes and the proposed corrections against the English sources and prepared this release. "
 "This independent AI translation has no claim of human or native-speaker review or endorsement by the Open Logic Project."
)
FA=(
 f"متن انگلیسی را همکاران پروژه‌ی منطق باز نوشته‌اند. {ONE} و {TWO} نسخه‌های پیشین فارسی را ترجمه، تصحیح و حروف‌چینی کردند. "
 f"{THREE} یادداشت‌های انتشار را به فارسی برگرداند و در بازبینی‌های بعدی و آماده‌سازی نسخه‌های بازچینش‌پذیر مشارکت کرد. "
 f"{OP} تغییرهای املایی اکتبر را اعمال کرد و ویرایش نوامبر را ساخت، وارسی و منتشر کرد. "
 f"{PRO} هر ۷۲۲ واحد را با متن انگلیسی نوامبر سنجید و بازبینی کرد و انتقال به ساختار جدید و مستندات آن را آماده کرد. "
 f"{GEM} به‌روزرسانی بر پایه‌ی a699128f، تنظیمات حروف‌چینی راست‌به‌چپ با LuaLaTeX و ابزارهای بسته‌بندی را آماده کرد. "
 f"{PRO} تغییرها و اصلاح‌های پیشنهادی را با منابع انگلیسی سنجید و این انتشار را آماده کرد. "
 "این ترجمه‌ی مستقل با هوش مصنوعی انجام شده است. ادعای بازبینی انسانی، بازبینی گویشور بومی یا تأیید پروژه‌ی منطق باز نداریم."
)
def read(p):
 with p.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
N=len(read(WORK/'PROPOSED_CORRECTIONS_CARRIED.tsv'))
number=str(N).translate(str.maketrans('0123456789','۰۱۲۳۴۵۶۷۸۹'))
CARRY_EN=f"This edition carries {N} proposed corrections to the English text that are still under upstream review and are listed in \x60PROPOSED_CORRECTIONS_CARRIED.tsv\x60."
CARRY_FA=f"این ویرایش {number} اصلاح پیشنهادی متن انگلیسی را در بر دارد که هنوز در دست بررسی نگهدارندگان متن اصلی‌اند و در پرونده‌ی \x60PROPOSED_CORRECTIONS_CARRIED.tsv\x60 فهرست شده‌اند."
REASONS={
 "README.md":"Introduce the Iranian Persian edition and its retained proposals in both languages, credit the translators and later revisers separately, and identify the release assets by the Persian tag. Name the bundled Scheherazade files and the active Latin families.",
 "README.en.md":"Describe the English revision, rebuild commands and dated Persian records, distinguishing the current PDF from the earlier web and reflowable readers. Identify the named LuaLaTeX font families in the English installation steps.",
 "CONTRIBUTING.md":"Supply the project revision and LuaLaTeX prerequisites to contributors and give the same bilingual attribution as the Persian reader guide. Match the system font requirements to both active selectors.",
 "EDITIONS.tsv":"Keep each older download with its own saved release tag, separate hosted HTML pages and connect the current reader and source archive to the new tag.",
 "CITATION.cff":"Keep the Open Logic Project as author, identify the current Persian edition and omit the previous October publication date and superseded page count."
}
def sha(b):return hashlib.sha256(b).hexdigest()
def table(p,fields,rows):
 with p.open('w',encoding='utf-8',newline='')as f:
  w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(fields.split());w.writerows(rows)
def guide(name):
 source=(BASE/name).read_text()
 intro=name!='README.en.md'
 s=[]
 if name=='CONTRIBUTING.md':s.append('# مشارکت در ویرایش فارسی / Contributing to the Persian edition')
 for line in source.splitlines():
  if line=='# Open Logic — فارسی':line='# متن منطق باز به فارسی ایران'
  elif line=='## ساخت و اصلاح':
   line='ویرایش فارسی ایران هر ۷۲۲ واحد متن انگلیسی پروژه‌ی منطق باز در بازنگری \x60a699128f\x60 را در بر دارد. '+CARRY_FA+'\n\n'+FA+'\n\n'+line
  elif line.startswith('این ویرایش فارسی با هوش مصنوعی'):continue
  elif line.startswith('این مخزن را در locale/fa'):
   line='نسخه‌ی \x60a699128f\x60 مخزن اصلی OpenLogic را بگیرید و این مخزن را در \x60OpenLogic/locale/fa\x60 قرار دهید. دو فرمان نخست را در همین پوشه اجرا کنید تا متن کامل و نسخه‌ی اشکال‌زدایی ساخته شوند. فرمان‌های بعدی فصل مجموعه‌ها و بخش نخست آن را جداگانه می‌سازند. برای اصلاح متن، پرونده‌ی مربوط را در \x60content/\x60 تغییر دهید و درخواست ادغام بفرستید. برای پیشنهاد معادل تازه، پس از بررسی \x60TERMS.tsv\x60، اصطلاح و معادل پیشنهادی را در یک مسئله بنویسید.'
  elif line=='# Open Logic — Persian':
   line=('## 'if intro else '# ')+'Open Logic Text in Iranian Persian\n\nAll 722 units correspond to the English text at \x60a699128f\x60. '+CARRY_EN
  elif line.startswith('Clone upstream OpenLogic,'):
   line='Check out OpenLogic at \x60a699128f\x60. Place this repository in \x60OpenLogic/locale/fa\x60 and start in that directory. Use TeX Live with LuaLaTeX, latexmk and BibTeX, keep the bundled Scheherazade files in \x60fonts/\x60 and make Latin Modern, including Latin Modern Mono, and the TeX Gyre Pagella and Heros families available to LuaLaTeX. The first two commands build the reader and diagnostic PDF. The last two build a chapter and a section independently.'
  elif line.startswith('Send a pull request changing'):line=line.partition(' This release is synchronized')[0]
  elif line.startswith('The original credits and licenses'):line=AI
  elif line.startswith('The supplied release instructions'):line='The [Persian release record](edition/README.original.md) describes the earlier translation and revision history.'
  elif line.startswith('- [README.md]'):continue
  elif line.startswith('The commands above use'):line='Use the commands above for this directory layout. The earlier instructions refer to previous versions.'
  elif 'Exact migration record' in line:line=line.replace('Exact migration record','Historical migration record')
  elif line.startswith('[Published editions]'):line='[Persian publication files](EDITIONS.tsv)'
  elif line.startswith('[Earlier migrated README'):line='[Earlier Persian guide](edition/README.before-instruction-migration.md) · [Earlier English guide](edition/README.en.before-instruction-migration.md)'
  elif line.startswith('New documentation:'):line='The new documentation is licensed under CC BY 4.0.'
  elif line.startswith('The source filenames stay'):line='The complete and diagnostic builds use the suffix \x60-fa\x60. The diagnostic PDF is for local checks.'
  elif line.startswith('## ')and SOURCE_TAG in line:line=('## پرونده‌های انتشار / Release files'if intro else '## Release files')+'\n\n\x60'+TAG+'\x60'
  s.append(line)
 text=re.sub('\n{3,}','\n\n','\n'.join(s)).strip()+'\n'
 assert text.count(AI)==1 and text.count(FA)==int(intro)and text.count(CARRY_EN)==1 and text.count(CARRY_FA)==int(intro)
 assert not any(x in text for x in ('434','BUILD.md',SOURCE_TAG))
 return text.encode()
def current():
 edits={f:guide(f)for f in REASONS if f.endswith('.md')}
 yr=json.loads((HIST/'RELEASES.json').read_text())
 ids={r['tag']:{x['name']for x in r['assets']}for r in yr}
 lines=['langid\tname\tlanguage_tag\trepository\trelease_tag\tformat\tfile\tasset_link']
 for row in read(BASE/'EDITIONS.tsv'):
  lang,name,tag,repo,latest,kind,file,link=row.values()
  assert (lang,tag,repo,latest)==('fa','fa-IR',REPO,SOURCE_TAG)
  link=link.replace(SOURCE_TAG,TAG)
  rel=''
  if '/releases/download/'in link:
   rel=link.split('/')[-2]
   assert link==REPO+'/releases/download/'+rel+'/'+file
   assert (rel==TAG and kind in ('PDF','ZIP'))or file in ids[rel]
  else:
   assert kind=='HTML' and link.startswith('https://kokunoyumeto.github.io/OpenLogic-translations/readers/fa-ir-')
   name+=' — '+link.split('/')[-2]
  lines.append('\t'.join([lang,name,tag,repo,rel,kind,file,link]))
 assert len(lines)==27
 edits['EDITIONS.tsv']=('\n'.join(lines)+'\n').encode()
 lines=[]
 for line in (BASE/'CITATION.cff').read_text().splitlines():
  key=line.split(':')[0]
  if key in ('date-released','url'):continue
  if key=='title':line='title: "متن منطق باز به فارسی ایران / Open Logic Text in Iranian Persian"'
  if key=='version':line='version: "'+TAG+'"'
  if key=='abstract':
   lines+=['abstract: >-','  ویرایش مستقل فارسی ایران شامل همه‌ی ۷۲۲ واحد متن انگلیسی پروژه‌ی منطق باز در بازنگری a699128f است.',
           '  This independent Iranian Persian edition covers all 722 units of the Open Logic Project text at revision a699128f.']
   break
  lines.append(line)
 edits['CITATION.cff']=('\n'.join(lines)+'\n').encode()
 return edits
def evidence():
 records=json.loads((HIST/'RELEASES.json').read_text())
 assert len(records)==19
 rows=[];hits=[]
 model=re.compile(r'GPT-|Claude (?:Opus|Fable)|Gemini [34]')
 for r in records:
  found=0
  for j,s in enumerate(r['notes'].splitlines(),1):
   if not model.search(s):continue
   found+=1
   if not re.search('ultra|Pro mode|max|high effort',s,re.I):hits.append(('fa',r['tag']+' notes '+str(j),s))
  rows.append((r['tag'],str(r['published'])[:10],sha(r['notes'].encode()),len(r['assets']),found))
 table(OUT/'RELEASE_SOURCES.tsv','release date notes_sha256 assets model_lines',rows)
 assert not hits,hits
 first=next(r for r in records if r['tag'].endswith('reflowable-r1-20260919'))['notes'].splitlines()[18]
 later=next(r for r in records if r['tag'].endswith('complete-r11-20261001'))['notes'].splitlines()[187]
 assert 'GPT-5.6 Sol و GPT-6 Astra' in first and 'یادداشت' in first and 'GPT-6 Sol' in first
 assert all(k in later for k in ['GPT-5.6 Sol','GPT-6 Astra','GPT-6 Sol','Ultra'])
 assert 'ChatGPT' in records[0]['notes'] and 'effort max' in records[0]['notes']
 roles=[
 (ONE,'Earlier Persian translation, corrections and typesetting. Later R11 revision and checks.','Reflowable R1 release notes line 19, R11 release notes line 188 and edition/README.original.md line 9.'),
 (TWO,'Earlier Persian translation, corrections and typesetting. Further chapter reviews and reflowable work.','Reflowable R1 release notes line 19, R11 release notes lines 39–186 and edition/README.original.md line 11.'),
 (THREE,'Persian release-note localization and later revision, conversion and packaging.','Reflowable R1 release notes line 19, complete R8 to R10 release notes and R11 release notes line 188.'),
 (OP,'Applied the October orthographic changes. Built, checked and released the November revision.','edition/README.original.md lines 13 and 15, revised-20261128 notes line 3.'),
 (PRO_RECORD,'Revised all units against the November text. Worked on layout migration and documentation.','Revised-20261128 release notes line 3, README_MIGRATION.json line 4 and the saved Persian commit message at 345caf02a7da, line 18 of the message collection.'),
 (GEM,'Prepared the update to a699128f, typesetting adjustments and packaging tools.','Incoming README.en.md and release script package_fa_release.py lines 65–75 for this repository.'),
 (PRO_RECORD,'Checked this edition’s changes and proposed corrections and prepared the new package.','CREDIT_EDITS.tsv, proposals/CARRIED_EDITS.tsv and proposals/ERRATA_REVIEW.tsv.')]
 table(OUT/'ROLES.tsv','setting work evidence',roles)
 origin=[]
 for f in [HIST/'RELEASES.json',HIST/'MESSAGES_SINCE_20261125.txt',Path('src/fa/package_fa_release.py'),BASE/'README.en.md',BASE/'README_MIGRATION.json',BASE/'edition/README.original.md',Path('src/messages_to_gemini/GEMINI_OLP_in_041.md'),Path('src/messages_to_gemini/GEMINI_OLP_in_044.md')]:
  origin.append((f.as_posix(),sha(f.read_bytes())))
 table(OUT/'SOURCES.tsv','input sha256',origin)
 shared=Path('run/MODEL_MENTIONS.tsv')
 assert shared.read_text().splitlines()[0]=='edition\tfile\ttext'
 assert not [r for r in read(shared)if r['edition']=='fa']
 return len(origin)
stale=re.compile(r'effort\s+(?:(?:setting|level|label)\s+)?(?:was\s+|is\s+)?(?:not\s+(?:exposed|shown|recorded|disclosed|available)|unavailable|undisclosed)|Astra Pro in ChatGPT|(?:does not|did not) (?:expose|show) (?:an? |the )?effort (?:label|setting|level)|(?:سطح|میزان|درجه|تنظیم)\s+تلاش.{0,43}(?:نمی[‌ ]?(?:شود|دهد|گردد)|نشد|نیست|نامعلوم|نامشخص|نشده)',re.I)
def sweep(edits):
 active=[];archive=[];stashed=[];mentions=[]
 for p in sorted(WORK.rglob('*')):
  if not p.is_file()or set(p.parts)&{'.git','__pycache__'}:continue
  if p.suffix.lower()in {'.zip','.pdf','.epub','.gz','.tar','.png','.jpg','.ttf','.otf','.woff','.woff2'}:continue
  f=p.relative_to(WORK).as_posix()
  b=p.read_bytes()
  if b'\x00' in b:continue
  def old(s):return [(i,sha(x.encode()))for i,x in enumerate(s.splitlines(),1)if stale.search(x)]
  text=b.decode('utf-8-sig','replace')
  hits=old(text)
  if f.startswith(('edition/','evidence/','build/orthography-20261029/'))or f=='README_MIGRATION.json':
   archive.append((f,sha(b),len(hits)))
   stashed.extend((f,i,h)for i,h in hits)
   continue
  before=(BASE/f).read_bytes()if (BASE/f).is_file()else b''
  active.append((f,sha(b),len(old(before.decode('utf-8-sig','replace'))),len(hits)))
  for i,s in enumerate(text.splitlines(),1):
   if not re.search('GPT-|Claude (?:Opus|Fable)|Gemini [34]',s):continue
   for credit in (ONE,TWO,THREE,GEM,PRO,OP):
    for _ in range(s.count(credit)):mentions.append((f,i,PRO_RECORD if credit==PRO else credit))
    s=s.replace(credit,'')
   assert not re.search('GPT-|Claude (?:Opus|Fable)|Gemini [34]',s),(f,i)
 assert all(not row[-1]for row in active),[x for x in active if x[-1]]
 assert len(mentions)==35 and len({x[0]for x in mentions})==3
 table(OUT/'CURRENT_SWEEP.tsv','file scanned_sha256 prior_in041_hits final_in041_hits',active)
 table(OUT/'ARCHIVAL_SWEEP.tsv','archival_record scanned_sha256 historical_lines',archive)
 table(OUT/'EARLIER_HITS.tsv','archival_record line final_line_sha256',stashed)
 table(OUT/'SETTINGS.tsv','file line normalized_setting',mentions)
 return dict(current_text_files=len(active),current_files_with_stale_mode_before=sum(x[-2]>0 for x in active),current_files_changed_for_in041_section_2=sum(x[-2]>0 and x[-1]==0 for x in active),residual_hits=sum(x[-1]for x in active),archival_lines_in_separate_records=len(stashed),archival_files_with_hits=len({x[0]for x in stashed}),checked_current_document_occurrences=len(mentions),current_credit_documents_reconciled=len({x[0]for x in mentions}))
def main():
 OUT.mkdir(parents=True,exist_ok=True)
 changes=[];edits=current()
 for f,b in edits.items():
  p=WORK/f;start=(BASE/f).read_bytes()
  if p.read_bytes()!=b:
   assert '--verify'not in sys.argv and (p.read_bytes()==start or '--refresh' in sys.argv),f
   p.write_bytes(b)
  changes.append((f,sha(start),sha(b),REASONS[f]))
 count=evidence()
 result=sweep(edits)
 table(D/'CREDIT_EDITS.tsv','path sha256_before sha256_after reason',changes)
 table(OUT/'DOCUMENTS.tsv','file input_sha256 final_sha256',[x[:3] for x in changes])
 originals=[]
 for p in (BASE/'edition').glob('README*.md'):
  path=p.relative_to(BASE)
  originals.append((str(path),sha(p.read_bytes()),sha((WORK/path).read_bytes())))
 table(OUT/'SAVED_GUIDES.tsv','path incoming_sha256 current_sha256',sorted(originals))
 result.update(preliminary='--preliminary'in sys.argv,current_documents_updated=len(edits),earlier_READMEs_identical=sum(x[1]==x[2]for x in originals),provenance_records_checked=count,unresolved_credit_settings=0,reader_inputs_edited=0,scope='Live guides and all current repository text. Dated evidence, old drivers, orthography records and the saved migration record are reported separately.',translation_decision='The initial reflowable release assigns translation and typesetting to two Codex runs and note localization to the third. Later releases credit joint work on the Persian edition. The original README also identifies the October orthography and the two separate November tasks.')
 (OUT/'SUMMARY.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
 print(json.dumps(result,ensure_ascii=False))
if __name__=='__main__':main()
