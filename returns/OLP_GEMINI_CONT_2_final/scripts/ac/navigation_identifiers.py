# SPDX-License-Identifier: MIT
"""Read the revised PDF menus and compare identifiers with the physical headings they address."""
from reader_common import BOOKS, R, paths, read, load, sha, dump
import argparse,fitz,re,tempfile
from pathlib import Path
SOURCE=Path('work/locale/ar-classical')
OUT=R/'structure/NAVIGATION_IDENTIFIERS.tsv'
FIELDS=('target pdf_sha256 section bookmark xref destination physical_page toc_line '
        'declaration_file_lines source_math fifth_argument_math printed_identifier_codepoints '
        'printed_baselines_pt menu_identifier_codepoints full_menu_title_codepoints reading')
def points(text):
    return ' '.join(f'U+{ord(g):04X}' for g in text)
def decls():
    result={}
    for n,line in enumerate((SOURCE/'open-logic-letters-ar-classical.tex').read_text().splitlines(),1):
        m=re.fullmatch(r'\\OLDeclareClassicalLetter\{([^{}]+)\}\{([^{}]+)\}\{glyph\}\{([A-Fa-f0-9]+)\}\{([^{}]+)\}',line)
        if m:result[m[1],m[2]]=(n,chr(int(m[3],16)),m[4])
    return result
def math(name):return '$'+name+'$'
def samples(sec,src):
    sets={'5.1':('Nat','Int'),'5.2':('Int','Rat'),'5.4':('Rat','Real'),'79.2':('Nat',)}
    if sec in sets:
        file='open-logic-sets-ar-classical.tex'
        lines=(SOURCE/file).read_text().splitlines()
        where=[];native=[];menu=[];forms=[]
        for word in sets[sec]:
            i=next(i for i,s in enumerate(lines)if s.strip()==r'\cs_gset:Npn \{}'.format(word))
            glyphs=re.findall(r'\\OLArabicSetGlyph\{([0-9A-F]+)\}',lines[i+1])
            assert glyphs
            native.extend(chr(int(g,16))for g in glyphs)
            menu.extend(chr(int(g,16)) if g!='0660' else chr(0x2070) for g in glyphs)
            where.append(str(i+2)); forms.append(math('\\'+word))
        assert ''.join(native)==''.join(chr(int(g,16)) for g in re.findall(r'\\OLArabicSetGlyph \{([0-9A-F]+)\}',src))
        note={'5.1':'The Arabic zero is raised above the natural set letter. The menu uses the superscript zero character and keeps the integer letter.',
              '5.2':'Both double-struck letters follow the declared integer to rational order.',
              '5.4':'The set glyphs preserve the transition from rationals to reals.',
              '79.2':'The induction heading uses the natural set including zero. A superscript zero preserves the exponent in the unstyled menu.'}
        return file+' '+','.join(where),' '.join(forms),'',''.join(native),''.join(menu),note[sec]
    keys=re.findall(r'\\OLId \{([^{}]+)\}\{([^{}]+)\}',src)
    if keys:
        data=[decls()[key]for key in keys]
        where='open-logic-letters-ar-classical.tex '+','.join(str(n)for n,_,_ in data)
        arr=[x[2]for x in data]
        fifth=' '.join(map(math,arr))
        glyphs=[x[1]for x in data]
        if sec=='30.4':
            assert arr==['s','m','n']
            return where,'-'.join(map(math,arr)),fifth,'-'.join(glyphs),'-'.join(arr),'The Arabic letters and the three searchable international names follow the same argument order, with both hyphens retained.'
        if sec=='67.1':
            assert arr==['V',r'\alpha'] and '}_{' in src
            return where,r'$V_{\alpha}$',fifth,''.join(glyphs),'V_'+glyphs[1],'The looped set letter has a lowered Greek index. The search form uses the source capital and an explicit index separator.'
        if sec in ('84.1','84.2'):
            assert arr==['C']
            return where,'$C$',fifth,glyphs[0],arr[0],('The representation heading preserves the declared international name of the function class and the following theory name.' if sec=='84.1' else 'The class of functions uses the same looped letter and searchable source capital as its preceding heading.')
        assert sec in ('42.6','42.8') and arr==[r'\alpha']
        return where,fifth,fifth,glyphs[0],glyphs[0],('The conversion identifier agrees with the declared Greek glyph.'if sec=='42.6'else'The equivalence-class heading ends with the Greek parameter declared for conversion.')
    if sec=='35.11':
        assert r'\Sigma _{\OLMathNumeral {1}}' in src
        return '',r'$\Sigma_{1}$','',chr(931)+chr(0x661),'Sigma-1','Intentional search fallback. The original spelled-out Greek name and hyphenated index identify the printed capital with lowered Arabic one.'
    ids={'36.3':'omega','42.9':'beta','42.10':'eta','43.2':'beta','43.3':'beta','43.4':'beta eta','43.5':'beta eta','52.2':'Sigma','71.5':'aleph'}
    if sec in ids:
        glyph={'beta':946,'eta':951,'omega':969,'Sigma':931,'aleph':8501}
        names=ids[sec].split()
        assert re.findall(r'\\(beta|eta|omega|Sigma|aleph)\b',src)==names
        label=''.join(chr(glyph[k])for k in names)
        note={'36.3':'The consistency qualifier appears after the hyphen and before the undecidability clause.',
              '42.9':'The reduction heading ends with its Greek letter.',
              '42.10':'The conversion heading ends with its distinct Greek letter.',
              '43.2':'A single reduction parameter precedes the parallel qualifier.',
              '43.3':'The plain reduction heading has the same single parameter as the parallel case.',
              '43.4':'Both parameters occur before the parallel qualifier in the original order.',
              '43.5':'The plain reduction heading retains both parameters in sequence.',
              '52.2':'The Greek parameter precedes the hyphen of the consistency phrase.',
              '71.5':'The set-theoretic letter appears between the fixed point terms.'}
        return '',math(''.join('\\'+k for k in names)),'',label,label,note[sec]
def collect(target):
    native,_,folder=paths(target);pdf=folder/native.name
    checked=load(folder/'OUTLINE.json')
    digest=sha(pdf)
    assert digest==checked['final_sha256']
    toc=native.with_suffix('.toc')
    assert sha(toc)==checked['toc_sha256']
    revised={int(x['bookmark']):x for x in read(folder/'OUTLINE.tsv')}
    tocdata={}
    for lno,s in enumerate(toc.read_text().splitlines(),1):
        m=re.fullmatch(r'\\contentsline \{section\}\{\\numberline \{([\d.]+)\}(.*)\}\{[\d]+\}\{([^{}]+)\}%',s)
        if m:tocdata[m[3]]=(lno,'.'.join(str(int(x))for x in m[1].split('.')),m[2])
    rows=[]
    with fitz.open(pdf)as doc:
        for i,(_,title,page,d) in enumerate(doc.get_toc(False),1):
            key=d.get('nameddest')
            if key not in tocdata:continue
            lno,sec,src=tocdata[key]
            info=samples(sec,src)
            if not info:continue
            where,form,fifth,native_name,menu,note=info
            if sec=='35.11':
                assert i not in revised and title.endswith(' '+menu)
            else:
                assert title==revised[i]['rendered_title'] and int(revised[i]['xref'])==d['xref']
                assert doc.xref_get_key(d['xref'],'Title')==('string',title)
            if sec in ('5.1','5.2','5.4'):assert title.endswith('من '+menu[:-1]+' إلى '+menu[-1])
            else:assert menu in title
            if sec=='84.1':assert title.endswith('C في Q')
            pg=doc[page-1]
            top=pg.rect.height-d['to'].y
            symbols=[(c,s['origin'][1])for b in pg.get_text('dict')['blocks']if 'lines'in b
                     for l in b['lines']for s in l['spans']if top<s['origin'][1]<top+25
                     for c in s['text'] if c in native_name]
            if sec=='35.11':
                # The section number itself includes two ones on the main baseline.
                assert [c for c,y in symbols[:2]]==[chr(0x661)]*2
                symbols=symbols[2:]
            assert ''.join(s[0]for s in symbols)==native_name,(target,sec,symbols)
            if sec in ('5.1','79.2'):assert symbols[1][1]<symbols[0][1]
            if sec in ('67.1','35.11'):assert symbols[1][1]>symbols[0][1]
            rows.append([target,digest,sec,i,d['xref'],key,page,lno,where,form,fifth,points(native_name),
                         ' '.join(f'{v:.3f}'for _,v in symbols),points(menu),points(title),note])
    assert len(rows)=={'complete':20,'debug':18}[target]
    return rows
def evidence():
    from checks import log
    import time
    ledgers=[Path('run')/name for name in ['CHECKS.tsv','CHECK_EVENTS.tsv']]
    def bound():
        a,b=([r[k]for r in read(f)]for f,k in zip(ledgers,['id','statement_id']))
        # Earlier historical statements may have several dated events.
        assert set(a)==set(b) and len(a)==len(set(a))
        assert [k for k in a if k.startswith("c2-ar-classical-headletter-")]==[k for k in b if k.startswith("c2-ar-classical-headletter-")]
        return a,b
    n,prior=bound()
    snap=[q.stat().st_size for q in ledgers]
    time.sleep(0.5)
    assert snap==[q.stat().st_size for q in ledgers],'Another writer is active'
    keys=[]
    for i,r in enumerate(read(OUT),1):
        t=r['target']
        key='headletter-'+t+'-'+r['bookmark']
        target=f"{t}, section {r['section']} on physical page {r['physical_page']}"
        why=(f"Bookmark {r['bookmark']} of the {t} reader resolves to physical page {r['physical_page']}. "
             +r['reading']+f" The identifier baselines measured from the page top in points are {r['printed_baselines_pt']}.")
        log(key,'printed identifiers and revised searchable title',target,
            f"records/ar-classical/structure/NAVIGATION_IDENTIFIERS.tsv data row {i}, PDF "+r['pdf_sha256'],why)
        keys.append('c2-ar-classical-'+key)
    latest,current=bound()
    assert current[:len(prior)]==prior and current[len(prior):]==latest[len(n):]
    assert len(set(keys))==38 and all(k in latest for k in keys) and latest[:len(n)]==n
    print(len(latest)-len(n),'entries appended, all paired')
if __name__=='__main__':
    assert __debug__
    p=argparse.ArgumentParser()
    p.add_argument('--record',action='store_true')
    p.add_argument('--events',action='store_true')
    p.add_argument('--probe',choices=BOOKS)
    a=p.parse_args()
    if a.probe:print(a.probe,len(collect(a.probe)))
    else:
        data=[r for t in BOOKS for r in collect(t)]
        if a.record:dump(OUT,FIELDS,data)
        with tempfile.TemporaryDirectory()as tmp:
            check=Path(tmp)/OUT.name
            dump(check,FIELDS,data)
            assert check.read_bytes()==OUT.read_bytes()
        print(len(data),sha(OUT))
        if a.events:evidence()

