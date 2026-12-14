# SPDX-License-Identifier: MIT
"""Compare the supplied Modern Standard Arabic layout and two independently applied release paths.

Run from the restored workspace. Only the summary records persist. The supplied
migration program runs in isolated Python mode on disposable checkout copies.
"""
import csv, hashlib, json, os, re, shutil, subprocess, sys, tempfile
from collections import Counter, defaultdict
from pathlib import Path, PurePosixPath

SUBMITTED = Path('trees/ar')
SOURCE = Path('baseline/ar')
DEPOT = Path('depot/ar')
LAYOUT = Path('inputs/ar/layout')
PKG = LAYOUT/'ar'
DRIVER = LAYOUT/'apply_layout.py'
RELEASE = Path('run/releases/ar')
OUT = Path('run/records/ar/layout_ar')
ORIGINAL_REJECTS = set()
MOVE_COL = ['old_path', 'new_path', 'sha256']
CHANGE_COL = ['new_path', 'old_path', 'sha256_before', 'sha256_after', 'reason']


def require(ok, message):
    if not ok:
        raise ValueError(message)


def rows(p):
    with p.open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t'))


def write_table(p, cols, data):
    with p.open('w', encoding='utf8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=cols, delimiter='\t', lineterminator='\n')
        w.writeheader()
        w.writerows(data)


def digest(p):
    require(p.is_file() and not p.is_symlink(), 'Expected a regular file')
    with p.open('rb') as f:
        return hashlib.file_digest(f, 'sha256').hexdigest()


def hashed(b):
    return hashlib.sha256(b).hexdigest()


def name(n):
    pp = PurePosixPath(n)
    require(bool(n) and not pp.is_absolute() and '\\' not in n and
            not ({'.git', '..'} & set(pp.parts)) and pp.as_posix() == n, 'Unsafe relative name')
    return n


def index(records, key):
    result = {name(r[key]): r for r in records}
    require(len(result) == len(records), 'Duplicate manifest entry')
    return result


def manifest(p, prefix=''):
    return {k[len(prefix):]: (int(row['bytes']), row['sha256'])
            for k, row in index(rows(p), 'path').items() if k.startswith(prefix)}


def files(root):
    result = set()
    for p in root.rglob('*'):
        require(not p.is_symlink(), 'Unexpected symbolic link')
        if p.is_file():
            result.add(name(p.relative_to(root).as_posix()))
    return result


def fingerprint(data):
    # The digest commits to complete sorted paths, sizes and byte hashes.
    h = hashlib.sha256()
    for k, (size, sha) in sorted(data.items()):
        h.update(f'{k}\t{size}\t{sha}\n'.encode())
    return h.hexdigest()


def compare(root, expected):
    found = files(root)
    require(found == set(expected), f'{len(found ^ set(expected))} unmatched file paths')
    observed = {k: ((root/k).stat().st_size, digest(root/k)) for k in sorted(found)}
    bad = [k for k in observed if observed[k] != expected[k]]
    require(not bad, f'Byte or digest mismatch in {len(bad)} files')
    return dict(files=len(found), bytes=sum(size for size, _ in observed.values()),
                mismatches=0, tree_sha256=fingerprint(observed))


def recover_hunks(changed):
    groups = defaultdict(list)
    counts = Counter()
    for r in rows(PKG/'CONTENT_CHANGES.tsv'):
        match = re.search(r': (replace|delete|insert) old L(\d+)-(\d+) -> new L(\d+)-(\d+);', r['reason'])
        require(match and r['path'] in changed, 'Missing historical hunk coordinates')
        action = match[1]
        a, b, i, j = map(int, match.groups()[1:])
        x, y = [json.loads(r[k]).splitlines(True) for k in ('before', 'after')]
        require(len(x) == b-a+1 and len(y) == j-i+1, 'Wrong hunk span')
        groups[r['path']].append((a-1, b, i-1, j, x, y))
        counts[action] += 1
    require(set(groups) == {n for n, r in changed.items() if n.startswith('content/') and r['old_path'] not in (n, 'new')},
            'Incomplete content reverse map')
    recovered = {}
    crlf_changes = []
    for n, hunks in groups.items():
        initial = (PKG/'files'/n).read_bytes()
        crlf = b'\r\n' in initial
        if crlf:
            crlf_changes.append(n)
        lines = initial.replace(b'\r\n', b'\n').decode('utf8').splitlines(True)
        for a, b, i, j, x, y in reversed(hunks):
            require(lines[i:j] == y, 'Historical target hunk mismatch')
            lines[i:j] = x
        before = ''.join(lines).encode()
        if hashed(before)!=changed[n]['sha256_before']:
            before=before.replace(b'\n',b'\r\n')
        require(hashed(before)==changed[n]['sha256_before'], 'Historical source hash mismatch '+n)
        for a, b, i, j, x, y in reversed(hunks):
            require(lines[a:b] == x, 'Historical origin hunk mismatch')
            lines[a:b] = y
        replay = ''.join(lines).encode()
        if crlf:
            replay=b''.join(t.replace(b'\n',b'\r\n') if dst.endswith(b'\r\n') else t for dst,t in zip(initial.splitlines(True),replay.splitlines(True),strict=True))
        require(replay == initial, 'Historical forward replay mismatch')
        recovered[n] = before
    return recovered, dict(counts), crlf_changes


def copy_checked(src,dst):
    # Only immutable, unmanaged regular files may share storage in temporary checkouts.
    if Path(src).stat().st_size>=1<<20 and str(Path(src).relative_to(SOURCE)) in immutable:
        return os.link(src,dst)
    return shutil.copyfile(src,dst)
immutable=set()

def historical_tree(root, base, moves, changed, before, inventory):
    # Build the exact old content names from verified post-migration destinations.
    # Content and support inputs are checked against all original preimage digests.
    retained = set(base) - moves.keys() - changed.keys()
    for n in sorted(retained):
        p = root/n
        p.parent.mkdir(parents=True, exist_ok=True)
        copy_checked(SOURCE/n,p)
    for n, r in (moves | changed).items():
        if r['old_path'] == 'new':
            continue
        p = root/name(r['old_path'])
        require(not p.exists(), 'Duplicate historical origin')
        p.parent.mkdir(parents=True, exist_ok=True)
        if n in before:
            p.write_bytes(before[n])
        else:
            copy_checked(SOURCE/n,p)
    require(files(root) == {r['old_path'] for n, r in inventory.items() if n in base},
            'Historical input names differ from inventory')


def run_driver(tree, package_root, check, fail_at=None):
    cmd = [sys.executable, '-I', '-B', str(DRIVER), str(tree), 'ar',
           '--packages', str(package_root)]
    if check:
        cmd.append('--check')
    env = {k: v for k, v in os.environ.items() if not k.startswith('GIT_')}
    env['GIT_CEILING_DIRECTORIES'] = str(tree.parent.resolve())
    run = subprocess.run(cmd, capture_output=True, text=True, env=env)
    if fail_at is not None:
        require(run.returncode == 2 and 'SHA-256 mismatch:' in run.stderr and
                fail_at in run.stderr, 'Original package did not reject the expected preimage '+fail_at+' '+run.stderr[:350])
        return {'detected': 'historical support file hash mismatch', 'input': fail_at, 'exit_code': 2}
    require(run.returncode == 0, 'Migration program failed')
    report = json.loads(run.stdout)
    require(report['preflight'] == 'pass' and report['applied'] == (not check), 'Unexpected migration report')
    if not check:
        require(report['postflight'] == 'pass', 'Postflight failed')
    return report


def apply_package(tree, package_root, moves, changed, sources):
    package = package_root/'ar'
    package.mkdir(parents=True)
    shutil.copyfile(PKG/'SOURCES.json', package/'SOURCES.json')
    write_table(package/'MOVES.tsv', MOVE_COL, [moves[n] for n in sorted(moves)])
    write_table(package/'CHANGED.tsv', CHANGE_COL, [changed[n] for n in sorted(changed)])
    require(set(sources) == set(changed), 'Inconsistent overlay payload')
    for n, src in sources.items():
        p = package/'files'/name(n)
        p.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(src, p)
    dry = run_driver(tree, package_root, True)
    applied = run_driver(tree, package_root, False)
    require(all(r['moves'] == len(moves) and r['changed'] == len(changed) for r in (dry, applied)),
            'Wrong number of migration operations')
    return {'check': dry, 'apply': applied, 'moves_sha256': digest(package/'MOVES.tsv'),
            'changed_sha256': digest(package/'CHANGED.tsv')}


def exclude(tree, rejected, final):
    for n, r in rejected.items():
        p = tree/n
        require(digest(p) == r['sha256_before'] and n not in final, 'Unexpected archive state')
        p.unlink()
    return compare(tree, final)


def main():
    submitted = manifest(DEPOT/'FILE_LIST.tsv', 'repo/')
    base = submitted.copy()
    for item in rows(Path('run/records/ar/MIGRATION.tsv')):
        n, dest = item['staged'], item['destination']
        require(base.pop(n)[1]==item['input_sha256'] and dest not in base, 'Bad inherited precursor '+dest)
        base[dest]=((SOURCE/dest).stat().st_size,item['prepared_sha256'])
    final = manifest(RELEASE/'FILE_LIST.tsv')
    delta = index(rows(RELEASE/'REPO_DELTA.tsv'), 'path')
    moves = index(rows(PKG/'MOVES.tsv'), 'new_path')
    changed = index(rows(PKG/'CHANGED.tsv'), 'new_path')
    inventory = index(rows(PKG/'INVENTORY.tsv'), 'new_path')
    require(not (moves.keys() & changed.keys()), 'Overlapping package destinations')
    require(json.loads((PKG/'SOURCES.json').read_text())['external_prefixes'] == [], 'Unexpected external source')
    target = moves.keys() | changed.keys()
    old_missing = set(inventory) - base.keys()
    additions = {n for n, r in changed.items() if r['old_path'] == 'new'}
    require(not old_missing,'Unexplained historical inventory difference')
    require(set(base) == (set(inventory) - old_missing) | additions, 'Unmatched historical inventory')
    require(files(PKG/'files') == set(changed), 'Supplied package file set mismatch')
    receipt = json.loads(Path('inputs/ar/FRESH_APPLY_RECEIPT.json').read_text())
    require((len(moves), len(changed)) == (receipt['apply']['moves'], receipt['apply']['changed']),
            'Historical counts do not match receipt')
    for n, r in moves.items():
        require(base[n][1] == r['sha256'], 'Moved destination differs from supplied manifest')
    for n, r in changed.items():
        require(base[n][1] == digest(PKG/'files'/n) == r['sha256_after'], 'Supplied content hash mismatch')

    # Distinguish interrupted migration steps from edits on the canonical tree.
    require(set(delta) == {n for n in submitted.keys() | final.keys() if submitted.get(n)!=final.get(n)}, 'Incomplete release delta')
    require(files(RELEASE/'repo') == {n for n in delta if n in final}, 'Unexpected payload set')
    for n,r in delta.items():
        require((submitted[n][1] if n in submitted else '')==r['sha256_before'],'Submitted hash differs')
        if n in final:
            require(final[n][1]==digest(RELEASE/'repo'/n)==r['sha256_after'],'Payload mismatch')
    reject = {n: dict(sha256_before=base[n][1]) for n in base.keys()-final.keys()}
    edit={}
    for n in sorted(final):
        if base.get(n)==final[n]:continue
        require(n in delta,'Change missing from supplied replay '+n)
        edit[n]=dict(sha256_before=base[n][1] if n in base else '',sha256_after=final[n][1],reason=delta[n]['reason'])
    before, counts, crlf_changes = recover_hunks(changed)
    require(sum(counts.values()) == receipt['content_change_hunks'], 'Historical hunk count mismatch')
    from old_support import support
    old_files,evidence=support()
    require(len(old_files)==16 and len(before)==591 and not old_files.keys() & before.keys(), 'Invalid support reconstruction')
    require({n for n,r in changed.items() if r['old_path']!='new'}==before.keys()|old_files.keys(), 'Incomplete precursor set')
    require(all(hashed(b)==changed[n]['sha256_before'] for n,b in old_files.items()),'Wrong support preimage')
    supplied=changed
    origin = {n: PKG/'files'/n for n in supplied}
    updates = {n: dict(new_path=n, old_path=(n if n in base else 'new'), sha256_before=r['sha256_before'],
                       sha256_after=r['sha256_after'], reason=r['reason']) for n, r in edit.items()}
    payload = {n: RELEASE/'repo'/n for n in edit}
    space = shutil.disk_usage(Path.cwd()).free
    required = sum(v[0] for v in base.values()) + sum(p.stat().st_size for p in origin.values()) + \
               sum(p.stat().st_size for p in payload.values()) + (96 << 20)
    print('Available disk bytes', space, 'estimated working allowance', required, flush=True)
    require(space > required, 'Insufficient temporary storage')
    report = {'edition':'ar', 'base_commit':json.loads((DEPOT/'REPO.json').read_text())['head_commit'],
              'inputs':{str(p):digest(p) for p in (DRIVER, PKG/'SOURCES.json', PKG/'MOVES.tsv',
                  PKG/'CHANGED.tsv', PKG/'CONTENT_CHANGES.tsv', PKG/'INVENTORY.tsv',
                  DEPOT/'FILE_LIST.tsv', RELEASE/'FILE_LIST.tsv', RELEASE/'REPO_DELTA.tsv')},
              'submitted':compare(SUBMITTED,submitted), 'base':compare(SOURCE, base), 'legacy_inventory_absent':sorted(old_missing),
              'crlf_payloads':crlf_changes, 'original_hunks':counts, 'exact_content_preimages':len(before),
              'original_additions':len(additions), 'exact_support_preimages':len(old_files),'rebound_support_preimages':0,
              'matched_layout_destinations':len(target), 'release_modifications':len(edit),
              'former_moves_changed':len(set(edit) & set(moves)),
              'former_payloads_changed':len(set(edit) & set(changed)),
              'additional_in_place_changes':len(set(edit)-target), 'separate_archive_exclusions':len(reject)}
    immutable.update(set(base)-target-edit.keys()-reject.keys())
    # Route one starts directly with a fresh copy of the verified repository.
    with tempfile.TemporaryDirectory(prefix='ar-overlay-', dir='.') as td:
        root = Path(td)
        checkout = root/'checkout'
        shutil.copytree(SOURCE, checkout,copy_function=copy_checked)
        require(compare(checkout, base) == report['base'], 'Fresh post-layout copy mismatch')
        report['post_layout_overlay'] = apply_package(checkout, root/'packages', {}, updates, payload)
        report['post_layout_result'] = exclude(checkout, reject, final)
    # Route two exercises actual historical move paths, including the README
    # name exchange. No new bytes are invented for missing old support files.
    for refresh in (False, True):
        with tempfile.TemporaryDirectory(prefix='ar-layout-', dir='.') as td:
            root = Path(td)
            checkout = root/'checkout'
            historical_tree(checkout, base, moves, changed, before|old_files, inventory)
            if not refresh:
                report['unmodified_historical_preflight'] = run_driver(checkout, LAYOUT, True)
                report['unmodified_historical_apply'] = run_driver(checkout, LAYOUT, False)
                report['historical_result'] = compare(checkout, base)
            else:
                remaining = {n:r for n, r in moves.items() if n not in edit}
                updated = supplied.copy()
                for n, r in updates.items():
                    # A changed historical destination still consumes its
                    # original old-path bytes, even if it was once a move.
                    q = supplied.get(n) or moves.get(n) or r
                    updated[n] = dict(r, old_path=q['old_path'], sha256_before=(
                        q['sha256'] if n in moves else q['sha256_before']))
                report['updated_layout'] = apply_package(checkout, root/'packages', remaining, updated, origin | payload)
                report['updated_layout_result'] = exclude(checkout, reject, final)
    require(report['base'] == report['historical_result'] and
            report['post_layout_result'] == report['updated_layout_result'], 'Route disagreement')
    report['result'] = 'pass'
    OUT.mkdir(exist_ok=True, parents=True)
    write_table(OUT/'RECOVERED_SUPPORT.tsv', ['path','preimage','sha256','evidence'], [
        dict(path=n,preimage=changed[n]['old_path'],sha256=hashed(old_files[n]),evidence=evidence[n])
        for n in sorted(old_files)])
    (OUT/'SUMMARY.json').write_text(json.dumps(report, indent=2, sort_keys=True)+'\n', encoding='utf8')
    print('Verified', len(final), 'files through both release paths.', flush=True)


if __name__ == '__main__':
    main()
