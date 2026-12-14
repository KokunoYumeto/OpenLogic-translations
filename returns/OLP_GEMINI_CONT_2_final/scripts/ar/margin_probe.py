# SPDX-License-Identifier: MIT
"""Quantify the lag between source anchor and measured margin placement.
Run margin_trial.sh with control and shifted, then run this script. No part
of the abbreviated trial is a final reader or a visual page assessment.
Optional full-book provisional checks are independent of the controls."""
from pathlib import Path
import json, sys
from st_binding import dump, sha, DATA
from margin_check import check, position_data, LEFT, RIGHT
from margin_metrics import verify, save, verify_flow

DIR=DATA/'margin_pilot'
TEMP=Path('ar_temp/debugmargin')
JOB='open-logic-debug-ar.pdf'

def compare(pdf, previous):
    aux=pdf.with_suffix('.aux')
    metrics,points=position_data(aux)
    keys={a['key']:a['anchor'] for a in points}
    drift=0
    unknown=0
    displaced=0
    for a in points:
        name=a['key']
        if name not in previous:
            unknown+=1
        elif previous[name]!=a['anchor']:
            drift+=1
        compensated=a['x']-a['anchor']+previous.get(name,0)
        assert min(abs(compensated-x) for x in (LEFT,RIGHT))<=1, (name,a['id'],compensated)
        if min(abs(a['x']-x) for x in (LEFT,RIGHT))>1:
            displaced+=1
    return keys,[len(metrics),len(points),unknown,drift,displaced]

def probe(condition,passes):
    rows=[]
    last={}
    for i,pdf in enumerate(passes,1):
        last,stats=compare(pdf,last)
        folder=TEMP/'results'/condition/str(i)
        m=check(pdf,pdf.with_suffix('.aux'),folder)
        pairs=verify(pdf.with_suffix('.aux'),pdf,folder)
        flow=verify_flow(pdf.with_suffix('.aux'),passes[i-2].with_suffix('.aux') if i>1 else None)
        if pairs:
            save(DIR/(condition+'_'+str(i)+'_PAIRS.tsv'),pairs)
        rows.append([condition,i,m['pages'],*stats,m['wrong_side_position'],m['box_outside_sheet'],
                     m['outside_glyphs'],m['overlap'],m['unbound_or_ambiguous'],
                     len(pairs),flow['prior_offsets_verified'],flow['changed_offsets_next_pass'],m['sha256'],m['aux_sha256'],sha(pdf.with_suffix('.log'))])
        if condition=='control' and i>=2 or condition=='shifted' and i>=3:
            assert not m['flags'] and len(last)==22
    return rows

def main():
    DIR.mkdir(parents=True,exist_ok=True)
    if len(sys.argv)>1:
        n=int(sys.argv[1])
        table='BOOK_through_pass'+str(n)+'.tsv'
        rows=probe('full',[Path('ar_temp')/('pass'+str(i))/'debug'/JOB for i in range(1,n+1)])
    else:
        table='TRIALS.tsv'
        rows=[]
        for c in ('control','shifted'):
            rows.extend(probe(c,[TEMP/c/('pass'+str(i))/JOB for i in (1,2,3,4)]))
        assert rows[0][7]==22 and rows[5][7]>0
        report=dict(
            scope='Numerical controls on the first chapter with the existing margin style. No reader was changed and no visual review is claimed.',
            input_style_sha256=sha(Path('work/locale/ar/open-logic-debug-margin-flow.sty')),
            measurement='A note starts at the intended margin plus the current anchor position minus the prior horizontal position of that page key. The first pass has no prior coordinate. The calculation agrees to one scaled point on every trial note.',
            control='With the same contents length on both passes, all 22 positions are correct from pass two onward.',
            shifted='Adding one sheet before the native chapter after the first pass gives stale page keys. All 22 positions agree with the physical margins from pass three onward.',
            conclusion='Wait for stable pagination. Check each final position against the final PDF and auxiliary before accepting the diagnostic reader.')
        (DIR/'OBSERVATION.json').write_text(json.dumps(report,indent=2)+'\n')
    dump(DIR/table,'condition pass pages measured shipped no_prior_anchor changed_prior_anchor '
         'x_outside_both_margin_targets x_not_at_expected_side boxes_off_sheet glyph_origins_off_sheet '
         'intersecting_box_pairs ambiguous_or_unbound_spans preliminary_pairs preceding_vertical_offsets_verified vertical_changes_next_pass pdf_sha256 aux_sha256 log_sha256',rows)
if __name__=='__main__':
    main()
