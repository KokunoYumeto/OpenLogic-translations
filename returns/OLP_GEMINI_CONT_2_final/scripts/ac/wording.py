# SPDX-License-Identifier: MIT
"""Classical branch publication wording. The local tree identifier is not a public commit."""
from credits import *
SOURCE=Path('src/ar-classical/package_ar_classical_release.py')
keys={x.targets[0].id:ast.literal_eval(x.value) for x in ast.parse(SOURCE.read_text()).body if isinstance(x,ast.Assign)and getattr(x.targets[0],'id','')in ['FORBIDDEN','PDF_NAME','ZIP_NAME','SUMS_NAME','LAYOUT_ID']}
FORBIDDEN,PDF,ZIP,SUMS,LAYOUT=(keys[k]for k in ['FORBIDDEN','PDF_NAME','ZIP_NAME','SUMS_NAME','LAYOUT_ID'])
REGISTER='PROPOSED_CORRECTIONS_CARRIED.tsv'
PREVIOUS=REPO+'/releases/tag/ar-openlogic-epubs-classical-20261201'
def in031_sentences(n):
 assert n==N and N>0
 return CARRY_AR,CARRY_EN
def commit_message(pdf_info,n_carried,n_files):
 assert n_carried==N and n_files==len({x['file_and_line'].rsplit(':',1)[0]for x in read(WORK/REGISTER)})
 return f"""Align Classical Arabic with Open Logic a699128f on ar-classical

Restore the omitted proof cases, align formulas and references across
722 units, and record {N} proposed English corrections in {n_files} files.
Retain their evidence in {REGISTER}.
Update the LuaLaTeX typesetting support and verify the complete
{pdf_info['pages']}-page reader, the diagnostic book and standalone examples.

{BRANCH_EN}
{TAG}

{AI}
"""
def release_notes(pdf_info,zipinfo,commit,n_carried,extra=None,debug=None):
 ar,en=in031_sentences(n_carried);pages=pdf_info['pages']
 assert pages>0 and not pdf_info.get('placeholder')
 return f"""# المنطق المفتوح بالعربية التراثية / Open Logic in Classical Arabic

`{TAG}`

{BRANCH_AR} تضمّ هذه الطبعة وحدات النص الإنجليزي الـ٧٢٢ وفق المراجعة `a699128f`. ويقع الكتاب الكامل في {number(pages)} صفحة، وتُقرأ صيغه الرياضية من اليمين إلى اليسار. {ar}

{BRANCH_EN} This edition includes all 722 units of the English text at `a699128f`. The {pages}-page reader uses right-to-left mathematical notation. {en}

## ملفات الإصدار / Release files

| الملف / File | المحتوى / Contents | بايت / Bytes | SHA-256 |
| --- | --- | ---: | --- |
| `{PDF}` | القارئ الكامل / Complete reader | {pdf_info['bytes']} | `{pdf_info['sha256']}` |
| `{ZIP}` | المصادر القابلة للتحرير / Editable repository | {zipinfo['bytes']} | `{zipinfo['sha256']}` |

تحقّق من الملفين باستعمال `{SUMS}`. ولإعادة بناء الكتاب ضع الملفات في `OpenLogic/locale/ar-classical` واتبع إرشادات `BUILD.md`. ولا تزال نسخة EPUB التراثية متاحة في [الإصدار السابق]({PREVIOUS}).

Check both downloads against `{SUMS}`. To rebuild the reader, place the source files under `OpenLogic/locale/ar-classical` and follow `BUILD.md`. The [previous release]({PREVIOUS}) retains the Classical Arabic EPUB.

## المراجعة / Changes and checks

أعدنا حالتي برهان مسألة التوقف وشكلي البرهان في مثال تبديل موضع حذف الشرط، واستدركنا مواضع السقط في الصيغ والإحالات. وفحصنا صفحات الكتاب الكامل وترتيب الاستدلالات وعلامات انتهاء البراهين. واستعملنا نسخة التنقيح وملفّي المجموعات والأساسيات لاختبار البناء.

We restored the two cases in the halting argument and the pair of proof trees showing the permutation of implication elimination. We checked formulas and references against the English, inspected every complete-reader page and checked the positions of proof endings and the order of inferences. The diagnostic reader and the sets and basics examples serve as additional build checks.

## الاعتمادات والرخص / Credits and licences

{AR}

{AI}

نصّ الكتاب برخصة CC BY 4.0. وتبقى للخطوط والأشكال والمكوّنات الأخرى رخصها المبيّنة في المصادر. The book is licensed under CC BY 4.0. The source notices govern fonts, illustrations and other components.
"""
def wording_audit(blobs,required_in=None):
 required={
 'RELEASE_NOTES.md':[AI,AR,CARRY_EN,CARRY_AR,BRANCH_EN,BRANCH_AR,TAG,PDF,ZIP,SUMS,PREVIOUS,'OpenLogic/locale/ar-classical','CC BY 4.0'],
 'COMMIT_MESSAGE.txt':[AI,TAG,str(N),REGISTER,'722 units',BRANCH_EN],
 'README.md':[AI,AR,CARRY_AR,CARRY_EN,BRANCH_AR,BRANCH_EN,TAG,PDF,ZIP,SUMS],
 'README.en.md':[AI,CARRY_EN,TAG,BRANCH_EN,PDF,ZIP,SUMS],
 'CONTRIBUTING.md':[AI,AR,CARRY_AR,CARRY_EN,'latexmk open-logic-complete'],
 'BUILD.md':[AI,AR,CARRY_AR,CARRY_EN,'DejaVu Sans Mono'],
 SUMS:[PDF,ZIP]}
 hits=[];texts={};settings={}
 for name,raw in blobs.items():
  s=raw
  if name.startswith('hub '):
   obj=json.loads(raw);s=json.dumps(obj,ensure_ascii=False)
   if obj.get('edition',obj).get('id')!='openlogic-ar':hits.append((name,'wrong hub edition'))
   required[name]=[TAG,PDF,ZIP,LAYOUT,'ar-classical','main',ONE,PRO,GEM]
  texts[name]=s
  for i,pat in enumerate(FORBIDDEN,1):
   if re.search(pat,s,re.I):hits.append((name,'legacy wording '+str(i)))
  if stale.search(s)or SOURCE_TAG in s or re.search(r'(?i)co-authored-by|placeholder|synthetic commit|dry.run|dummy commit|local[- ]stage|@[-.a-z0-9]+\.[a-z]{2,}',s):hits.append((name,'superseded disclosure, old tag, trailer or staging language'))
  forms=MODELS+('GPT-6 Astra (OpenAI) at reasoning effort ultra',) if name.startswith('hub ') else MODELS
  settings[name]=sum(s.count(x)for x in forms)
  for item in forms:s=s.replace(item,'')
  if re.search('GPT-[0-9]|Gemini [34]|Claude Opus',s):hits.append((name,'unverified model name or setting'))
 for k,ls in required.items():
  if k not in texts:hits.append((k,'absent'));continue
  for i,item in enumerate(ls,1):
   if item not in texts[k]:hits.append((k,'missing phrase '+str(i)))
 for k in ('README.md','README.en.md'):
  if BRANCH_EN not in '\n'.join(texts[k].splitlines()[:5]):hits.append((k,'branches absent from opening'))
 if len([k for k in texts if k.startswith('hub ')])!=2:hits.append(('hub','expected maintained card and projected entry'))
 sums=texts[SUMS].splitlines()
 for i,k in enumerate([PDF,ZIP]):
  if len(sums)!=2 or not re.fullmatch('[0-9a-f]{64}  '+re.escape(k),sums[i])or sums[i][:64]not in texts['RELEASE_NOTES.md']:hits.append((SUMS,k+' integrity line'))
 for v in [CARRY_AR,CARRY_EN]:
  if texts['RELEASE_NOTES.md'].count(v)!=1:hits.append(('RELEASE_NOTES.md','ambiguous proposal count'))
 print('Classical Arabic wording',len(blobs),'records',len(hits),'issues',hits)
 return dict(texts=sorted(blobs),hits=hits,**{'pass':not hits},requirement_counts={k:len(v)for k,v in required.items()},legacy_patterns_checked=len(FORBIDDEN),model_mentions_by_text=settings)
