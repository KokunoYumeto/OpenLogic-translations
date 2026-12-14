# SPDX-License-Identifier: MIT
"""Check Classical Arabic credit phrases after staging. The shared ledger is touched only by explicit --append and only for new unresolved mentions."""
from pathlib import Path
from collections import Counter
from io import StringIO
import argparse,csv,json,re,subprocess,tempfile,zipfile
import credits as c
import hub_ac as h

STAGE=Path('run/releases/ar-classical')
LEDGER=Path('run/MODEL_MENTIONS.tsv')
EDITION='ar-classical'
PRO_RECORD='GPT-6 Astra (OpenAI), ChatGPT Pro mode'
OLD_GUIDE='GPT-6 Astra (OpenAI) at reasoning effort ultra'
FIND=re.compile(r'\b(?:GPT-\d|Gemini\s+\d|Claude\s+(?:Opus|Fable))',re.I)
HEAD='edition\tfile\ttext'
GUIDES=tuple(sorted((*c.reasons,'README_BUILD_AR.md')))
HISTORICAL=[
 (re.compile(r'GPT-5\.6 Sol(?:، (?:بمستوى\s+)?جهد Ultra|, Ultra effort)'),c.ONE),
 (re.compile(r'GPT-6 Sol، (?:بمستوى\s+)?جهد Ultra'),c.TWO),
 (re.compile(r'GPT-6 Astra، (?:بمستوى\s+)?جهد Ultra'),c.THREE),
 (re.compile(r'GPT-6\.1 Sol، (?:بمستوى\s+)?جهد Ultra'),c.FOUR),
 (re.compile(r'GPT-6(?:\.0)? Astra(?: Pro)? \(OpenAI\)(?:، وضع ChatGPT Pro|, ChatGPT Pro mode)'),PRO_RECORD),
 (re.compile(r'Claude Opus 5\.5 \(Anthropic\)(?:، جهد max|, effort max)'),c.OP)]
def tab(header,rows):
 buf=StringIO(newline='')
 writer=csv.writer(buf,delimiter='\t',lineterminator='\n')
 writer.writerow(header.split())
 writer.writerows(rows)
 return buf.getvalue().encode()
def current_blobs(stage,*,test=False):
 """Replay the legacy patch against the provided card and locate the exact generated Arabic entry."""
 blobs=[]
 for name in GUIDES:
  blobs.append(('guide',name,(c.WORK/name).read_bytes()))
 if not test:
  with zipfile.ZipFile(stage/'assets'/h.ZIP)as z:
   for _,name,raw in blobs:assert z.read(f'OpenLogic-ar-classical-{c.TAG}/'+name)==raw,(name,'source ZIP mismatch')
 for name in ('COMMIT_MESSAGE.txt','RELEASE_NOTES.md'):
  blobs.append(('release',name,(stage/name).read_bytes()))
 hub=stage/'hub'
 meta=h.read(hub/'VALIDATION.json')
 assert meta['pass'] and meta['branch_order']['pass_both_orders'] and meta['final_inputs'] is (not test)
 patch=(hub/'HUB.patch').read_bytes()
 assert c.sha(patch)==meta['patch_sha256'] and c.sha((h.HUB/h.LEGACY).read_bytes())==meta['card_before_sha256']
 with tempfile.TemporaryDirectory(dir='runtime',prefix='ac-credits-')as tmp:
  p=Path(tmp)/h.LEGACY;p.parent.mkdir(parents=True)
  p.write_bytes((h.HUB/h.LEGACY).read_bytes())
  subprocess.run(['git','apply','-'],input=patch,cwd=tmp,check=True)
  card=p.read_bytes()
 assert c.sha(card)==meta['card_after_sha256']
 blobs.append(('legacy',h.LEGACY,card))
 path=hub/'check-only'/h.CAT
 item,=[x for x in meta['offline_projection']['generated_check_only']if x['path']==h.CAT]
 assert c.sha(path.read_bytes())==item['sha256']
 data=path.read_text()
 # Keep the original line numbers of the selected entry in editions.json.
 decoder=json.JSONDecoder()
 offset=data.index('[',data.index('"editions"'))+1
 while True:
  offset+=len(data[offset:])-len(data[offset:].lstrip())
  entry,end=decoder.raw_decode(data,offset)
  if entry['id']==h.ID:break
  offset=data.index(',',end)+1
 assert entry==h.arabic(hub/'check-only',h.CAT)
 assert json.loads(card)['edition']['arabic_editions'][EDITION]==entry['arabic_editions'][EDITION]
 start=data.count('\n',0,offset)
 blobs.append(('generated',h.CAT,('\n'*start+data[offset:end]).encode()))
 return blobs

def prior_blobs():
 stored={x['input']:x['sha256']for x in c.read(c.OUT/'SOURCES.tsv')}
 def verified(name):
  data=Path(name).read_bytes()
  assert c.sha(data)==stored[name]
  return data
 hist=json.loads(verified('src/editions/ar/RELEASES.json'))
 expected={x['release']:x['notes_sha256']for x in c.read(c.OUT/'RELEASE_SOURCES.tsv')}
 assert {x['tag']for x in hist if 'classical'in x['tag']}==set(expected)
 for obj in hist:
  if obj['tag']not in expected:continue
  raw=obj['notes'].encode()
  assert c.sha(raw)==expected[obj['tag']]
  yield ('prior release',obj['tag']+' notes',raw)
 for name in ('edition/previous-drivers/open-logic-complete-ar-classical-eastern-rtl.tex',
              'source/locale/ar-classical/PROVENANCE_20261130.txt'):
  yield ('prior source',name,verified('trees/ar-classical/'+name))

def scan(blobs):
 complete=[];unresolved=[];summary=[];guides=[]
 live=[(re.compile(re.escape(form)),PRO_RECORD if form==c.PRO else form)for form in c.MODELS]
 for role,name,raw in blobs:
  known=HISTORICAL if role.startswith('prior')else live
  if role in ('legacy','generated'):known=known+[(re.compile(re.escape(OLD_GUIDE)),OLD_GUIDE)]
  text=raw.decode('utf-8-sig')
  total=bad=0
  for match in FIND.finditer(text):
   i=match.start();line=text.count('\n',0,i)+1
   column=i-text.rfind('\n',0,i)
   found=[(p.match(text,i),model)for p,model in known if p.match(text,i)]
   if not found:
    statement=text.splitlines()[line-1]
    unresolved.append((EDITION,name+':'+str(line),statement))
    bad+=1
    continue
   assert len(found)==1
   t,setting=found[0]
   if setting==OLD_GUIDE:
    assert role in ('legacy','generated') and 'دليل المراجعة' in text.splitlines()[line-1]
   if role=='guide':
    guides.append((name,str(line),t[0]))
   total+=1
   complete.append((role,name,line,column,c.sha(t[0].encode()),setting))
  summary.append((role,name,c.sha(raw),total,bad))
 # Verify the independently inventoried current guides. Their printed Pro form is
 # retained in the edition, while the record uses the run's expanded citation.
 oracle=Counter((x['file'],x['line'],x['normalized_setting'])for x in c.read(c.OUT/'SETTINGS.tsv'))
 assert Counter(guides)==oracle
 return complete,list(dict.fromkeys(unresolved)),summary

def additions(path,findings,*,append=False):
 before=path.read_bytes()
 assert before.decode('utf-8-sig').splitlines()[0]==HEAD and before.endswith(b'\n')
 existing={tuple(x[k]for k in HEAD.split())for x in c.read(path)}
 missing=[x for x in findings if x not in existing]
 if append and missing:
  assert all(x[0]==EDITION for x in missing)
  with path.open('ab')as dst:dst.write(tab(HEAD,missing).split(b'\n',1)[1])
  assert path.read_bytes().startswith(before)
  assert set(findings)<={tuple(x[k]for k in HEAD.split())for x in c.read(path)}
 else:assert before==path.read_bytes()
 return missing

def records(source):
 rows,pending,counts=scan(source)
 details={'edition':EDITION,'sources':len(counts),'resolved':len(rows),'unresolved':len(pending),
          'resolved_by_source_kind':dict(Counter(r[0]for r in rows)),
          'scope':'Final guide bytes, commit, release notes, maintained card, generated Arabic entry and the documented prior Arabic sources.',
          'generated_entry_digest':'UTF-8 bytes from the opening through the closing brace of the Arabic entry, prefixed with its preceding LF line count.',
          'ledger_policy':'Append only unresolved phrases absent from the shared ledger. The fully specified occurrences are indexed separately.'}
 files={
 'STAGE_MODEL_SETTINGS.tsv':tab('source_kind file line column phrase_sha256 model_and_setting',rows),
 'STAGE_MODEL_SOURCES.tsv':tab('source_kind file scanned_sha256 resolved unresolved',counts),
 'STAGE_MODEL_PENDING.tsv':tab(HEAD,pending),
 'STAGE_MODEL_SUMMARY.json':(json.dumps(details,ensure_ascii=False,indent=2)+'\n').encode()}
 return files,pending,details

def main():
 parser=argparse.ArgumentParser()
 group=parser.add_mutually_exclusive_group()
 for flag in ('check','record','append','verify'):
  group.add_argument('--'+flag,action='store_true')
 opts=parser.parse_args()
 files,pending,details=records([*current_blobs(STAGE),*prior_blobs()])
 missing=additions(LEDGER,pending,append=opts.append)
 if opts.record or opts.append or opts.verify:
  for name,data in files.items():
   dest=c.OUT/name
   if not opts.verify:dest.write_bytes(data)
   assert dest.read_bytes()==data,name
 print(json.dumps({**details,'new_ledger_rows':len(missing)if opts.append else 0,'pending_ledger_rows':0 if opts.append else len(missing)},ensure_ascii=False))
 if opts.verify:assert not missing,'Missing ledger row'
if __name__=='__main__':main()
