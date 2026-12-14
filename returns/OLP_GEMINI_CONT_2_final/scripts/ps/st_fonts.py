# SPDX-License-Identifier: MIT
"""Bind Pashto final font objects to source files, including virtual fonts and metrics.
Run from the offline workspace with the original final XDV and FLS files intact.
The comparison ignores only the randomized six-capital PDF subset prefixes.
"""
import collections,csv,hashlib,json,re,subprocess,tempfile
from pathlib import Path
from pages import pdfpaths
from inputs import digest
import fitz,sys
from st_binding import D,L,dump,read

TEX=Path('runtime/work').resolve()
TARGETS=('basics','sets','complete','debug')
EXT=r'(?:pfb|pfa|ttf|otf|ttc|tfm|vf|map|enc)'
def base(name):
    return re.sub(r'^[A-Z]{6}\+', '',name).removesuffix('-Identity-H')
def subsets(pdf,table=None):
    with fitz.open(pdf) as doc:
        fonts={r[0]:r[3] for pg in doc for r in pg.get_fonts()}
        if table is not None:
            assert fonts.keys()==table.keys()
        out=collections.Counter()
        for n,name in fonts.items():
            data=doc.extract_font(n)[-1]
            assert data
            if table is not None:
                row=table[n]
                assert row['name']==name and row['embedded']=='yes'
                assert row['font_sha256']==hashlib.sha256(data).hexdigest()
            norm=re.sub(rb'[A-Z]{6}\+',b'PREFIX+',data)
            out[base(name),hashlib.sha256(norm).hexdigest()]+=1
        return out
def bind(target,tmp):
    pdf,work,d=pdfpaths(target)
    env=TEX/'tex-env.sh'
    xdv=pdf.with_suffix('.xdv')
    gates=json.loads((d/'GATES.json').read_text())
    assert gates['xdv_sha256']==digest(xdv) and gates['pdf_sha256']==digest(d/pdf.name)
    def tex(*args):
        return subprocess.check_output(['bash','-c','source "$1" && shift && exec "$@"','bash',env,*args],
            cwd=pdf.parent,stderr=subprocess.STDOUT,text=True,errors='replace')
    test=tmp/(target+'.pdf')
    log=tex('xdvipdfmx','-vv','-o',test,xdv.name)
    inspect(target)
    with (d/'FONTS.tsv').open() as f:
        table={int(r['object']):r for r in csv.DictReader(f,delimiter='\t')}
    assert subsets(test)==subsets(d/pdf.name,table),target
    filefor={}
    report=re.findall(r'([-.\w/]+\.(?:pfb|ttf|otf))\[([^\]]+)\]',log)
    assert collections.Counter(n for _,n in report)==collections.Counter(base(r['name']) for r in table.values())
    for raw,name in report:
        assert filefor.setdefault(name,raw)==raw
    paths=collections.defaultdict(set)
    def resolve(raw):
        p=pdf.parent/raw
        if not p.is_file():
            p=Path(tex('kpsewhich','-progname=dvipdfmx',raw).strip())
        assert p.is_file(),raw
        return p.resolve()
    source={}
    for raw in sorted(set(re.findall(r'[-.\w/]+\.'+EXT+r'\b',log,re.I))):
        p=resolve(raw)
        paths[p].add('xdvipdfmx' if '/' in raw else 'xdvipdfmx+kpsewhich')
        source[raw]=p
    for raw in set(re.findall(r'^INPUT (.+\.'+EXT+r')$',pdf.with_suffix('.fls').read_text(),re.M|re.I)):
        paths[resolve(raw)].add('XeTeX recorder')
    objects=collections.defaultdict(list)
    for num,r in table.items():
        objects[source[filefor[base(r['name'])]]].append((num,r['name']))
    rows=[]
    for p in paths:
        if p.is_relative_to(TEX/'texroot/usr/share'):
            src='supplied TeX distribution'
            rel=p.relative_to(TEX/'texroot/usr/share')
        elif p.is_relative_to(TEX/'texmf-var'):
            src='generated TeX maps'
            rel=p.relative_to(TEX/'texmf-var')
        else:
            src='Pashto source'
            rel=p.relative_to((work/'locale/ps').resolve())
            assert digest(p)==digest(Path('work/locale/ps')/rel)
        used=sorted(objects[p])
        kind={'.tfm':'metrics','.vf':'virtual font','.map':'map','.enc':'encoding'}.get(p.suffix,
            'embedded outline' if used else 'mapped outline without embedded subset')
        rows.append([target,src,str(rel),kind,p.stat().st_size,digest(p),', '.join(sorted(paths[p])),
            ','.join(str(n) for n,_ in used),','.join(name for _,name in used)])
    roman=[]
    shared=TEX/'texroot/usr/share'
    for style in ['Regular','Bold','Italic','Bold Italic']:
        a=Path(tex('fc-match','-f','%{file}','Amiri:style='+style).strip()).resolve()
        b=Path(tex('kpsewhich','Amiri-'+style.replace(' ','')+'.ttf').strip()).absolute()
        assert a.name==b.name and a.name=='Amiri-'+style.replace(' ','')+'.ttf' and digest(a)==digest(b) and b.samefile(a)
        uses=[str(p.relative_to(shared)) for p in paths if p.name==a.name]
        assert set(uses)<={str(a.relative_to(shared)),str(b.relative_to(shared))}
        roman.append([target,style,str(a.relative_to(shared)),str(b.relative_to(shared)),digest(a),digest(b),'yes' if b.samefile(a) else 'no',', '.join(uses) or 'absent from converter inputs'])
    dump(D/('AMIRI_'+target+'.tsv'),'target style fontconfig_file kpsewhich_file fontconfig_sha256 kpsewhich_sha256 same_file conversion_input',roman)
    print(target,len(rows),'files',len(table),'verified embedded subsets',flush=True)
    return sorted(rows)
def inspect(t):
 base=L/'builds'/t
 g=json.loads((base/'GATES.json').read_text())
 p=base/g['pdf']
 assert digest(p)==g['pdf_sha256']
 out=subprocess.check_output(['pdffonts',str(p)],text=True).splitlines()
 table={int(line.split()[-2]):line.split()[-5:-2] for line in out[2:]}
 rows=[]
 with fitz.open(p) as d:
  f={r[0]:r[1:] for page in d for r in page.get_fonts()}
  assert f.keys()==table.keys() and len(f)==len(out)-2
  for x in sorted(f):
   data=d.extract_font(x)[-1]
   assert data and table[x][0]=='yes'
   rows.append([x,f[x][2],f[x][0],len(data),hashlib.sha256(data).hexdigest(),*table[x]])
 dump(base/'FONTS.tsv','object name format font_bytes font_sha256 embedded subset to_unicode',rows)
 print(t,len(rows),'embedded, with Unicode map',sum(r[-1]=='yes' for r in rows))
def main():
    requested=sys.argv[1:] or TARGETS
    assert set(requested)<=set(TARGETS)
    tmpdir=Path('st_work_ps').resolve()
    tmpdir.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(dir=tmpdir) as tmp:
        new={target:bind(target,Path(tmp)) for target in requested}
    out=Path('run/records/toolchain/FONTS_ps.tsv')
    rows=[]
    for t in TARGETS:
        if t in new:
            rows.extend(new[t])
        elif out.exists():
            restored=[list(r.values()) for r in read(out) if r['target']==t]
            if restored:
                p,b,d=pdfpaths(t)
                gates=json.loads((d/'GATES.json').read_text())
                assert gates['pdf_sha256']==digest(d/p.name) and gates['xdv_sha256']==digest(p.with_suffix('.xdv'))
                assert collections.Counter(n for r in restored for n in r[-2].split(',') if n)==collections.Counter(q['object'] for q in read(d/'FONTS.tsv'))
            rows.extend(restored)
    dump(out,'target source path role bytes sha256 evidence pdf_objects pdf_names',rows)
    print(len(set(r[0] for r in rows)),'targets',len(rows),'rows',len({r[5] for r in rows}),'unique digests')
if __name__=='__main__':main()
