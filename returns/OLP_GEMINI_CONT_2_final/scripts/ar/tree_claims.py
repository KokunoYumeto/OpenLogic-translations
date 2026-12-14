# SPDX-License-Identifier: MIT
"""Test receipts and register results for the Modern Standard Arabic inference layout."""
from edits import *
from readerstat import rel,load
from arrow_check import PAIRS
from st_fcenter import TARGETS
sup=R/'records/superseded'
old=sup/'ar-tables/builds'
live=R/'releases/ar/builds'
def prior(t):
    p=old/t/'GATES.json'
    return load(p)['pdf_sha256']
def arrows(add):
    b=sup/'ar-arrows'
    cases=read(b/'PROBES.tsv')
    rows=read(b/'CLICKS.tsv')
    assert len(cases)==9 and len(rows)==63 and len({r['pdf_sha256'] for r in cases})==9
    why={
        'control':'All seven arrows point back at the premise number because the paragraph has reordered the two linked numbers.',
        'plain-hbox':'The plain box repairs numeral order but misorients reference brackets and moves paragraph starts.',
        'nested-hbox':'Separate left-to-right boxes around the two references leave both pairs of parentheses inverted.',
        'nested-babel':'The added direction inside the enclosing box leaves the first reference facing outward and the second with two opening curves.',
        'babel':'The single Babel group restores all seven implications, including fourteen linked item numbers, with identical baselines, fonts and positions outside the phrases.'}
    for z in cases:
        h=z['pdf_sha256'];t=z['profile'];m=z['method'];ok=m=='babel'
        assert digest(b/z['pdf'])==h
        r=[q for q in rows if q['pdf_sha256']==h]
        assert len(r)==7 and [(q['expected_left'],q['expected_right']) for q in r]==PAIRS
        assert all(q['pdf']==z['pdf'] and q['verdict']==('pass' if ok else 'fail') for q in r)
        assert int(z['correct_arrow_pairs'])==7*ok
        if ok: assert float(z['max_baseline_shift_pt'])==float(z['max_outside_text_x_shift_pt'])==0 and float(z['max_phrase_edge_shift_pt'])<.001
        add('item-probe-'+t+'-'+m,'isolated item implications',z['pdf'],'pass' if ok else 'fail',rel(b)+'/CLICKS.tsv and PROBES.tsv '+h,f"The {t} {m} test produced {z['pages']} pages. "+why[m])
    priorrows=read(b/'PRIOR_READER_CLICKS.tsv')
    for t in TARGETS:
        r=[q for q in priorrows if q['profile']==t]
        assert len(r)==7 and all(q['pdf_sha256']==prior(t) and q['verdict']=='fail' for q in r)
        places=', '.join(dict.fromkeys(q['page'] for q in r))
        add('item-initial-'+t,'earlier numbered proof steps',t,'fail',rel(b)+'/PRIOR_READER_CLICKS.tsv '+prior(t),f"The earlier {t} reader shows the five ordinal and two choice implications in reverse order on pages {places}. The item links still follow their own numerals.")
        f=live/t/'ITEM_ARROWS.tsv'
        if not f.exists():continue
        rows=read(f);g=load(f.parent/'GATES.json')
        assert g['automatic_gate'] and g['pdf_sha256']==digest(f.parent/g['pdf'])
        assert len(rows)==7 and [(q['expected_left'],q['expected_right']) for q in rows]==PAIRS
        assert all(q['profile']==t and q['pdf_sha256']==g['pdf_sha256'] and q['source_pdf_sha256']==g['source_pdf_sha256'] and q['log_sha256']==g['original_log_sha256'] for q in rows)
        assert all(q['verdict']=='pass' and float(q['left_numeral_x_pt'])<float(q['arrow_x_pt'])<float(q['right_numeral_x_pt']) and q['left_anchor']!=q['right_anchor'] for q in rows)
        assert len(set(q[k+'_anchor'] for q in rows for k in ('left','right')))==7
        places=', '.join(dict.fromkeys(q['page'] for q in rows))
        add('item-final-'+t,'linked ordinal and choice proofs',t,'pass',rel(f)+' '+g['pdf_sha256'],f"On pages {places} of the revised {t} the seven left numerals precede their arrows. All fourteen references and both brackets of each reference point to the corresponding auxiliary item in each PDF.")
def plain(add,manual):
    b=sup/'ar-plain-axiom'
    src=read(b/'ENGLISH.tsv')
    assert len(src)==6
    for z in src:
        f=EN/z['source']
        assert digest(f)==z['sha256'] and ' '.join(r.strip()for r in f.read_text().splitlines()[int(z['start'])-1:int(z['end'])])==z['tokens']
    notes={
        'ctrl':'The baseline reverses the conjunction premises, disjunction cases and three elimination examples. Only the already enclosed proof passes.',
        'fixed':'The preliminary change fixes premise order but leaves two closing brackets in the mixed existential assumption on page 3.',
        'literal':'The comparison with a math-only assumption passes all nine tests. This isolated rewrite was excluded because the direction adjustment preserves the text.',
        'dirs':'The local Babel state puts both premise groups, the rule label, the two brackets and the superscript in their intended places, preserving the glyph inventory on all 17 pages.'}
    comp=read(b/'COMPILED.tsv')
    measures=read(b/'TRACES.tsv')
    glyphs=read(b/'COUNTS.tsv')
    crops=read(b/'CROPS.tsv')
    assert len(comp)==4 and len(measures)==36 and len(glyphs)==68 and len(crops)==12
    for q in crops:assert digest(b/q['png'])==q['sha256']
    for z in comp:
        m=z['mode'];n=int(z['pages'])
        assert n==17 and int(z['overfull'])==0
        r=[q for q in measures if q['mode']==m]
        bad=[q['rule'] for q in r if q['result']!='pass']
        assert len(r)==9 and len(bad)=={'ctrl':8,'fixed':1,'literal':0,'dirs':0}[m]
        if m=='fixed':assert bad==['exists-assumption']
        c=[q for q in glyphs if q['mode']==m]
        assert len(c)==17 and all(q['prior_glyphs']==q['trial_glyphs'] for q in c)
        assert [q['page']for q in c if q['removed'] or q['added']]==(['3'] if m=='fixed' else [])
        add('axiom-trial-'+m,'plain deduction premises',m,'fail' if bad else 'pass',rel(b)+'/TRACES.tsv, COUNTS.tsv and CROPS.tsv '+z['pdf_sha256'],notes[m],manual)
    previous=read(b/'LINKED.tsv')
    assert len(previous)==6
    for z in previous:
        t=z['target'];n=z['page']
        assert z['result']=='reversed' and digest(b/z['crop'])==z['crop_sha256'] and z['pdf_sha256']==prior(t)
        assert float(z['label_x_pt'])<min(map(float,z['upper_x_pt'].split(',')))
        add('axiom-initial-'+t+'-'+n,'earlier inference sample',t+' p. '+n,'fail',rel(b/z['crop'])+' '+z['crop_sha256'],f"On {t} physical page {n} the conjunction label starts at {z['label_x_pt']} PDF points, to the left of both reversed premises.",manual)
def inventory(b,prefix,stats):
    def rows(name):return read(b/(prefix+'_'+name+'.tsv'))
    a=rows('ARROWS');p=rows('PAGES');l=rows('LINKED');rules=rows('PREMISES')
    items=rows('ITEMS')
    assert len(items)==stats['numbered_rules']
    assert sum(z['verdict']=='finding'for z in items)==stats['misplaced_numbers']
    if items:
        assert [(v['rule'],v['item']) for v in items]==[('L','1'),('R','2')]
        for v in items:
            x=float(v['numeral_x_pt'])
            dx=x-float(v['rule_letter_x_pt'])
            assert abs(dx-float(v['origin_delta_pt']))<.002
            assert (v['verdict']=='pass')==(x>515 and dx>12)
    assert len(a)==stats['arrows']==sum(int(z['arrows']) for z in p)
    assert collections.Counter(v['kind'] for v in a)==stats['categories']
    assert [int(z['page'])for z in p]==list(range(1,stats['pages']+1))
    assert len(l)==stats['linked_pairs'] and len(rules)==stats['rule_groups']
    assert sum(z['verdict']=='finding'and z['kind']=='mathematical'for z in a)==stats['sequent_reversals']
    assert sum(z['verdict']=='finding'for z in rules)==stats['reversed_rules']
    assert sum(z['verdict']=='finding'for z in l)==stats['reversed_pairs']
    assert [int(z['page'])for z in p if z['verdict']=='finding']==stats['flagged_pages']
    assert all(z['first_destination']!=z['second_destination'] for z in l)
    return [q['arrows']for q in p],[(q['page'],q['rule'])for q in rules],[(q['pair'],q['first_destination'],q['second_destination']) for q in l],[(q['page'],q['rule'],q['item'])for q in items]
def trials(add):
    for series in ('pilot','probes'):
        b=sup/'ar-fcenter'/series
        if not (b/'RESULTS.json').exists():continue
        data=load(b/'RESULTS.json')
        pilot=series=='pilot'
        assert len(data['units'])==(19 if pilot else 22)
        all_trials=read(b/'TRIALS.tsv')
        for row in read(b/'RASTERS.tsv'):
            assert digest(b/row['image'])==row['image_sha256']
            assert data['reports'][row['target']+'_'+row['mode']]['sha256']==row['pdf_sha256']
        for t in (TARGETS[:1] if pilot else TARGETS):
            for mode in ('ctrl','fixed'):
                key=t+'_'+mode
                stat=data['reports'][key];ok=mode=='fixed'
                assert digest(b/(key+'.pdf'))==stat['sha256']
                jobs=[q for q in all_trials if q['target']==t and q['mode']==mode]
                assert len(jobs)==(1 if pilot else 2) and all(q['missing_characters']==q['overfull_boxes']=='0' and int(q['linked_pair_rewrites'])==7*(ok and not pilot) for q in jobs)
                assert [int(q['unit'].split('-')[1])for q in csv.DictReader((b/(key+'.coverage.csv')).open()) if q['event']=='include']==data['units']
                now=inventory(b,key,stat)
                assert stat['numbered_rules']==(0 if pilot else 2)
                assert stat['misplaced_numbers']==(2 if ok and not pilot else 0)
                if ok:
                    assert now==previous and stat['flagged_pages']==([] if pilot else [20])
                    assert stat['sequent_reversals']==stat['reversed_rules']==stat['reversed_pairs']==0
                else:
                    assert stat['sequent_reversals']==(378 if pilot else 396) and stat['reversed_rules']==9 and stat['reversed_pairs']==7*(not pilot)
                    previous=now
                subject=('First direction-only test' if pilot else 'Combined proof and reference test')+' '+key
                note='' if pilot else (' Both list numbers move to the left of their rules on page 20. The separate list test checks the subsequent correction.' if ok else ' Both original list numbers are on the Arabic list side.')
                add('proof-probe-'+series+'-'+key,'isolated proof order',subject,'pass' if ok and pilot else 'fail',rel(b)+'/RESULTS.json and TRIALS.tsv '+stat['sha256'],f"{subject} spans {stat['pages']} pages. Of {stat['arrows']} arrows, {stat['sequent_reversals']} have a reversed mathematical continuation. The nine premise groups have {stat['reversed_rules']} order errors. This test includes {stat['linked_pairs']} linked implications and finds {stat['reversed_pairs']} reversed."+note)
def targeted(add):
    for group,unit in [('items',698),('quantifier',87)]:
        b=sup/'ar-fcenter'/group
        if not (b/'RESULTS.json').exists():continue
        data=load(b/'RESULTS.json')
        assert data['units']==[unit]
        jobs=read(b/'TRIALS.tsv')
        for t in TARGETS:
            for mode in ([''] if group=='items' else ['ctrl','fixed']):
                k=t+('_'+mode if mode else '')
                r=data['reports'][k]
                assert digest(b/(k+'.pdf'))==r['sha256']
                trial=[q for q in jobs if q['target']==t and q.get('mode','')==mode]
                assert [q['pass']for q in trial]==['1','2']
                assert all(q['missing_characters']==q['overfull_boxes']=='0' for q in trial)
                assert trial[-1]['pdf_sha256']==r['sha256']
                assert [int(q['unit'].split('-')[1])for q in csv.DictReader((b/(k+'.coverage.csv')).open()) if q['event']=='include']==[unit]
                inv=inventory(b,k,r)
                ok=mode!='ctrl'
                assert r['flagged_pages']==([] if ok else [1])
                if group=='items':
                    assert digest(b/(k+'.png'))==trial[-1]['image_sha256']
                    assert r['arrows']==46 and r['numbered_rules']==2 and not r['misplaced_numbers']
                    assert inv[3]==[('1','L','1'),('1','R','2')]
                    margins=', '.join(q['origin_delta_pt'] for q in read(b/(k+'_ITEMS.tsv')))
                    why=f"The two numerals in the {t} list now lie to the right of their rule letters. The two horizontal distances are {margins} PDF points. All 46 arrows retain their order."
                else:
                    assert inv[1]==[('1','existential-elimination')] and r['reversed_rules']==int(not ok)
                    if ok:assert inv==previous
                    else:previous=inv
                    why=f"The {t} existential elimination test "+('places the quantified premise first and encloses the discharged assumption between matching brackets.' if ok else 'puts the quantified premise to the right of the branch with the assumption.')
                add('proof-spot-'+group+'-'+k,'numbered proofs and quantifier scope',k,'pass' if ok else 'fail',rel(b)+'/RESULTS.json and TRIALS.tsv '+r['sha256'],why)
def claims(add,manual):
    arrows(add)
    plain(add,manual)
    trials(add)
    targeted(add)
    b=D/'structure/proof_order'
    for t in TARGETS:
        f=b/(t+'.json')
        if not f.exists():continue
        report=load(f);g=load(live/t/'GATES.json')
        assert g['automatic_gate'] and digest(live/t/g['pdf'])==g['pdf_sha256']==report['pdf_sha256']
        assert report['status']=='pass' and report['before']['sha256']==prior(t) and report['after']['sha256']==report['pdf_sha256']
        assert len(report['files'])==10 and all(digest(b/k)==v for k,v in report['files'].items())
        for mode in ('before','after'):
            z=report[mode];ok=mode=='after'
            now=inventory(b,t+'_'+mode,z)
            if ok:assert now==previous and not z['flagged_pages']
            else:
                previous=now
                assert z['sequent_reversals']==(300 if t=='debug' else 431) and z['reversed_rules']==18 and z['reversed_pairs']==7
            assert z['linked_pairs']==7 and z['categories']['literal-implication']==2
            assert z['arrows']==(2173 if t=='debug' else 2495) and z['rule_groups']==29
            assert z['numbered_rules']==2 and not z['misplaced_numbers']
            title=('Revised 'if ok else 'Earlier ')+t
            add('proof-order-'+mode+'-'+t,'full inference and premise order',title,'pass'if ok else 'fail',rel(f)+' '+z['sha256'],f"{title} has {z['pages']} pages, {z['arrows']} arrows and {z['rule_groups']} measured groups of premises. Found {z['sequent_reversals']} mathematical continuations on the wrong side, {z['reversed_rules']} reversed premise groups and {z['reversed_pairs']} reversed reference pairs. Both numbered proofs leave the Arabic list labels on the right.")
if __name__=='__main__':
    seen=set()
    def add(key,kind,target,result,evidence,reason,*_):
        assert key not in seen and reason not in seen
        seen.update((key,reason));print(key,result)
    claims(add,'targeted proof check')
