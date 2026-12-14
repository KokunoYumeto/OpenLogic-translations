# SPDX-License-Identifier: MIT
"""Refresh Pashto comparison and join the individually adjudicated results.
By default hold the raw paired fragments in scratch only.
"""
import sys,csv,json,re,argparse
from pathlib import Path as P
sys.dont_write_bytecode=True
import st_audit as a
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
def review(ps,out,cache):
 en=P('trees/en')
 a.audit(en,ps,out,cache)
 src=out.parent
 flags={r['file']:r for r in read(src/'base/STRUCTURE.tsv') if r['flags']}
 now={r['file']:r for r in read(out/'STRUCTURE.tsv')}
 checks={(r['file'],r['test']):r for r in read(out/'IN031.tsv')}
 why={(r['file'],r['test']):r['reason'] for r in read(src/'INTERPRETATIONS.tsv')}
 details={
 'proofs-in-lk':'The spacing argument after the sequent-rule table row made the shared scanner absorb the opening words of the example. With row skips removed, all the arithmetic in the example agrees.',
 'second-incompleteness-thm':'The Pashto explanation between derivation lines uses an unnumbered continuation row. The fixed point, proof predicates and equation labels agree.',
 'permutations':'The six-ex row break absorbs the explanatory caption and the exercise into one display. Removing the spacing argument for comparison restores exact agreement in the permutations.',
 'rules-mG3i':'The unmodified English table repeats the distinct classical table key. Pashto retains a separate key named for the intuitionistic system and one destination per reference.',
 'pairing':'The ordinal suffix on the triangular-number index is in the English superscript. Pashto writes its corresponding suffix immediately after the math.'}
 rows=[]
 for k,q in checks.items():
  f,t=k
  if int(q['en_only'])+int(q['ps_only'])==0:continue
  z=[P(p,f).read_text(encoding='utf-8-sig')for p in (en,ps)]
  reason=why.get(k,details.get(P(f).stem,''))
  if not reason: raise ValueError(('unread discrepancy',k))
  if 'inductive-defs-proofs/introduction' in f:
   reason='The two tags are translated. The English first placeholder in the conjunction example is the article shorthand without its mandatory token, which would consume the following delimiter. Pashto retains its first schematic identifier in the five affected formula segments. The arithmetic numerator follows the accepted source.'
  alt=['','']
  if t=='formula':
   x,y=[rescan(s)for s in z];d,e=a.compare(x,y)
   alt=[len(d),len(e)]
   if P(f).stem in ('permutations','proofs-in-lk','proofs-in-nd','kleene','lukasiewicz','structural-rules'):assert not d and not e,f
  rows.append((f,t,q['en_lines'],q['ps_lines'],q['en_only'],q['ps_only'],*alt,reason))
 write(out/'REVIEWED_DIFFERENCES.tsv','file test en_lines ps_lines en_only ps_only en_only_without_row_gaps ps_only_without_row_gaps reason',rows)
 explanations={
 'derivations':('57–93','60–89','The single-root diagram and both successive expansions retain their signed nodes and branch structure. Three Pashto oltableau environments include centering internally.'),
 'quantifier-rules':('88–104','88–102','The quantified example contains the same prefixed branch and closing inference. The centered English tableau is a single localized environment.'),
 'translations':('236–307','236–301','The abbreviated proof translation has been replaced with the derivation steps. The Pashto version contains all eleven corresponding displays, including the separate weakening cases.'),
 'normalization':('127–157','141–151','The short citation omitted the nested induction on rank and redex count. The two enumerations and the individual cases of the proof are present again.'),
 'rules-mG3i':('84','80','The modified intuitionistic rules table keeps its unique identifier. The classical table in rules-G3c.tex is the other owner of the English key.'),
 'compactness':('34','33','The theorem establishes noncompactness. Its English label is also attached to undecidability in undecidability-and-axiomatizability.tex. The existing localized identifier avoids that duplicate.'),
 'reduction-alt':('106','107','The alternative proof has its own exercise destination. Its English problem key also belongs to the exercise in reduction.tex.')}
 quotes=json.loads((src/'QUOTES.json').read_text())
 rows=[]
 for f,q in flags.items():
  w=now[f];x,y=[P(p,f).read_text(encoding='utf-8-sig')for p in (en,ps)]
  if P(f).stem in explanations:el,ml,note=explanations[P(f).stem]
  else:
   batch=[z for z in quotes if z['file']==f];assert batch,f
   el=', '.join(str(z['en_start'])+'–'+str(z['en_end'])for z in batch)
   ml=', '.join(str(z['ps_start'])+'–'+str(z['ps_end'])for z in batch)
   note=' '.join(z['reason']for z in batch)
   assert y.count(r'\begin{quote}')==x.count(r'\begin{quote}'),f
  if 'disps' in q['flags']:assert disp(x)==disp(y),(f,disp(x),disp(y))
  if 'environments' in q['flags']:
   if P(f).stem in ('derivations','quantifier-rules'):
    assert y.count(r'\begin{oltableau}')==x.count(r'\begin{oltableau}')+x.count(r'\begin{tableau}'),f
   else:assert not w['missing_env'] and w['en_items']==w['ps_items'],(f,w)
  rows.append((f,q['flags'],el,ml,w['flags'],para(x),para(y),disp(x),disp(y),note))
 assert not any(r['flags'] and f not in flags for f,r in now.items())
 write(out/'FLAG_REVIEW.tsv','file initial_flags en_lines ps_initial_lines residual_flags en_paras_with_refs ps_paras_with_refs en_displays_without_row_gaps ps_displays_without_row_gaps evidence',rows)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--ps',type=P,default=P('work/locale/ps'));p.add_argument('--out',type=P,default=P('run/records/ps/structure/current'));p.add_argument('--internal',type=P,default=P('st_work_ps/integrated'))
 args=p.parse_args();review(args.ps,args.out,args.internal)
 import st_nested
 st_nested.main(args.ps,args.out/'NESTED.tsv')
