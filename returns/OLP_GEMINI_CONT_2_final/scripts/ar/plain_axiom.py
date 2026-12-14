# SPDX-License-Identifier: MIT
"""Isolated left-to-right multi-premise proof test for Modern Standard Arabic.

Use python -B run/scripts/ar/plain_axiom.py --scratch ar_temp/axiom-test
--out ar_temp/axiom-report, with --linked pointing to the pre-fix builds
directory if available. A fresh trial reconstructs only this isolated test.
Use --existing to remeasure previously compiled trial outputs.
"""
from name_probe import BASE, project, sha, HOOK, table
from pathlib import Path
from collections import Counter
import argparse, fitz, shutil, subprocess

SHADOW=BASE/'run/records/ar/proof_tables'
STYLE='open-logic-page-layout.sty'
HELPER='open-logic-latin-name-direction.lua'
UNITS=[86,87,88,96,496,666,675,676,406]
MODES=['ctrl','fixed','literal','dirs']
RULES=Path('content/first-order-logic/natural-deduction')
MIXED=r'\AxiomC{[$\Atom{!A}{a}$]$^n$}'
MATH=r'\AxiomC{$[\Atom{!A}{a}]^n$}'
HOOK1=r'''% Bussproofs sets the antecedent with its arrow and the succedent in
% separate boxes. In tables and ordinary text, join those boxes and the
% premises left-to-right. End this scope at the completed tree.
\AddToHook{begindocument/end}{%
  \let\OLPArOldAxiom\prepAxiom
  \let\OLPArOldDisplay\DisplayProof
  \def\prepAxiom{%
    \ifnum\theLevel=0\relax
      \ifmmode\else
        \ifnum\textdirection=1\relax
          \begingroup\textdir TLT\relax
          \def\DisplayProof{\OLPArOldDisplay\endgroup\ignorespaces}%
        \fi
      \fi
    \fi
    \OLPArOldAxiom}}
'''
HOOK2=r"\makeatletter "+HOOK1.replace(r'\begingroup\textdir TLT\relax',r'\begingroup\bbl@setdirs\z@\chardef\bbl@thetextdir\z@\relax')
def style(mode):
    return (SHADOW/STYLE).read_bytes()+('' if mode=='ctrl' else HOOK2 if mode=='dirs' else HOOK1).encode()
def build(root,mode):
    assert not (root/mode).exists()
    src=project(root,mode)
    subprocess.run(['python','-B','run/scripts/revision.py',str(src)],check=True)
    subprocess.run(['bash','-ec','source runtime/work/tex-env.sh; mkdir "$1/tex-cache"; cp -a "$TEXMFCACHE/luatex-cache" "$1/tex-cache/"','probe',str(src)],check=True)
    (src/STYLE).write_bytes(style(mode))
    shutil.copyfile(SHADOW/HELPER,src/HELPER)
    if mode=='literal':
        f=src/RULES/'quantifier-rules.tex'
        assert f.read_text().count(MIXED)==1
        f.write_text(f.read_text().replace(MIXED,MATH))
    pre=(src/'open-logic-complete.tex').read_text().split(r'\begin{document}')[0]
    body=r'\begin{document}'+'\n'+r'\setcounter{chapter}{73}'+'\n'
    for unit in UNITS:
        body+=r'\olpcovload{OLP-%04d}{0}\clearpage'%unit+'\n'
    (src/'fcenter.tex').write_text(pre+body+r'\end{document}'+'\n')
    command=r'''set -euo pipefail
source runtime/work/tex-env.sh
cd "$1"
export PYTHON=python TEXMFCACHE=tex-cache PYTHONDONTWRITEBYTECODE=1 max_print_line=10000
lualatex -recorder -interaction=nonstopmode -halt-on-error -jobname=fcenter "$2\input{fcenter.tex}" > "../../fcenter.console" 2>&1
'''
    subprocess.run(['bash','-c',command,'probe',str(src),HOOK],check=True)

def glyphs(page):
    return sorted((x,y,chr(c[0])) for r in page.get_texttrace() for c in r['chars'] for x,y in [c[2]] if chr(c[0])!=' ')
def strip(page,line,lo,hi,window=1):
    return [(c,x,y) for x,y,c in glyphs(page) if abs(y-line)<window and lo<x<hi]
def sequence(row):
    return ''.join(c for c,x,y in row)
def xpos(row):
    return ', '.join(f'{x:.3f}' for c,x,y in row)
def capture(dest,name,page,rect):
    dest=dest/(name+'.png')
    assert not dest.exists()
    page.get_pixmap(matrix=fitz.Matrix(4,4),clip=fitz.Rect(*rect)).save(dest)
    return dest.name,sha(dest)

def review(root,out):
    english=BASE/'trees/en'/RULES
    sources={'propositional-rules.tex':[(19,23),(53,60),(72,76),(89,93)],'quantifier-rules.tex':[(44,49)],'derivations.tex':[(50,55)]}
    pins=[]
    for name,regions in sources.items():
        f=english/name
        for start,end in regions:
            pins.append([str(RULES/name),sha(f),start,end,' '.join(t.strip()for t in f.read_text().splitlines()[start-1:end])])
    table(out/'ENGLISH.tsv','source sha256 start end tokens',pins)
    compiled=[]; measures=[]; snapshots=[]; comparison=[]
    for mode in MODES:
        src=root/mode/'locale/ar'
        assert (src/STYLE).read_bytes()==style(mode) and sha(src/HELPER)==sha(SHADOW/HELPER)
        assert (MATH if mode=='literal' else MIXED) in (src/RULES/'quantifier-rules.tex').read_text()
        pdf=src/'fcenter.pdf'
        trial=fitz.open(pdf)
        assert len(trial)==17
        log=(root/mode/'fcenter.console').read_text()
        assert 'Output written on fcenter.pdf (17 pages' in log
        compiled.append([mode,sha(src/STYLE),sha(src/HELPER),sha(src/'fcenter.tex'),sha(src/RULES/'quantifier-rules.tex'),sha(pdf),
                         len(trial),log.count('Overfull '),trial.metadata['producer']])
        counts=[Counter(c for x,y,c in glyphs(p))for p in trial]
        if mode=='ctrl': baseline=counts
        for n,(a,b) in enumerate(zip(baseline,counts,strict=True),1):
            if mode=='fixed' and n==3:
                assert a-b==Counter('[') and b-a==Counter(']')
            else: assert a==b
            comparison.append([mode,n,sum(a.values()),sum(b.values()),''.join((a-b).elements()),''.join((b-a).elements())])
        # Reading order from sorted x rather than PDF stream order. The first
        # two page-one regions compare both 2-way and 3-way inferences.
        specs=[('and-intro',1,161,400,539,'ϕψ'),('or-elim',1,301,73,269,'ϕ∨ψχχ'),
               ('or-assumptions',1,260,73,269,'[ϕ][ψ]'),('conditional-elim',1,405,73,260,'ϕ→ψϕ'),
               ('negation-elim',1,531,73,247,'¬ϕϕ'),('exists-elim',3,316,73,244,'∃xϕ(x)χ'),
               ('exists-assumption',3,275,73,244,'[ϕ(a)]'),('prooftree-control',4,274,230,351,'ϕψ')]
        for name,n,y,l,h,expected in specs:
            row=strip(trial[n-1],y,l,h)
            reading=sequence(row)
            ok=reading==expected
            if name=='exists-assumption':
                exponent=strip(trial[n-1],271,73,244)
                assert sequence(exponent)=='n'
                ok=ok and exponent[0][1]>row[-1][1]
                reading+='  ^n @ '+xpos(exponent)
            measures.append([mode,n,name,expected,reading,xpos(row), 'pass' if ok else 'demonstrated problem'])
            assert ok==(name=='prooftree-control' or (mode!='ctrl' and not(mode=='fixed' and name=='exists-assumption'))),measures[-1]
        label,=[w for w in trial[0].get_text('words') if w[4]=='∧Intro']
        premise=strip(trial[0],161,400,539)
        assert (label[0]>premise[-1][1])==(mode!='ctrl')
        measures.append([mode,1,'and-label','right','right' if mode!='ctrl' else 'left',f'{label[0]:.3f}','pass' if mode!='ctrl' else 'demonstrated problem'])
        for label,n,area in [('binary',1,(423,135,539,187)),('ternary',1,(77,246,268,321)),('mixed',3,(78,245,244,337))]:
            pic,h=capture(out,mode+'-'+label,trial[n-1],area)
            snapshots.append([mode,n,pic,h])
        trial.close()
    table(out/'COMPILED.tsv','mode style_sha256 lua_sha256 probe_sha256 quantifiers_sha256 pdf_sha256 pages overfull engine',compiled)
    table(out/'TRACES.tsv','mode page rule expected observed x_positions_pt result',measures)
    table(out/'COUNTS.tsv','mode page prior_glyphs trial_glyphs removed added',comparison)
    table(out/'CROPS.tsv','mode page png sha256',snapshots)

def linked(folder,out):
    result=[]
    for target in ['complete','complete_machrek','debug']:
        f=folder/target/('open-logic-'+target.replace('_','-')+'-ar.pdf')
        h=sha(f)
        d=fitz.open(f)
        for n in ([91,181] if target=='debug' else [100,193]):
            p=d[n-1]
            label,=[w for w in p.get_text('words') if w[4]=='∧Intro' and w[0]>400]
            y=label[1]
            top=strip(p,y,400,539,2)
            bottom=strip(p,y+13.25,400,539,2)
            assert sequence(top) in ('ψϕ','ϕψ') and sequence(bottom)=='ϕ∧ψ'
            correct=sequence(top)=='ϕψ' and label[0]>top[-1][1]
            pic,hashpic=capture(out,target+'-'+str(n),p,(421,y-18,539,y+24))
            result.append([target,h,n,sequence(top),xpos(top),f'{label[0]:.3f}',sequence(bottom),pic,hashpic,'pass' if correct else 'reversed'])
        d.close()
    table(out/'LINKED.tsv','target pdf_sha256 page upper upper_x_pt label_x_pt lower crop crop_sha256 result',result)
    return result

if __name__=='__main__':
    a=argparse.ArgumentParser(description=__doc__)
    a.add_argument('--scratch',type=Path,required=True)
    a.add_argument('--out',type=Path,required=True)
    a.add_argument('--existing',action='store_true')
    a.add_argument('--linked',type=Path)
    a.add_argument('--linked-only',action='store_true',help='Measure only, on the supplied linked reader directory')
    o=a.parse_args()
    assert __debug__
    o.out.mkdir(parents=True,exist_ok=True)
    if not o.linked_only:
        if not o.existing:
            for mode in MODES:build(o.scratch.resolve(),mode)
        review(o.scratch,o.out)
    if o.linked:
        print([(r[0],r[2],r[-1])for r in linked(o.linked,o.out)])
