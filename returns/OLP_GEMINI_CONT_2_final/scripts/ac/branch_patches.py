# SPDX-License-Identifier: MIT
"""Produce, then replay, the two possible second changes to the one hand-kept Arabic catalogue card."""
import hub_ac as u
from checks import *
from copy import deepcopy
from tempfile import TemporaryDirectory
def generate(ac,folder,trial=False):
 folder.mkdir(parents=True,exist_ok=True)
 base=(u.HUB/u.LEGACY).read_bytes()
 cards={}
 stages={'ar':u.MAIN,'ar-classical':ac}
 tests=obj(ac/'VALIDATION.json')
 assert tests['branch_order']['pass_both_orders'] and tests['final_inputs']==(not trial)
 assert obj(ac/'readback_preview.json').get('fixture',False)==trial
 pair=tests['branch_order']['orders']
 assert len(pair)==2 and all(z['validation']['pass'] for z in pair)
 with TemporaryDirectory(dir='runtime')as tmp:
  repo=Path(tmp);src=repo/u.LEGACY;src.parent.mkdir(parents=True)
  def git(*a,b=None):return u.command(repo,'git','-c','core.autocrlf=false',*a,stdin=b)
  git('init','-q')
  for ed,path in stages.items():
   v=obj(path/'VALIDATION.json');raw=(path/'HUB.patch').read_bytes()
   assert u.digest(raw)==v['patch_sha256'] and v['base_commit']==u.BASE
   src.write_bytes(base);git('apply','-',b=raw)
   assert sha(src)==v['card_after_sha256']
   cards[ed]=src.read_bytes()
  modern=json.loads(cards['ar'])
  classic=json.loads(cards['ar-classical'])['edition']
  slot=classic['arabic_editions']['ar-classical']
  group,=[v for v in classic['supplementary_downloads'] if v.get('arabic_branch')=='ar-classical']
  merged=u.merge_classical(deepcopy(modern),slot,group)
  assert all(q['canonical_card_sha256']==u.canonical_hash(merged) for q in pair)
  assert merged['release_selection']['tag']==modern['release_selection']['tag']
  assert merged['edition']['arabic_editions']['main']==modern['edition']['arabic_editions']['main']
  u.write(src,merged)
  final=src.read_bytes()
  rows=[]
  for first,second in [('ar','ar-classical'),('ar-classical','ar')]:
   src.write_bytes(cards[first]);git('add','--force','--',u.LEGACY)
   src.write_bytes(final)
   raw=git('diff','--no-ext-diff','--no-color','--',u.LEGACY)
   assert raw.count(b'diff --git ')==1 and git('diff','--name-only').decode().strip()==u.LEGACY
   patch=folder/(second+'-after-'+first+'.patch')
   patch.write_bytes(raw)
   # Start from the input card each time. Forward and reverse application must reproduce exact bytes.
   src.write_bytes(base)
   initial=(stages[first]/'HUB.patch').read_bytes()
   git('apply','-',b=initial)
   assert src.read_bytes()==cards[first]
   git('apply','--check','-',b=raw)
   git('apply','-',b=raw);assert src.read_bytes()==final
   assert u.canonical_hash(obj(src))==pair[0]['canonical_card_sha256']
   git('apply','--reverse','-',b=raw);assert src.read_bytes()==cards[first]
   git('apply','--reverse','-',b=initial);assert src.read_bytes()==base
   rows.append([first,second,u.digest(initial),u.digest(cards[first]),patch.name,sha(patch),u.digest(final),u.canonical_hash(merged),'pass'])
   if not trial:
    log('second-patch-'+second,'Arabic publication order and patch reversal',first+' then '+second,'records/ar-classical/branch_order/'+patch.name+' '+sha(patch),f'Applied the {first} baseline patch followed by the {second} incremental patch. The site-validated joint card has byte digest {u.digest(final)}. Reversing the second step recovered {u.digest(cards[first])} and reversing the first recovered {u.digest(base)}.',kind=auto)
  write(folder/'APPLY.tsv','first second first_patch_sha256 after_first_sha256 second_patch second_patch_sha256 final_card_sha256 canonical_card_sha256 roundtrip',rows)
  print('Two equivalent paths to',u.digest(final))
if __name__=='__main__':
 if '--trial' in sys.argv:generate(Path('runtime/test-hub-ac'),Path('runtime/test-branch-order'),True)
 else:generate(l/'hub',d/'branch_order')
