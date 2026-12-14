# SPDX-License-Identifier: MIT
"""Identify definite successor evidence for the inherited open rows and all failing historical trials of this run."""
from events import *
def reconcile():
 rows=read(R/'CHECKS.tsv')
 z={x['id']:x for x in rows}
 table=[]
 for x in rows:
  key=x['id'];ed=x['edition'];state=x['result'];s=[]
  if state=='pending'and not key.startswith('c2-'):
   s=['c2-'+ed+'-close-'+key]
  elif state=='finding' and key.startswith('c2-ps-'):
   if key.startswith('c2-ps-reopen-'):s=['c2-ps-final-complete-'+key.split('-')[-1]]
   if key.startswith('c2-ps-draft-contact-'):s=[key.replace('-draft-contact-','-final-')]
  elif state=='finding' and key.startswith('c2-fa-'):
   k=key[6:]
   if k=='initial-type-preservation.tex':s=['c2-fa-structure-OLP-0696','c2-fa-031-formula-OLP-0696']
   if k=='initial-in031':s=['c2-fa-comparison-readback']
   if k=='path-first':s=['c2-fa-asset-zip']
   if k=='initial-complete-644':s=['c2-fa-final-complete-view-644','c2-fa-final-complete-gates']
   if k.startswith('spacing-')or k=='second-mark':s=['c2-fa-spacing-3','c2-fa-final-complete-view-379']
   if k.startswith(('table-print-','oldbar-','grid-control-')):
    target='complete'if 'complete'in k else 'debug'
    p='470'if target=='complete'else'443'
    s=['c2-fa-final-'+target+'-view-'+p,'c2-fa-final-'+target+'-gates']
   if k=='table-probe-ctrl':s=['c2-fa-table-probe-fixed']
   if k in ('hub-r11','hub-historic'):s=['c2-fa-hub-local']
  elif state=='finding' and key.startswith('c2-ar-classical-'):
   stem='c2-ar-classical-'
   short=key.removeprefix(stem)
   if short in ('boxed-ctrl','reduced-ends-pl-ctrl','reduced-ends-fol-ctrl'):s=[key[:-4]+'fixed']
   elif short.startswith('interim-terminal-'):
    t=key.rsplit('-',1)[1]
    s=[stem+'resolved-'+t+'-gates']+[n for n in z if n.startswith(stem+'close-'+t+'-ending-')]
    if '--so-far' not in sys.argv:assert len(s)==(15 if t=='complete' else 14)
   elif short.startswith('first-debugreference-'):s=[stem+'linked-debugreference-'+short.rsplit('-',1)[1]]
   elif short.startswith('first-translation-'):s=[stem+'linked-translation-'+short.rsplit('-',1)[1]]
   elif short.startswith('interim-slash-'):s=[stem+'close-'+key.rsplit('-',1)[1]+'-boxed']
   elif short.startswith('early-debug-1-'):
    n=short.split('-')[-1]
    s=[stem+'resolved-debug-view-'+n]
    if n in ('694','696'):
     s+=[stem+'linked-debugreference-'+('Frege1884' if n=='694' else 'Peter1951')]
    else:s+=[stem+'margin-ledger']
   elif short=='first-gaps':s=[stem+'comparison-readback']
   elif short=='letters':s=[stem+'flags-readback']
   elif short.startswith('anchor-before-'):s=[key.replace('anchor-before-','anchor-final-')]
   elif short=='corner-raster':s=[stem+'corner-outline']
   elif short.startswith('proof-'):s=[stem+'resolved-'+short.split('-')[-1]+'-gates']
   elif short.startswith('glyph-names-'):s=[stem+'glyph-names-3']
   elif short in ('perm-trial-1','perm-trial-2'):s=[stem+'perm-trial-'+str(int(short[-1])+a) for a in (2,4)]
   elif short.startswith('pilot-relation-'):s=[stem+'pilot-relation-fixed',stem+'ink-complete']
   elif short=='isolated-signs-347':s=[stem+'ink-complete']
   elif short.startswith('early-complete-1-'):
    sys.path.insert(0,str(R/"scripts/ac"))
    from final_crosswalk import proof_locations
    n=int(short.split('-')[-1])
    after={759:'cite-Frege1884',761:'cite-Peter1951',271:'close-complete-boxed'}
    s=[stem+after[n]]if n in after else [stem+'close-complete-ending-'+str(i)for i,j in proof_locations.items() if j==n]
    assert s,n
   elif short in ('pre-relation-debug','pre-relation-complete','pre-relation-sets'):
    t=key.rsplit('-',1)[1]
    s=[stem+'resolved-'+t+'-gates']
    if t!='sets':s.append(stem+'ink-'+t)
   elif short=='plan-slash-debug':s=[stem+'plan-mark-debug',stem+'resolved-debug-gates']
   elif short=='initial-asset':s=[stem+'asset-zip']
   elif short in ('initial-register-603','initial-register-1139'):s=[stem+'register']
   elif short=='edges':s=[stem+'units-final']
   elif short.startswith('rim-') and short[-1] in '123':s=[stem+'rim-'+str(int(short[-1])+3)]
   else:continue
  elif state=='fail'and key.startswith('c2-'):
   if key.startswith('c2-ar-trial-'):
    t=key.split('-')[-2];s=['c2-ar-reader-'+t,'c2-ar-isolated-'+t]
   elif key.startswith('c2-fa-'):
    test=key[len('c2-fa-'):]
    if test=='asset-first':s=['c2-fa-asset-zip']
    elif test=='macro-first':s=['c2-fa-final-'+t+'-gates'for t in ('complete','debug','sets','basics')]
    elif test=='order-before':s=['c2-fa-layout-compare','c2-fa-final-complete-gates','c2-fa-final-debug-gates']
    elif test.startswith('test-'):s=['c2-fa-final-'+test[5:]+'-gates']
    elif test.startswith('initial-'):
     t,n=test.split('-')[1:]
     s=['c2-fa-final-'+t+'-view-'+n,'c2-fa-final-'+t+'-gates']
   elif key.startswith('c2-ar-classical-sets-combining-'):
    s=[key.replace('sets-combining-','sets-centered-'),'c2-ar-classical-resolved-sets-gates']
   elif key.startswith('c2-ar-classical-eqslash-trial-'):
    t=key.rsplit('-',1)[-1];s=['c2-ar-classical-resolved-'+t+'-gates','c2-ar-classical-ink-'+t]
   assert s,key
  else:continue
  for k in s:
   if k=='c2-ar-classical-resolved-complete-gates' and 'c2-ar-classical-navigation-complete-gates' in z:k='c2-ar-classical-navigation-complete-gates'
   if '--so-far' in sys.argv and k not in z:continue
   assert k in z and z[k]['result']=='pass',(key,k)
   table.append([ed,key,state,x['target'],k,z[k]['evidence'],z[k]['reason']])
 write(D/'SUCCESSORS.tsv','edition earlier_id earlier_result earlier_target successor_id evidence resolution',table)
 print(len(table),'links for',len(set(r[1]for r in table)),'earlier rows')
if __name__=='__main__':reconcile()
