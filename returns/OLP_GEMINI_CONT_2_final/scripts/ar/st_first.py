# SPDX-License-Identifier: MIT
"""Audit first-pass Modern Standard Arabic input snapshots before final convergence.
While each first pass closed, retain its named .fls, .log and any .coverage.csv
under ar_temp/binding/TARGET. This script reads the saved files while the build
copies and the first BibTeX reports are still available. No PDF gate runs here.
Only hashes of the native recorder/log, normalized recorder lines and the
selected output lines are retained in this evidence, along with the inclusion
events. The summary and ledgers stay separate from the final build checks.
"""
import re, json
from collections import Counter
from pathlib import Path
import st_binding as sb

HERE = sb.DATA/'first_pass'
SNAP = Path('ar_temp/binding')

def scrub(text):
    root = str(Path.cwd())
    host = str(Path('/')/'usr'/'share')+'/'
    text = text.replace(root+'/', 'WORKROOT/').replace(' '+host,' SYSTEM_SHARE/').replace('<'+host,'<SYSTEM_SHARE/')
    assert root not in text
    return text

def check(t, sources):
    units, roots, vendor, revision = sources
    p,base,_ = sb.pdfpaths(t)
    prefix = SNAP/t/p.name
    log = prefix.with_suffix('.log')
    recorder = prefix.with_suffix('.fls')
    initial = sb.check_copy(base,p.parent)
    keys,counts = sb.recorder(p,initial,vendor,revision,False,recorder)
    context = {}
    facts = {}
    data = log.read_text(errors='replace')
    output = re.search(r'^Output written on (\S+) \((\d+) pages?, (\d+) bytes\)\.',data,re.M)
    assert output and output[1] == p.name
    profile = 'machrek' if t=='complete_machrek' else 'international'
    assert re.findall(r'^OL-NOTATION-PROFILE=(\w+)',data,re.M) == [profile]
    assert all('OLP-CREDIT-PATCH-'+k+'=PASS' in data for k in ('LOCAL','UPSTREAM'))
    assert ('locale','fonts/OpenLogicMachrekDigits-Regular.otf') in keys if t=='complete_machrek' else ('locale','fonts/OpenLogicMachrekDigits-Regular.otf') not in keys
    for required in ('open-logic-credit-field-direction.sty','open-logic-font-cache.lua',
                     'open-logic-latin-name-direction.lua','open-logic-notation-profile-ar.tex',
                     'fonts/scheherazade-2.100/Scheherazade-Regular.ttf',
                     'fonts/scheherazade-2.100/Scheherazade-Bold.ttf'):
        assert ('locale',required) in keys, required
    assert ('accepted','sty/open-logic.sty') in keys
    assert ('revision','.git/gitHeadInfo.gin') in keys
    content = {name:h for (scope,name),h in keys.items()
               if scope=='locale' and name.startswith('content/') and name.endswith('.tex')}
    expected = {r['path']:r['sha256'] for r in units.values()}
    assert content.items() <= expected.items()
    if t != 'debug':
        cv = prefix.with_suffix('.coverage.csv')
        context,info = sb.events(p,base,units,roots,True,cv)
        assert info['included'] == info['completed'] == len(units)
        assert content==expected and [i for i in context if i in roots]==roots
        rows = sb.read(cv,',')
        def tally(kind):
            return Counter(r['unit'] for r in rows if r['event']==kind)
        assert tally('include')==tally('complete')
        assert {uid for uid,u in units.items() if u['heading']!='body'} <= tally('heading').keys()
        (HERE/cv.name).write_bytes(cv.read_bytes())
        facts.update(info, events_sha256=sb.sha(cv), root_parts=len(roots),
                     first_contexts=dict(Counter(v[1] for v in context.values())))
    else:
        assert ('accepted','sty/open-logic-debug.sty') in keys
    clean = HERE/recorder.name
    clean.write_text(scrub(recorder.read_text()))
    selected = HERE/(p.stem+'-output.txt')
    evidence = [s for s in data.splitlines() if s.startswith(('OL-NOTATION-PROFILE=','OLP-CREDIT-PATCH-','Output written on '))]
    evidence.extend(re.findall(r'<[^<>\n]+?\.(?:ttf|otf|pfb|ttc)>',data,re.I))
    selected.write_text(scrub('\n'.join(evidence)+'\n'))
    fonts = sb.font_list(p,data,keys)
    facts.update(sb.font_record(HERE,t,fonts))
    # Initial bibliography processing follows the first engine pass. The
    # generated bibliography is read by a later pass, not by this one.
    biblog = p.with_suffix('.blg')
    blg = biblog.read_text(errors='replace')
    references = re.findall(r'^(?:The style file|Database file #\d+): ([^\n]+)$',blg,re.M)
    refs = {(p.parent/name).resolve() for name in references}
    assert refs=={sb.EN/'bib/open-logic.bib',sb.EN/'bib/natbib-oup.bst'}, references
    for q in refs:
        name = str(q.relative_to(sb.EN))
        assert sb.sha(q)==vendor[name]['english_SHA256']
        keys['following-bibtex',name] = sb.sha(q)
    bib = HERE/biblog.name
    bib.write_text(scrub(blg))
    ledger = HERE/('INPUT_BINDING_'+t+'.tsv')
    sb.dump(ledger,'scope project_path_or_font sha256 recorder_reads',
            [[kind,name,'' if kind in ('auxiliary','cache') else h,counts.get((kind,name),0)]
             for (kind,name),h in sorted(keys.items())])
    facts.update(target=t, profile=profile, reported_pages=int(output[2]), reported_bytes=int(output[3]),
                 original_engine_log_sha256=sb.sha(log), selected_output_sha256=sb.sha(selected),
                 original_recorder_sha256=sb.sha(recorder), normalized_recorder_sha256=sb.sha(clean),
                 following_bibtex_sha256=sb.sha(bib), bibtex_warnings=[s[9:] for s in blg.splitlines() if s.startswith('Warning--')],
                 launch_manifest_sha256=sb.sha(base/'build-input.tsv'), copied_inputs=len(initial),
                 coverage_preflight_sha256=sb.sha(base/'coverage-input.sha256'),
                 input_ledger_sha256=sb.sha(ledger), unique_recorder_inputs=len(counts),
                 recorder_reads=sum(counts.values()), recorder_inputs_by_scope=dict(Counter(k[0] for k in counts)),
                 recorded_arabic_units=len(content))
    print(t, len(content),len(counts),facts['engine_output_fonts'],facts['engine_only'])
    return (content,context), facts

def main():
    HERE.mkdir(exist_ok=True,parents=True)
    sources=sb.audit_sources()
    results,targets={},{}
    for t in sb.TARGETS:
        results[t],targets[t]=check(t,sources)
    sb.RELEASE = HERE
    sb.reconcile(results,sources[0])
    report = dict(
        scope='First LuaLaTeX passes and subsequent initial BibTeX reads. Page counts come from the engine. Final reader acceptance requires the converged logs, PDFs and independent checks.',
        paths='WORKROOT denotes the build workspace. SYSTEM_SHARE denotes shared system resources. Recorder paths inside the project keep their original relative spelling.',
        hashes='The source, parent, engine and font hashes bind stable files verified after the first pass. Mutable auxiliary and cache files have read counts and blank hashes because later passes can rewrite them. Entries with zero recorder reads come from the engine output or the following BibTeX log.',
        font_evidence='The three engine logs report DejaVu Sans Mono by its host path. The corresponding recorder opens omit this outline file. Nine other font files in each recorder are opened without appearing in that output list.',
        debug='The native debug import reaches 688 units. The complete drivers separately import the about page and visit 33 further units in their supplement.',
        english_commit='a699128f', status_sha256=sb.sha(sb.LOCALE/'STATUS.tsv'),
        coverage_sha256=sb.sha(sb.LOCALE/'COVERAGE.json'),
        inventory_sha256=sb.sha(sb.RECORDS/'structure/current/INVENTORY.tsv'),
        parent_resources=len(sources[2]), vendor_sha256=sb.sha(sb.RECORDS/'VENDOR.tsv'),
        unit_bindings_sha256=sb.sha(HERE/'READER_INPUTS.tsv'),targets=targets)
    (HERE/'SUMMARY.json').write_text(json.dumps(report,indent=2)+'\n')
    assert not any(str(Path.cwd()) in x.read_text() for x in HERE.iterdir())

if __name__=='__main__':
    main()
