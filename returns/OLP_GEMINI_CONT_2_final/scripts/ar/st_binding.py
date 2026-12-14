# SPDX-License-Identifier: MIT
"""Tie each Modern Standard Arabic reader to its own LuaLaTeX recorder input set.

Use --preflight during compilation (read-only, counts only). Once pages.py
has saved each final PDF, run without arguments to bind all three targets.
The recorder lists reads, including repeats, and names files such as auxiliary
tables and font caches which the engine may rewrite. Their hashes describe
the files at the end of the pass. Build and edition manifests independently
bind the immutable source files. The three readers additionally use
BibTeX, whose direct inputs appear in the BibTeX log.
"""
from pathlib import Path
from collections import Counter
import argparse, csv, hashlib, json, re
from pages import pdfpaths

RECORDS = Path('run/records/ar')
DATA = RECORDS / 'toolchain'
RELEASE = Path('run/releases/ar')
LOCALE = Path('work/locale/ar').resolve()
EN = Path('trees/en').resolve()
RUNTIME = Path('runtime/work').resolve()
TARGETS = ('complete', 'complete_machrek', 'debug')
N = 722
if not __debug__:
    raise RuntimeError('Run without Python optimization')

def sha(path):
    with path.open('rb') as f:
        return hashlib.file_digest(f, 'sha256').hexdigest()

L, D, digest = RELEASE, DATA, sha

def load(path):
    return json.loads(path.read_bytes())

def read(path, sep='\t'):
    with path.open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter=sep))

def dump(path, columns, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('w', encoding='utf-8', newline='') as f:
        w = csv.writer(f, delimiter='\t', lineterminator='\n')
        w.writerow(columns.split())
        w.writerows(rows)

def keyed(rows, key):
    result = {r[key]:r for r in rows}
    assert len(result) == len(rows), key
    return result

def manifest(path):
    result = {}
    for line in path.read_text().splitlines():
        h, rel = line.split('  ', 1)
        name = Path(rel)
        assert re.fullmatch('[0-9a-f]{64}', h) and not name.is_absolute()
        assert '..' not in name.parts and str(name) not in result
        result[str(name)] = h
    return result

def audit_sources():
    version = load(Path('depot/en/REPO.json'))
    head = version['head_commit']
    assert head == 'a699128f273f258ed289b7219c29db3a037c4877'
    revision = ''.join('\\def\\git'+k+'{'+v+'}\n' for k,v in [
        ('AbbrevHash',head[:8]), ('Hash',head),
        ('AuthorDate',version['head_author_date'][:10]), ('Describe',head[:8])])
    coverage = load(LOCALE/'COVERAGE.json')
    assert coverage['lang'] == 'ar'
    units = keyed(coverage['units'], 'id')
    inventory = keyed(read(RECORDS/'structure/current/INVENTORY.tsv'), 'unit')
    status = keyed(read(LOCALE/'STATUS.tsv'), 'unit')
    assert len(units) == N and inventory.keys() == units.keys() == status.keys()
    assert len(keyed(coverage['units'], 'path')) == N
    assert {u['path'] for u in units.values()} == set(coverage['upstream_input_sha256'])
    for i,(uid,u) in enumerate(units.items(), 1):
        r, s = inventory[uid], status[uid]
        name = u['path']
        assert u['order'] == i and name == r['file'] == s['path'], uid
        assert name.startswith('content/') and name.endswith('.tex'), name
        assert s['state'] == 'translated' and s['english_commit'] == head[:8], name
        assert sha(LOCALE/name) == s['translation_sha256'] == r['ar_sha256'] == u['sha256'], name
        assert sha(EN/name) == s['english_sha256'] == r['en_sha256'] == coverage['upstream_input_sha256'][name], name
    vendor = keyed(read(RECORDS/'VENDOR.tsv'), 'english_file')
    for name,r in vendor.items():
        h = sha(EN/name)
        assert h == r['english_SHA256'] == sha(Path(r['shared_file'])) == r['shared_SHA256'], name
        if r['edition_file']:
            assert sha(LOCALE/r['edition_file']) == r['current_SHA256'], name
            if r['treatment']=='address removed from comment':
                assert name=='sty/bussproofs-extra.sty' and r['edition_file']=='source/'+name
                assert h==r['initial_SHA256']=='7dcbc725f91babecb177f2a7dcf9c2bd83800bd9ed30b1f8b25f4eaa9fa60fcf'
                replacement,n=re.subn(rb'(?m)^(%% Copyright \(C\) 2019 by Richard Zach) <[^<> \r\n]+@[^<> \r\n]+>(?=\r\n)',rb'\1',(EN/name).read_bytes())
                assert n==1 and replacement==(LOCALE/r['edition_file']).read_bytes()
                assert r['current_SHA256']=='b80b25c1d18a21a16d50d67dbd7385bb27fd62b69c5674adfb3cf0919d397f12'
            elif r['treatment'] != 'Arabic adapter':
                assert h == r['current_SHA256'], name
    print('Source checks:', len(units), 'Arabic units and accepted counterparts,', len(vendor), 'parent resources')
    return units, coverage['root_part_order'], vendor, revision

def check_copy(base, src, exclusions=None, standalones=None):
    initial = manifest(base/'build-input.tsv')
    generated = manifest(base/'coverage-input.sha256')
    copied = set()
    for pattern in ('content/**/*','fonts/**/*','include/**/*','photocredits/**/*','tools/**/*',
                    'open-logic-*.sty','open-logic-*.tex','open-logic-*.lua','latexmkrc','COVERAGE.json'):
        copied.update(str(q.relative_to(LOCALE)) for q in LOCALE.glob(pattern) if q.is_file())
    allowed = set()
    if exclusions is not None:
        assert base.name=='debug'
        allowed = {'open-logic-complete.tex','open-logic-complete-references.sty'}
    assert copied - allowed == initial.keys() - allowed, copied ^ initial.keys()
    for name in sorted(allowed & (copied | initial.keys())):
        initial_hash = initial.get(name)
        edition_hash = sha(LOCALE/name) if name in copied else None
        if initial_hash != edition_hash:
            exclusions.append(dict(file=name,launch_copy_sha256=initial_hash,
                                   current_edition_sha256=edition_hash,recorder_reads=0))
    # The later standalone title and empty-list amendments are restricted
    # to two subfile drivers. Compare both copies byte-for-byte to their
    # exact receipts, then require no recorder reads by a whole book.
    separate={
        'include/open-logic-chapter.tex':('65607084c7b6da0fc6feab7d64c98e62c7402783f61ac2954cf7570698c42ea5','75f04bd1a254a017e0adaaceabcad3ddebdea6581349bb1b7dfe93cbc6668b8d'),
        'include/open-logic-section.tex':('5fae6c2a12aa481415365e5e59039889580292726076d30a97d6e2fd2f0031b3','118cdbc9e0172da1af029810b5d3ecc8787a8b1bc47eb5e6a6738857a35e5732')}
    if standalones is not None and base.parent.name=='arproofs':
        for name,(old,new) in separate.items():
            if initial[name]==sha(LOCALE/name):continue
            assert initial[name]==old and sha(LOCALE/name)==new,name
            standalones.append(dict(file=name,launch_copy_sha256=old,current_edition_sha256=new,recorder_reads=0))
            allowed.add(name)
    assert set(generated) == {'COVERAGE.json','open-logic-coverage-map.tex','open-logic-coverage.sty'}
    assert set(generated) <= set(initial)
    for name,h in initial.items():
        assert h == sha(src/name), name
        if name not in allowed:
            assert sha(LOCALE/name) == h, name
        if name in generated:
            assert generated[name] == h, name
    return initial

def lines(path, draft):
    data = path.read_bytes()
    if draft:
        data = data[:data.rfind(b'\n')+1]
    else:
        assert data.endswith(b'\n'), path.name
    return data.decode('utf-8').splitlines(keepends=True)

def recorder(p, initial, vendor, revision, draft, snapshot=None):
    src = p.parent.resolve()
    raw = lines(snapshot or p.with_suffix('.fls'), draft)
    assert raw and raw[0].strip() == 'PWD '+str(src), p.name
    reads, writes = Counter(), set()
    for text in raw[1:]:
        event, name = text.rstrip('\r\n').split(' ', 1)
        path = (src/name).resolve()
        if event == 'INPUT':
            reads[path] += 1
        else:
            assert event == 'OUTPUT' and path.is_relative_to(src), name
            writes.add(path)
    if not draft:
        assert {p.resolve(), p.with_suffix('.log').resolve()} <= writes
    keys = {}
    counts = {}
    for path,n in reads.items():
        assert path.is_file(), path.name
        if path.is_relative_to(src):
            name = str(path.relative_to(src))
            if name in initial:
                scope = 'locale'
                assert path not in writes and sha(path) == initial[name], name
            elif name == '.git/gitHeadInfo.gin':
                scope = 'revision'
                assert path.read_text() == revision and path not in writes
            elif name.startswith('tex-cache/'):
                scope = 'cache'
            else:
                assert name.startswith(p.stem+'.'), name
                assert path.suffix in ('.aux','.out','.toc','.bbl','.prb','.lof','.lot','.idx','.ind','.thm','.pcr'), name
                scope = 'auxiliary'
        elif path.is_relative_to(EN):
            name = str(path.relative_to(EN))
            scope = 'accepted'
            assert not name.startswith(('content/','locale/')), name
            assert name in vendor and sha(path) == vendor[name]['english_SHA256'], name
        else:
            scope = 'font' if path.suffix.lower() in ('.ttf','.otf','.pfb','.ttc') else 'toolchain'
            if path.is_relative_to(RUNTIME):
                name = 'runtime/'+str(path.relative_to(RUNTIME))
            else:
                system = Path('/') / 'usr' / 'share'
                assert path.is_relative_to(system), path.name
                name = 'system-share/'+str(path.relative_to(system))
        key = (scope, name)
        assert key not in keys
        keys[key] = sha(path)
        counts[key] = n
    assert sum(counts.values()) == sum(reads.values()) and len(keys) == len(reads)
    return keys, counts

def font_list(p, log, keys):
    """Join final engine output fonts with recorded opens, including host fonts
    that LuaTeX can embed without adding an INPUT record."""
    paths = re.findall(r'<([^<>\n]+?\.(?:ttf|otf|pfb|ttc))>',log,re.I)
    src = p.parent.resolve()
    def file_for(scope,name):
        if scope=='locale':
            return src/name
        if name.startswith('runtime/'):
            return RUNTIME/name[8:]
        assert name.startswith('system-share/'), name
        return Path('/')/'usr'/'share'/name[13:]
    recorded = {file_for(scope,name).resolve():(scope,name)
        for scope,name in keys if scope in ('locale','font')
        and Path(name).suffix.lower() in ('.ttf','.otf','.ttc','.pfb')}
    embedded = {(src/name).resolve() for name in paths}
    assert embedded
    extra = embedded-recorded.keys()
    # Warm caches can suppress recorder opens of the original OpenType
    # outlines. The engine still prints exact file paths at PDF output.
    actual = recorded.copy()
    root = Path('/')/'usr'/'share'
    for q in extra:
        if q.is_relative_to(src/'fonts'):
            name = str(q.relative_to(src))
            assert sha(q) == sha(LOCALE/name), name
        elif q.is_relative_to(RUNTIME):
            name = 'runtime/'+str(q.relative_to(RUNTIME))
        else:
            assert q.is_relative_to(root/'fonts'), q.name
            name = 'system-share/'+str(q.relative_to(root))
        keys['engine-font',name] = sha(q)
        actual[q] = ('engine-font',name)
    metadata = []
    for q,(scope,name) in actual.items():
        assert q.is_file() and sha(q) == keys[scope,name], name
        metadata.append([scope,name,keys[scope,name],int(q in recorded),int(q in embedded)])
    return sorted(metadata)

def font_record(folder, t, fonts):
    path = folder/('ENGINE_FONTS_'+t+'.tsv')
    dump(path,'scope path sha256 recorder_input engine_output',fonts)
    return dict(engine_font_sha256=sha(path),recorder_fonts=sum(r[3] for r in fonts),
                engine_output_fonts=sum(r[4] for r in fonts),
                engine_only=[r[1] for r in fonts if not r[3]],
                opened_only=[r[1] for r in fonts if not r[4]])

def bibtex(p, keys, vendor):
    blg = p.with_suffix('.blg')
    report = blg.read_text(errors='replace')
    bibfiles = re.findall(r'^(?:The style file|Database file #\d+): ([^\n]+)$',report,re.M)
    resolved = {(p.parent/s).resolve() for s in bibfiles}
    assert resolved == {EN/'bib/open-logic.bib', EN/'bib/natbib-oup.bst'}, bibfiles
    assert ('auxiliary',p.stem+'.bbl') in keys
    for path in resolved:
        name = str(path.relative_to(EN))
        assert sha(path) == vendor[name]['english_SHA256'], name
        keys['bibtex',name] = sha(path)
    return dict(bibtex_log_sha256=sha(blg), bibtex_warnings=[
        line[9:] for line in report.splitlines() if line.startswith('Warning--')])

def events(p, base, units, roots, draft, snapshot=None):
    path = snapshot or p.with_suffix('.coverage.csv')
    rows = list(csv.DictReader(lines(path, draft)))
    starts, seen, done, headings = {}, Counter(), Counter(), set()
    for r in rows:
        uid, kind = r['unit'], r['event']
        assert uid in units and r['context'] in ('normal','added'), r
        if kind != 'retained-label':
            assert r['path'] == units[uid]['path'], r
        if kind == 'include':
            seen[uid] += 1
            starts.setdefault(uid,(r['page'],r['context']))
        elif kind == 'complete':
            done[uid] += 1
            assert done[uid] <= seen[uid], r
        elif kind == 'heading':
            assert seen[uid] > 0
            headings.add(uid)
        else:
            assert kind in ('skip-visited','retained-label','source-language-marker-as-metadata'), r
    info = dict(included=len(seen), completed=len(done), headings=len(headings),
                required_headings=sum(u['heading']!='body' for u in units.values()),
                event_counts=dict(Counter(r['event'] for r in rows)))
    if not draft:
        assert seen == done and set(seen) == set(units)
        assert {uid for uid,u in units.items() if u['heading']!='body'} <= headings
        assert [u for u in starts if u in roots] == roots
        audit = load(base/'COVERAGE_AUDIT.json')
        assert audit['status']=='PASS' and audit['job']==p.stem and not any(audit['errors'].values())
        assert audit['included_units']==audit['completed_units']==audit['recorder_units']==audit['expected_units']==N
        assert audit['heading_units']==len(headings)
        assert audit['evidence_sha256']=={'coverage_log':sha(path),'recorder':sha(p.with_suffix('.fls'))}
        info.update(audit_sha256=sha(base/'COVERAGE_AUDIT.json'),events_sha256=sha(path))
    return starts, info

def bind(t, draft, sources):
    units, roots, vendor, revision = sources
    driver = 'open-logic-'+t.replace('_','-')
    p, base, dest = pdfpaths(t)
    if not draft:
        assert p == base/'locale/ar'/(driver+'-ar.pdf')
        gates = load(dest/'GATES.json')
        assert gates['source_pdf_sha256'] == sha(p)
        assert gates['pdf_sha256'] == sha(dest/p.name)
        assert gates['audit_sha256'] == sha(dest/p.with_suffix('.olp-links.json.gz').name)
        assert gates['original_log_sha256'] == sha(p.with_suffix('.log'))
        assert gates['saved_log_sha256'] == sha(dest/p.with_suffix('.log').name)
    exclusions = []
    standalones=[]
    initial = check_copy(base, p.parent, exclusions if t=='debug' else None,standalones)
    keys, counts = recorder(p,initial,vendor,revision,draft)
    for item in standalones:
        entry=vendor[item['file']]
        assert entry['edition_file']==item['file'] and entry['initial_SHA256']==item['launch_copy_sha256']
        assert entry['current_SHA256']==item['current_edition_sha256']
        assert not any(Path(name).name==Path(item['file']).name for scope,name in keys), item['file']
    if exclusions:
        for item in exclusions:
            assert not any(Path(name).name==item['file'] for scope,name in keys), item['file']
        print('Unread complete-only files in the debug launch comparison:',exclusions)
    content = {name:h for (scope,name),h in keys.items()
               if scope=='locale' and name.startswith('content/') and name.endswith('.tex')}
    wanted = {u['path']:u['sha256'] for u in units.values()}
    assert content.items() <= wanted.items(), content.keys()-wanted.keys()
    starts,extra = {},{}
    if t=='debug':
        extra['unread_complete_only_differences'] = exclusions
    if t != 'debug':
        starts,extra = events(p, base, units, roots, draft)
    if standalones:
        extra['unread_standalone_differences']=standalones
        print(t,'standalone drivers absent from recorder:',[r['file']for r in standalones])
    print(t,'copied',len(initial),'distinct reads',len(keys),'recorded units',len(content),
          'inclusions',len(starts),'executed headings',extra.get('headings','n/a'))
    if draft:
        return
    assert ('locale',driver+'.tex') in keys and ('revision','.git/gitHeadInfo.gin') in keys
    assert ('accepted','sty/open-logic.sty') in keys
    for name in ('open-logic-complete.tex','open-logic-complete-references.sty'):
        assert (('locale',name) in keys) == (t!='debug'), (t,name)
    for required in ('open-logic-credit-field-direction.sty','open-logic-font-cache.lua',
                     'open-logic-latin-name-direction.lua','open-logic-notation-profile-ar.tex'):
        assert ('locale',required) in keys, required
    log = p.with_suffix('.log').read_text(errors='replace')
    profile = 'machrek' if t=='complete_machrek' else 'international'
    assert re.findall(r'^OL-NOTATION-PROFILE=(\w+)',log,re.M)==[profile]
    extra.update(bibtex(p,keys,vendor))
    fonts = font_list(p,log,keys)
    outlines = {name for scope,name,h,recorded,embedded in fonts if embedded}
    assert {'fonts/scheherazade-2.100/Scheherazade-Regular.ttf',
            'fonts/scheherazade-2.100/Scheherazade-Bold.ttf'} <= outlines
    assert ('fonts/OpenLogicMachrekDigits-Regular.otf' in outlines) == (t=='complete_machrek')
    extra.update(font_record(DATA,t,fonts))
    if t != 'debug':
        assert content == wanted
        assert sha(dest/'COVERAGE_AUDIT.json') == extra['audit_sha256']
        assert sha(dest/p.with_suffix('.coverage.csv').name) == extra['events_sha256']
    else:
        assert content and ('accepted','sty/open-logic-debug.sty') in keys
    initial_aux = base/'starting-aux.sha256'
    if initial_aux.exists():
        warmed = manifest(initial_aux)
        if base.parent.name=='arproofs':
            saved=Path('cp/records/ar/proof_tables')
            records=[r for r in read(saved/'INPUTS.tsv') if r['target']==t]
            assert len(records)==(6 if t=='debug' else 7)
            assert {r['auxiliary']:r['sha256'] for r in records}==warmed
            assert all(sha(saved/t/f)==v for f,v in warmed.items())
        else:
            assert set(warmed) == {p.stem+ext for ext in ('.aux','.toc','.bbl')}
        extra.update(starting_auxiliary_hashes=warmed,starting_manifest_sha256=sha(initial_aux))
    # These are launcher inputs, not engine reads. The same distinction
    # applies to bibliography data consumed by BibTeX above.
    for name in ('latexmkrc','tools/update_coverage.py','COVERAGE.json'):
        keys['build',name] = initial[name]
    ledger = DATA/('INPUT_BINDING_'+t+'.tsv')
    dump(ledger,'scope project_path_or_font sha256 recorder_reads',
         [[scope,name,h,counts.get((scope,name),0)] for (scope,name),h in sorted(keys.items())])
    report = dict(target=t, pdf_sha256=gates['pdf_sha256'], source_pdf_sha256=sha(p),
                  certificate_sha256=gates['audit_sha256'], original_log_sha256=sha(p.with_suffix('.log')),
                  recorder_sha256=sha(p.with_suffix('.fls')), input_ledger_sha256=sha(ledger),
                  build_manifest_sha256=sha(base/'build-input.tsv'), launch_inputs=len(initial),
                  coverage_preflight_sha256=sha(base/'coverage-input.sha256'),
                  build_script_sha256=sha(Path('run/scripts/ar')/('first_build.sh' if base.parent.name=='arbuilds' and t=='debug' else 'build.sh')),
                  revision_script_sha256=sha(Path('run/scripts/revision.py')),
                  status_sha256=sha(LOCALE/'STATUS.tsv'), coverage_sha256=sha(LOCALE/'COVERAGE.json'),
                  inventory_sha256=sha(RECORDS/'structure/current/INVENTORY.tsv'),
                  vendor_sha256=sha(RECORDS/'VENDOR.tsv'), notation=profile,
                  recorder_reads=sum(counts.values()), unique_recorder_files=len(counts),
                  sources_by_scope=dict(Counter(scope for scope,name in keys)),
                  recorder_units=len(content), **extra)
    (DATA/('INPUT_SUMMARY_'+t+'.json')).write_text(json.dumps(report,indent=2)+'\n')
    return content, starts

def reconcile(results, units):
    (a,ai),(b,bi),(d,_) = (results[t] for t in TARGETS)
    assert a == b and d.items() <= a.items()
    assert [(k,v[1]) for k,v in ai.items()] == [(k,v[1]) for k,v in bi.items()]
    # Debug imports the native content root only. The about page and the
    # coverage supplement are separately invoked by the two complete drivers.
    normal = {units[k]['path'] for k,v in ai.items() if v[1]=='normal'}
    expected_debug = normal - {'content/open-logic-about.tex'}
    assert expected_debug == d.keys(), expected_debug ^ d.keys()
    out = []
    for uid,u in units.items():
        name = u['path']
        out.append([uid,name,u['sha256'],'yes','yes','yes' if name in d else 'no',
                    ai[uid][0],bi[uid][0],ai[uid][1],bi[uid][1]])
    assert len(out) == len(ai) == len(bi) == len(a) == N
    dump(RELEASE/'READER_INPUTS.tsv',
         'unit file sha256 complete_recorder complete_machrek_recorder debug_recorder '
         'first_complete_printed_page first_machrek_printed_page complete_context machrek_context', out)
    print('Complete readers agree on all',N,'files. Debug omissions by complete context:',
          dict(Counter(r[8] for r in out if r[5]=='no')))

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--preflight',action='store_true',help='Read the current recorder prefixes only and write nothing')
    parser.add_argument('targets',nargs='*')
    args = parser.parse_args()
    targets = args.targets or TARGETS
    assert set(targets) <= set(TARGETS)
    sources = audit_sources()
    results = {t:bind(t,args.preflight,sources) for t in targets}
    if not args.preflight and set(targets)==set(TARGETS):
        reconcile(results,sources[0])

if __name__ == '__main__':
    main()
