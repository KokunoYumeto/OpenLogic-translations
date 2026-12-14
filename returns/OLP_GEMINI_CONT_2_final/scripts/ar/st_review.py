# SPDX-License-Identifier: MIT
"""Refresh Arabic comparisons and attach evidence to the paired structural and token differences."""
import sys,csv,re,argparse
from pathlib import Path as P
sys.dont_write_bytecode=True
import st_audit as a
import st_nested,st_verbatim,st_details
def read(p):
 with p.open(encoding='utf8',newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def write(p,header,rows):
 with p.open('w',encoding='utf8',newline='') as f:
  w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(header.split());w.writerows(rows)
def scrub(z):
 return re.sub(r'\\\\\*?\[[^\]\n]{1,20}\]',lambda m:' '*len(m[0]),z)
def rescan(z):return a.extract(scrub(z),a.formulas.MATH_SEG,a.nmath)
def body(z):return a.structural.strip_comments(a.structural.body_only(z))
def para(z):
 return len([p for p in re.split(r'\n\s*\n',body(z).strip()) if p.strip() and not re.match(r'\\ol(?!ref)',p.strip())])
def disp(z):return len(a.structural.DISP_RE.findall(scrub(body(z))))
def review(ar,out,cache):
 en=P('trees/en')
 a.audit(en,ar,out,cache)
 src=P('run/records/ar/structure')
 st_nested.main(ar,out/'NESTED.tsv')
 st_verbatim.run(ar,out/'VERBATIM.tsv')
 assert len(read(out/'INVENTORY.tsv'))==722 and not read(out/'UNPAIRED.tsv')
 assert all(r['en_count']==r['ar_count'] and r['ar_exists']==r['en_exists']=='1'for r in read(out/'IMPORTS.tsv'))
 checks={(r['file'],r['test']):r for r in read(out/'IN031.tsv')}
 assert len(checks)==722*3
 why={(r['file'],r['test']):r['reason'] for p in sorted(src.glob('*INTERPRETATIONS*.tsv')) for r in read(p)}
 why.update(st_details.details)
 why.update({(p,'nested'):w for p,w in st_details.nested.items()})
 for r in read(out/'NESTED.tsv'):
  if not(r['en_only']or r['ar_only']):continue
  checks[r['file'],'nested']={lang+'_'+key:(','.join(filter(None,r[lang+'_only'].split(',')))if key=='lines'else str(len(list(filter(None,r[lang+'_only'].split(','))))))for lang in ('en','ar')for key in ('lines','only')}
 rows=[];missing=[]
 for k,q in checks.items():
  f,t=k
  if int(q['en_only'])+int(q['ar_only'])==0:continue
  z=[P(p,f).read_text(encoding='utf-8-sig')for p in (en,ar)]
  if k not in why:
   missing.append((k,q['en_lines'],q['ar_lines']));continue
  alt=['','']
  if t=='formula':
   x,y=[rescan(s)for s in z];d,e=a.compare(x,y)
   alt=[len(d),len(e)]
   if P(f).stem in ('kleene','structural-rules'):assert not d and not e,f
  rows.append((f,t,q['en_lines'],q['ar_lines'],q['en_only'],q['ar_only'],*alt,why[k]))
 if missing:raise ValueError(('unread discrepancies',missing))
 write(out/'REVIEWED_DIFFERENCES.tsv','file test en_lines ar_lines en_only ar_only en_only_without_row_gaps ar_only_without_row_gaps reason',rows)
 explanations={
 'halting-problem':('68–89','65–84','The diagonal proof includes both enumerations. It records the two alternatives for the auxiliary function and then evaluates the diagonal instance in each case.'),
 'provability':('193–205','210–225','The substitution proof again has a three-item list for the axiom, assumption and detachment steps. Both displays and all twenty-five items in the file are present.'),
 'cantor-plane':('24–54','23–52','The coordinate-interleaving proof now shows both sets of aligned expansions. The endpoints in the introductory interval are written as Arabic words.'),
 'hilbert-curve':('87–104','97–113','The intermediate edit had split the limit off from its alignment. The definition of the limit and the separate cell diameter and distance computations now correspond.'),
 'bhk-interpretation':('27–157','24–134','The six construction clauses, the identity example, double negation, noncontradiction, currying and the final excluded-middle argument are all present, including the two projections and both tagged alternatives.'),
 'alpha':('225–268','215–256','The concluding conversion proof contains the multiline calculation and its inner aligned equations. The added lemma and its proof are gone.'),
 'permutations':('219–393','211–375','Both sides contain the permutation table and the three following problems. The initially shorter display count is resolved, including the proof diagrams and row spacing.'),
 'tableaux':('10–198','10–188','The first-order branch construction and quantified inferences are present. The rule citations and arguments restored in the proof now give comparable counts.'),
 'introduction':('10–118','10–93','The proof-search overview supplies both sides of each context and the concluding invalid sequent. The intermediate short count reflected combined context names and references to an already specified sequent.'),
 'normalization':('127–178','122–167','The nested induction proof again states both case lists. Projection and application reductions retain their individual conclusions and all sixteen items occur.'),
 'type-preservation':('10–113','10–99','The two proof reductions, substitution inference, preservation result and progress argument remain. The repeated names of lambda and beta are Arabic words, explaining the lower math count.'),
 'rules-mG3i':('84','83','The intuitionistic rules table has its own key tab:mG3i. The classical table in rules-G3c.tex defines tab:G3c in the same import context.'),
 'compactness':('34','31','The noncompactness theorem has a local key for that statement. The English key is shared with the undecidability theorem in undecidability-and-axiomatizability.tex.'),
 'cuts':('88–108','92–109','The English alignment has commented subtraction and division definitions. Stripping those comments creates two extra paragraph breaks inside the display. Addition, nonnegative multiplication, negation and the three remaining sign cases all agree.'),
 'reduction-alt':('106','101','The exercise on maps of natural numbers uses the alternative namespace to distinguish its destination from the corresponding problem in reduction.tex.')}
 flags={}
 for stage,folder in (('base',src/'base'),('afterA',src/'afterA'),('current',out)):
  for r in read(folder/'STRUCTURE.tsv'):
   if r['flags']:flags.setdefault(r['file'],{})[stage]=r['flags']
 now={r['file']:r for r in read(out/'STRUCTURE.tsv')}
 rows=[]
 for f,q in sorted(flags.items()):
  w=now[f];x,y=[P(p,f).read_text(encoding='utf-8-sig')for p in (en,ar)]
  el,ml,note=explanations[P(f).stem]
  assert not w['missing_env'] and int(w['ar_items'])>=int(w['en_items']),(f,w)
  if 'disps' in str(q):assert disp(x)==disp(y),(f,disp(x),disp(y))
  if w['flags']:assert w['flags'] in ('labels','paras','inlines'),(f,w)
  rows.append((f,q.get('base',''),q.get('afterA',''),el,ml,w['flags'],para(x),para(y),disp(x),disp(y),note))
 write(out/'FLAG_REVIEW.tsv','file initial_flags afterA_flags en_lines ar_current_lines residual_flags en_paras_with_refs ar_paras_with_refs en_displays_without_row_gaps ar_displays_without_row_gaps evidence',rows)
 print(len(rows),'structural reviews')
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--ar',type=P,default=P('work/locale/ar'));p.add_argument('--out',type=P,default=P('run/records/ar/structure/current'));p.add_argument('--internal',type=P,default=P('ar_temp/structure/current'))
 args=p.parse_args();review(args.ar,args.out,args.internal)
