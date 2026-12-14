# SPDX-License-Identifier: MIT
"""Final Pashto release prerequisites specific to this edition."""
from edits import *
from extra_checks import confirm_passage, obj, L
def sync():
 p=D/'sync';s=read(p/'PROPAGATION.tsv');q=read(p/'PASSAGES.tsv');early=read(original/'evidence/sync-20261130/PROPAGATION.tsv')
 assert len(early)==len(s)==len(q)==len(set(x['reason'] for x in s))==1565
 for n,(r,a,b) in enumerate(zip(early,s,q,strict=True),1):
  assert r['change_id']==a['change_id'] and r['path']==a['file']==b['file']
  assert a['decision'].startswith('accepted') and int(a['row'])==n
  assert all(a[t]==b[t] for t in ['row','file','english_lines','pashto_lines'])
  confirm_passage(b)
 unclear=[x for x in s if x['triage']=='UNCLEAR']
 assert len(unclear)==95 and unclear==read(p/'UNCLEAR.tsv')
 extra=read(p/'CARRIED_NON_PR.tsv');err=read(p/'ENGLISH_ERRATA.tsv')
 assert len(extra)==19 and len(err)==6
 for z in extra+err:
  confirm_passage(z);assert z['decision'].startswith('accepted') and z['reason']
 assert len(read(D/'proposals/PROPOSED_CORRECTIONS_INDEX_ps.tsv'))==1112
 from ps_register import carry
 assert carry()==read(root/'PROPOSED_CORRECTIONS_CARRIED.tsv')
 return {'synchronization_rows':len(s),'original_unclear_decided':len(unclear),'other_carried_entries':len(extra),'errata':len(err),'synchronization_sha256':digest(p/'PROPAGATION.tsv'),'witness_sha256':digest(p/'PASSAGES.tsv')}
def proof(t):
 d=D/'structure/qed'/t
 gate=obj(L/'builds'/t/'GATES.json')
 info=obj(d/'QED.json');marks=read(d/'QED.tsv');bind=read(d/'QED_BINDINGS.tsv')
 assert info['pdf_sha256']==gate['pdf_sha256'] and info['equal_counts']
 assert not info['proof_page_flags'] and info['numbered_proofs']==len(bind)==len(marks)==info['located']
 flags={(x['page'],x['marker']) for x in marks if x['decision']!='left-clear'}
 reviews=read(d/'QED_REVIEW.tsv') if flags else []
 assert all(z['sha256']==gate['pdf_sha256'] for z in marks)
 assert len(flags)==len(reviews) and flags=={(z['page'],z['marker']) for z in reviews if z['verdict']=='pass' and z['observations']}
 if t=='complete':
  links=read(D/'ALIAS_LINKS.tsv')
  assert {r['system'] for r in links}=={'seq','ntd'} and len(links)>=4 and all(r['pdf_sha256']==gate['pdf_sha256'] for r in links)
 return {'proofs':len(bind),'marks':len(marks),'magnifications':len(reviews),'qed_sha256':digest(d/'QED.tsv'),'placements_sha256':digest(d/'QED_BINDINGS.tsv'),'status':'pass'}
if __name__=='__main__':print(sync())
