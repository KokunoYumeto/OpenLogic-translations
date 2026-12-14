# SPDX-License-Identifier: MIT
"""Inspect the isolated Persian proof trials, then optionally install the tested support."""
import csv,json,sys,fitz,re,shutil
from pathlib import Path
from order_probe import STYLE,LUA,UNITS,LOCALE,sha
from st_fcenter import analyze,trace,table,PAIRS
import arrow_check,st_tag_audit
DEST=Path('run/records/fa/proof_trials')
def conversions(pdf):
 rows=[]
 with fitz.open(pdf) as d:
  for page in d:
   chars=trace(page)
   text=''.join(c[0] for c in chars)
   for m in re.finditer('−→',text):
    i=m.start()
    if 'Elim' not in text[i-18:i] and text[i-2:i] not in ('ψi','ψ2'):continue
    kind='permutation' if text[i+2:i+5]=='θ∨α' else 'reduction'
    x=max(c[1] for c in chars[i-5:i]);u,y=chars[i][1:3];v=chars[i+1][1]
    rows.append((page.number+1,round(x,3),round(u,3),round(v,3),round(y,3),kind,'pass' if u>x and v>u else 'finding'))
 return rows
CONVERSION_HEADER='page source_right_origin_pt shaft_x_pt point_x_pt baseline_pt case verdict'
TAGS_HEADER='physical_page x0_pt x1_pt baseline_pt tag_class left_codepoint left_gid right_codepoint right_gid verdict'
def collect(root,mode):
 base=root/mode;src=base/'locale/fa'
 out=DEST/mode
 out.mkdir(exist_ok=True,parents=True)
 s=src/'proofs.pdf'
 for f in [s,src/'proofs.tex',src/'proofs.coverage.csv']+([src/STYLE,src/LUA] if mode=='fixed' else []):
  dest=out/f.name
  if not dest.exists():shutil.copyfile(f,dest)
  assert sha(dest)==sha(f)
 logs=[]
 for n in (1,2):
  file=base/f'pass-{n}.log'
  log=file.read_text()
  assert 'Output written on proofs.pdf' in log and 'Missing character:' not in log and 'Overfull ' not in log
  hits=log.count('OLP-ITEM-ARROW=');brackets=log.count('OLP-HYPOTHESIS-BRACKETS=math')
  assert (hits,brackets)==((7,1) if mode=='fixed' else (0,0))
  logs.append([n,sha(file),hits,brackets,0,0])
 table(out/'PASSES.tsv','pass log_sha256 linked_implications bracket_correction missing_character overfull',logs)
 stats,report=analyze(s,out/'PROOF')
 clicks=arrow_check.clicks(s,s.with_suffix('.aux').read_text(),False)
 arrow_check.tab(out/'IMPLICATIONS.tsv',clicks)
 with fitz.open(s)as doc:tags=sorted(st_tag_audit.collect(doc))
 table(out/'TAGS.tsv',TAGS_HEADER,tags)
 c=conversions(s)
 table(out/'CONVERSIONS.tsv',CONVERSION_HEADER,c)
 assert len([r for r in c if r[-2]=='permutation'])==3
 assert [r[2] for r in report['LINKED']]==PAIRS
 assert all(r['verdict']==('fail' if mode=='ctrl' else 'pass')for r in clicks)
 stats.update(tags=len(tags),reversed_tags=sum(r[-1]=='finding'for r in tags),conversions=len(c),reversed_conversions=sum(r[-1]=='finding'for r in c))
 stats.update(files={p.name:sha(p)for p in out.glob('*')if p.is_file()})
 if mode=='ctrl':
  assert sha(src/STYLE)==sha(Path('trees/fa')/STYLE)
  stats['files'][STYLE]=sha(src/STYLE)
 print(mode,stats['pages'],stats['arrows'],[stats[k]for k in ('sequent_reversals','reversed_rules','reversed_pairs','reversed_tags','reversed_conversions')])
 return stats,report
def main(name,action):
 root=Path('fa_temp/reader')/name
 a,x=collect(root,'ctrl');b,y=collect(root,'fixed')
 assert [a[k]for k in ('sequent_reversals','reversed_rules','reversed_pairs','reversed_tags','reversed_conversions')]==[396,10,7,5,3]
 assert not b['flagged_pages'] and not b['reversed_tags'] and not b['reversed_conversions']
 assert a['pages']==b['pages']==45 and a['tags']==b['tags']==15
 assert a['arrows']==b['arrows']==534 and a['rule_groups']==b['rule_groups']==11
 assert [r[4:6] for r in x['LINKED']]==[r[4:6] for r in y['LINKED']]
 assert a['files']['proofs.tex']==b['files']['proofs.tex']
 report=dict(scope='Two passes of 32 selected units with cross references to omitted units intentionally unresolved. These checks cover typesetting only. Full builds and their gates are separate.',units=UNITS,before=a,after=b)
 (DEST/'RESULTS.json').write_text(json.dumps(report,indent=2)+'\n')
 if action=='install':
  assert sha(LOCALE/STYLE)==a['files'][STYLE] and not (LOCALE/LUA).exists()
  for name in (LUA,STYLE):
   shutil.copyfile(DEST/'fixed'/name,LOCALE/name)
   assert sha(LOCALE/name)==b['files'][name]
  table(DEST/'CHANGES.tsv','file before_sha256 after_sha256 reason',[[STYLE,a['files'][STYLE],b['files'][STYLE],'Join sequent halves and rule premises in source order. Start list labels before setting proof direction. Keep permutation arrows with the source proof. Correct the parentheses around explicit mathematical tags.'],[LUA,'',b['files'][LUA],'Keep the seven linked implications in source order and group one discharged hypothesis with its brackets and index. The adapter matches the original phrases and file suffixes.']])
if __name__=='__main__':main(*sys.argv[1:])
