# SPDX-License-Identifier: MIT
"""Check all orders of the Persian card with the two earlier local candidate cards. No publication calls."""
from itertools import permutations
from pathlib import Path
import argparse, json, shutil, tempfile
import hub_fa as h

DEST=Path('run/records/fa/hub')
NAMES=('ps','ar','fa')

def sha(p):
    return h.digest(p.read_bytes())

def source(folder,edition,fixture):
    record=h.read(folder/'VALIDATION.json')
    meta=h.read(folder/'readback_preview.json')
    assert record['base_commit']==h.BASE and record['pass'] and record['local_only']
    assert record['final_inputs'] == (edition!='fa' or not fixture)
    assert meta['mode']=='local-stage' and meta['preview_not_a_readback']
    assert (edition!='fa' or not fixture) == (not meta.get('fixture',False))
    location,=record['changed_paths']
    assert location=='catalogue/legacy/'+meta['edition']+'.json'
    assert sha(h.HUB/location)==record['card_before_sha256']
    assert sha(folder/'HUB.patch')==record['patch_sha256']
    if edition=='fa':
        assert sha(folder/'VALIDATOR_COMPATIBILITY.patch')==record['compatibility_patch_sha256']
    snapshot=folder/'check-only'
    for entry in record['offline_projection']['generated_check_only']:
        assert sha(snapshot/entry['path'])==entry['sha256']
    facts,=[x['listed'] for x in h.read(snapshot/h.RELEASES)['editions'] if x['id']==meta['edition']]
    assert facts['tag']==meta['tag']
    assert facts['date']==record['offline_projection']['stage_date']
    assert facts['assets']==[{k:v for k,v in row.items() if k!='zip_crc_ok'} for row in meta['files']]
    if not (fixture and edition=='fa'):
        for row in meta['files']:
            asset=folder.parent/'assets'/row['name']
            assert asset.stat().st_size==row['bytes'] and sha(asset)==row['sha256']
    return dict(legacy=location,id=meta['edition'],tag=meta['tag'],patch_sha256=record['patch_sha256'],
                after_sha256=record['card_after_sha256'],facts=facts,files=len(meta['files']))

def apply(root,path):
    patch=path.read_bytes()
    assert patch.count(b'diff --git ')==1
    h.command(root,'git','apply','--check','-',stdin=patch)
    h.command(root,'git','apply','-',stdin=patch)

def render(root,input):
    # Redirect only which one legacy record the offline function reads. The
    # catalogue and other records are those left by the preceding operation.
    saved=(h.ID,h.LEGACY)
    try:
        h.ID,h.LEGACY=input['id'],input['legacy']
        result=h.offline_projection(root,input['facts'])
        assert set(result['changed'])==set(h.GENERATED)
        assert not h.offline_projection(root,input['facts'],check=True)['changed']
    finally:
        h.ID,h.LEGACY=saved

def verify_projection(root,folders,source_records,order):
    for lang in order:
        info=source_records[lang]
        assert sha(root/info['legacy'])==info['after_sha256']
        ref=folders[lang]/'check-only'
        for name in (h.CAT,h.RELEASES):
            def selected(base):
                row,=[r for r in h.read(base/name)['editions'] if r['id']==info['id']]
                return row
            assert selected(root)==selected(ref)
        assert h.read(root/h.SEL)['promotions'][info['id']]==h.read(ref/h.SEL)['promotions'][info['id']]
        for name in ('README.md',*h.INDEXES):
            assert info['facts']['url'] in (root/name).read_text()
    if 'fa' in order:
        h.verify_persian(root,h.read(folders['fa']/'readback_preview.json'))

def verify(stage,fixture):
    folders={lang:Path('run/releases')/lang/'hub' for lang in NAMES}
    folders['fa']=stage
    inputs={lang:source(folders[lang],lang,fixture) for lang in NAMES}
    paths=[inputs[lang]['legacy'] for lang in NAMES]
    compat=stage/'VALIDATOR_COMPATIBILITY.patch'
    missing=['Persian publication requires the genuine anonymous release receipt']
    old_errors=h.read(stage/'VALIDATION.json')['unmodified_projection']['result']['failures']
    assert any('R11' in s for s in old_errors)
    assert len(set(paths))==3
    ar_dossier=folders['ar'].parent/'RELEASE_DOSSIER.md'
    ar_instructions=folders['ar']/'README.md'
    assert 'Apply only `hub/HUB.patch`' in ar_dossier.read_text() and 'same card in either order' in ar_dossier.read_text()
    assert 'Do not apply the base patch over another branch' in ar_instructions.read_text()
    report=dict(base=h.BASE,scope='Synthetic Persian metadata only' if fixture else 'Actual three local candidate stages',
                script_sha256=sha(Path(__file__)),adapter_sha256=sha(Path(h.__file__)),
                legacy_cards={lang:{k:v for k,v in item.items() if k!='facts'} for lang,item in inputs.items()},
                compatibility_patch_sha256=sha(compat),prior_arabic_dossier_sha256=sha(ar_dossier),
                prior_arabic_instructions_sha256=sha(ar_instructions),
                prior_arabic_scope='The existing Modern Standard card has a slot for each Arabic branch. No second patch to that shared card was applied here.',
                conducted='Sequential git apply checks, local registry assembly, staged asset selection, repeat generation and site validation after each update. Existing generated files remain comparison data only.',
                publication='NOT RUN. No live GitHub generation, upload, anonymous retrieval or deployment.',
                unmodified_errors_after_persian=old_errors,expected_public_block=missing,orders=[])
    oracle=None
    with tempfile.TemporaryDirectory(prefix='fa-combined-',dir='runtime') as d:
        root=Path(d)/'hub'
        shutil.copytree(h.HUB,root,ignore=shutil.ignore_patterns('.git'))
        h.command(root,'git','init','-q')
        assert h.validate(root)['pass']
        for order in permutations(NAMES):
            for rel in [*paths,*h.GENERATED,h.VALID]:
                shutil.copyfile(h.HUB/rel,root/rel)
            steps=[]
            for i,lang in enumerate(order,1):
                upto=order[:i]
                item=inputs[lang]
                apply(root,folders[lang]/'HUB.patch')
                assert sha(root/item['legacy'])==item['after_sha256']
                render(root,item)
                verify_projection(root,folders,inputs,upto)
                untouched=h.validate(root)
                result=dict(added=lang,legacy=True,asset_facts=True,repeat_generation=True,
                            entries_match_individual_stages=True,original_validator=untouched['pass'])
                if 'fa' in upto:
                    assert not untouched['pass'] and untouched['result']['failures']==old_errors
                    apply(root,compat)
                    local=h.validate(root,'--fa-local-preview')
                    live=h.validate(root)
                    assert local['pass'] and not live['pass'] and live['result']['failures']==missing
                    result.update(local_with_compatibility=True,missing_public_receipt_rejected=True)
                    h.command(root,'git','apply','--reverse','-',stdin=compat.read_bytes())
                    assert sha(root/h.VALID)==h.VALIDDIGEST
                else:
                    assert untouched['pass']
                steps.append(result)
            sums={rel:sha(root/rel) for rel in [*paths,*h.GENERATED]}
            if oracle is None:oracle=sums
            assert sums==oracle
            report['orders'].append(dict(order=order,steps=steps,equal_final_files=True))
            print(order,'checked',flush=True)
        apply(root,compat)
        tests=h.command(root,'node','--test','scripts/test-catalogue.mjs','scripts/test-catalogue-sources.mjs','scripts/test-modern-catalogue.mjs').decode()
        report['node_tests']={k:int(n) for k,n in h.re.findall(r'(?:#|ℹ) (tests|pass|fail|cancelled|skipped|todo) (\d+)',tests)}
        assert report['node_tests']['tests']==report['node_tests']['pass'] and not report['node_tests']['fail']
    report.update(final_sha256=oracle,local_order_check=True)
    DEST.mkdir(exist_ok=True,parents=True)
    h.write(DEST/('ORDER_FIXTURE.json' if fixture else 'ORDER.json'),report)

if __name__=='__main__':
    cli=argparse.ArgumentParser()
    cli.add_argument('--fixture',action='store_true')
    args=cli.parse_args()
    if args.fixture:
        with tempfile.TemporaryDirectory(prefix='fa-rehearsal-',dir='runtime') as d:
            h.preview('a'*40,dict(asset=h.PDF,bytes=2839282,sha256='b'*64,pages=1298,staged=True),
                      dict(asset=h.ZIP,bytes=123456,sha256='c'*64,crc_ok=True),out=d)
            verify(Path(d),True)
    else:
        verify(h.OUTPUT,False)
