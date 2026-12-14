# SPDX-License-Identifier: MIT
"""Full-page physical-order triage for the Arabic readers.
Group glyphs by baseline, order by position, and find adjacent same-font
delimiters which close at the left and open at the right. Ignore a boundary
between two otherwise delimited groups or across Arabic words. These are
candidates only. The test compares observed positions with the targeted
equation-reference and AMS-tag inventories and records the other readings.
"""
from pathlib import Path
import argparse, collections,csv,fitz,json,re
from name_probe import sha,table
from eh_rtl import rows,BASE,PAGES
EXPLANATIONS={
 'string':'Example 15.22 intentionally gives a string which is not a formula. The two initial symbols follow formation-sequences.tex line 34.',
 'commute':'The sum on the left of the equality starts on the preceding line. Its closing parenthesis comes before the second sum opens.',
 'bound':'The bounded existential quantifier closes before the equivalence sign. The following negated universal continues on the next line.',
 'qr':'The quantifier block in the displayed rule test is followed by a separate opening delimiter for the body on subsequent lines.',
 'prf':'The length bound closes before the proof predicate opens its multi-line body in proofs-in-ax.tex line 191.',
 'num':'A continuing nested substitution closes one argument before the next numeral function starts.',
 'implication':'The implication on the left is a full subformula. The consequent starts a new group that continues on the next baseline.',
 'natural':'The bound over the natural numbers ends before the unary predicate begins. The predicate argument has both delimiters.',
 'order':'The induction bound starts at the end of the preceding line. It closes before the two function applications.',
 'recursion':'The ordinal bound closes before the function value. The recursion operator and its restricted argument are separately delimited.',
 'separation':'The second set builder is cut at the membership relation. The existential closes before the predicate on the next line.',
 'rank':'The rank expression is split over a line break. Its closing parenthesis precedes the maximum on the right of the equality.',
 'tree':'The opening parentheses start two separate proof-tree premises. The accepted source has unmatched openings in sequent-natural-deduction.tex, also logged as 483-91.',
 'comprehension':'The first set expression ends before the equals sign. The next set expression ends on the following baseline.',
 'another-set':'A second set is defined by separation after the first one closes. Its condition continues on the next line.',
 'computable':'A full stop separates the numbered implication from the following parenthetical sentence, which continues on the next line.',
 'branch':'The first aside specifies the branch. The next parenthetical begins after the full stop and continues to the next line.',
 'reading':'Brackets enclose individual inserted step numbers and the following justification, as in reading-proofs.tex lines 84 and 85.',
}
# Each key distinguishes its paired positions in the two complete readers
# and the diagnostic reader. A zero means that the line break is different.
CASES=[(150,139,'string'),(270,257,'commute'),(291,276,'bound'),(359,344,'qr'),(359,344,'prf'),(362,346,'num'),(488,0,'implication'),(577,550,'natural'),(577,551,'order'),(584,557,'recursion'),(591,0,'comprehension'),(591,0,'separation'),(600,0,'rank'),(748,0,'tree'),(593,567,'another-set'),(305,291,'computable'),(549,525,'branch'),(701,666,'reading')]
def anomalies(page):
    for group in rows(page):
        txt=''.join(x[2] for x in group)
        if not re.search(r'[()\[\]{}]',txt):continue
        for a,b in ('()','[]','{}'):
            index=collections.defaultdict(list)
            for i,x in enumerate(group):
                if x[2] in (a,b):index[x[3]].append(i)
            for font,positions in index.items():
                for i,k in zip(positions,positions[1:]):
                    if txt[i]!=b or txt[k]!=a:continue
                    if any(txt[j]==a for j in positions if j<i) and any(txt[j]==b for j in positions if j>k):continue
                    middle=txt[i+1:k]
                    if re.search('[\u0600-\u06ff]',middle):continue
                    yield (page.number+1,round(group[i][1],3),font,round(group[i][0],3),round(group[k][0],3),ord(b),ord(a),middle)
def scan(t,root,mode):
    d=root/t
    g=json.loads((d/'GATES.json').read_text())
    pdf=d/g['pdf']
    assert sha(pdf)==g['pdf_sha256'] and g['automatic_gate']
    out=BASE/mode
    out.mkdir(parents=True,exist_ok=True)
    wanted=collections.defaultdict(list)
    for f,b,reason in CASES:
        n=b if t=='debug' else f
        if n:wanted[n].append(reason)
    result=[]
    tags=collections.Counter()
    refs=collections.Counter()
    with fitz.open(pdf) as doc:
        assert len(doc)==g['pages']
        for p in doc:
            for row in anomalies(p):
                n,y,font,x1,x2,left,right,middle=row
                if font=='Scheherazade-Regular' and re.fullmatch(r'\d+\.\d+',middle):
                    reason=f'Equation {middle} at baseline {y:.3f} pt has outward parentheses in its Arabic derivation note.'
                    case='aligned'
                    refs[n]+=1
                elif font=='Scheherazade-Regular' and middle in ['Q','K','5','Dual','dual','*']:
                    reason=f'The right-hand display tag on page {n} at baseline {y:.3f} pt faces outward. The math tag table identifies its font glyphs.'
                    case='tag'
                    tags[n]+=1
                else:
                    assert wanted[n],(t,row)
                    case=wanted[n].pop(0)
                    if n==591 and t!='debug':assert font==('CMSY10' if case=='comprehension' else 'CMR10')
                    reason=EXPLANATIONS[case]
                result.append(list(row[:-1])+[case,reason])
    assert not any(wanted.values()),wanted
    if mode=='before':
        assert dict(refs)==dict(zip(PAGES[t],[5,10,14])),refs
        tagfile=json.loads((BASE.parent/'math_tags'/'before'/(t+'.json')).read_text())
        assert tagfile['sha256']==g['pdf_sha256'] and dict(tags)=={int(k):v for k,v in tagfile['flagged_pages'].items()}
    else:
        assert not refs and not tags,(refs,tags)
        baseline=list(csv.reader((BASE/'before'/(t+'_delimiters.tsv')).open(),delimiter='\t'))[1:]
        assert [(str(r[0]),r[2],str(r[5]),str(r[6]),r[7]) for r in result]==[(r[0],r[2],r[5],r[6],r[7]) for r in baseline if r[7] not in ('tag','aligned')]
    table(out/(t+'_delimiters.tsv'),'physical_page baseline_pt font left_x_pt right_x_pt left_codepoint right_codepoint case reading',result)
    receipt={'pdf_sha256':g['pdf_sha256'],'pages_scanned':g['pages'],'candidates':len(result),'outward_aligned_references':sum(refs.values()),'outward_tags':sum(tags.values()),'other_readings':len(result)-sum(refs.values())-sum(tags.values())}
    (out/(t+'_delimiters.json')).write_text(json.dumps(receipt,indent=2)+'\n')
    print(t,receipt,flush=True)
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('mode',choices=['before','after'])
    p.add_argument('targets',nargs='*')
    p.add_argument('--base',type=Path)
    a=p.parse_args()
    root=a.base or Path('run/records/superseded/ar-initial/builds' if a.mode=='before' else 'run/releases/ar/builds')
    for t in (a.targets or PAGES):scan(t,root,a.mode)
