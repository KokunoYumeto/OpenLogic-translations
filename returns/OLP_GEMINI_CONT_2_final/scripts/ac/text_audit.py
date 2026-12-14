# SPDX-License-Identifier: MIT
"""Classical Arabic source comparison. Run in the parent of inputs and trees.
Read ONLY. Uses the two supplied shared scanners and the locale's coverage parser.
Computes differences per occurrence, including repeated references and labels.
"""
import argparse,csv,difflib,hashlib,json,posixpath,re,statistics,sys
from collections import Counter
from pathlib import Path as P
sys.dont_write_bytecode=True
sys.path[:0]=['inputs/tools','inputs/ar-classical/layout/ar-classical/files/tools']
import audit_edition_vs_master as structural, audit_formulas_local as formulas, update_coverage as coverage
label=re.compile(r'\\(?:ol)?label(?:\[[^\]]*\])?\s*\{[^}]*\}')
reference=re.compile(r'\\(?:[oO]lref|[cC]ref|ref|eqref|pageref|tagrefs?|hyperref|nameref)\*?(?:\[[^\]]*\])*\s*\{(?:[^{}]|\{[^{}]*\})*\}')
def clean(s):
    s=re.sub(r'(?<!\\)%.*',lambda m:' '*len(m[0]),s)
    m=re.search(r'\\begin\{document\}(.*)\\end\{document\}',s,re.S)
    return (' '*m.start(1))+m[1] if m else s
def line(s,x):
    return s.count('\n',0,x)+1
def norm(x):
    return re.sub(r'\s+','',x)
def nmath(x):
    return formulas.norm(x)
def extract(s,rx,fn):
    t=clean(s)
    return [(fn(m[0]),line(s,m.start()),s[m.start():m.end()],m.start(),m.end()) for m in rx.finditer(t)]
def gap(a,b):
    rem=Counter(y[0] for y in b)
    for x in a:
        if rem[x[0]]>0:rem[x[0]]-=1
        else: yield x
def compare(a,b):
    matcher=difflib.SequenceMatcher(a=[x[0] for x in a],b=[x[0] for x in b],autojunk=False)
    aa=[];bb=[]
    for op,i,j,k,l in matcher.get_opcodes():
        if op=='equal':continue
        aa.extend(a[i:j]);bb.extend(b[k:l])
    return list(gap(aa,bb)),list(gap(bb,aa))
def extraids(s):
    return re.findall(r'\\input(?:\s*\{([^}]*)\}|\s+([^ \n%]+))',coverage.uncomment(s))
def ids(s,f):
    result=[(x.command,x.target) for x in coverage.edges(s,f)]
    for x,y in extraids(s):
        p=x or y
        p=posixpath.normpath(posixpath.join(posixpath.dirname(f),p))
        result.append(('input',p if p.endswith('.tex') else p+'.tex'))
    return result
def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
def fmt(c):
    return ', '.join(k+'='+str(v) for k,v in sorted(c.items()))
def audit(en,ar,out,internal):
    def files(base):return {p.relative_to(base).as_posix():p for p in (base/'content').rglob('*.tex')}
    a,b=files(en),files(ar)
    if not a or not b: raise ValueError('Check content roots')
    ci={u['path']:u for u in json.loads((ar/'COVERAGE.json').read_text())['units']}
    out.mkdir(parents=True,exist_ok=True);internal.mkdir(parents=True,exist_ok=True)
    def write(file,heading,rows,where=out):
        with (where/(file+'.tsv')).open('w',encoding='utf8',newline='') as f:
            w=csv.writer(f,delimiter='\t',lineterminator='\n')
            w.writerow(heading.split());w.writerows(rows)
    entries=[];flagged=[];edge=[];book=[];deltas=[];occ=[];problems=[]
    for f in sorted(a.keys()|b.keys()):
        if f not in a or f not in b: problems.append([f,'no corresponding source']);continue
        s,t=a[f].read_text(encoding='utf-8-sig'),b[f].read_text(encoding='utf-8-sig')
        e,m=map(structural.count_struct,(s,t))
        for text,z in ((s,e),(t,m)):
            z['environments_full']=Counter(structural.ENV_RE.findall(coverage.uncomment(structural.body_only(text))))
            z['letters_ratio']=z['letters']
        entries.append((f,e,m))
        ei,mi=ids(s,f),ids(t,f)
        for cmd,target in sorted(set(ei+mi)):
            edge.append([f,cmd,target,ei.count((cmd,target)),mi.count((cmd,target)),int(target in a),int(target in b),ci.get(target,{}).get('id','')])
        book.append([f,sha(a[f]),sha(b[f]),ci.get(f,{}).get('id',''),len(ei),len(mi)])
        for kind,rx,fn in [('formula',formulas.MATH_SEG,nmath),('label',label,norm),('ref',reference,norm)]:
            x,y=[extract(z,rx,fn) for z in (s,t)]
            ed,md=compare(x,y)
            code=hashlib.sha256((' '.join(sorted(z[0] for z in x))).encode()).hexdigest()
            tc=hashlib.sha256((' '.join(sorted(z[0] for z in y))).encode()).hexdigest()
            occ.append((f,kind,len(x),len(y),len(ed),len(md),','.join(str(v[1]) for v in ed),','.join(str(v[1]) for v in md),code,tc))
            if ed or md:
                deltas.append(dict(file=f,kind=kind,en=ed,ar=md))
    med=statistics.median(m['letters']/e['letters'] for f,e,m in entries if e['letters']>=200)
    for f,e,m in entries:
        r=(m['letters']/e['letters'])/med if e['letters'] else 1
        missing=e['environments_full']-m['environments_full'];extra=m['environments_full']-e['environments_full']
        flags=[]
        if missing:flags.append('environments')
        for k in ('items','disps','fns'):
            if e[k]>m[k]:flags.append(k)
        if e['lbls']-m['lbls']:flags.append('labels')
        if e['inlines']>=10 and m['inlines']<0.85*e['inlines']:flags.append('inlines')
        if e['paras']>=4 and m['paras']<=e['paras']-2:flags.append('paras')
        if e['letters']>=300 and r<0.72:flags.append('letters')
        flagged.append([f,e['letters'],m['letters'],round(r,4),fmt(e['environments_full']),fmt(m['environments_full']),fmt(missing),fmt(extra),*[z[k] for k in ('items','disps','fns','inlines','paras') for z in (e,m)],len(e['lbls']),len(m['lbls']),','.join(sorted(e['lbls']-m['lbls'])),','.join(flags)])
    write('STRUCTURE','file en_letters ar_letters ratio_to_median en_environments ar_environments missing_env extra_env en_items ar_items en_displays ar_displays en_footnotes ar_footnotes en_inline ar_inline en_paragraphs ar_paragraphs en_labels ar_labels label_keys_absent flags',flagged)
    write('IMPORTS','file command target en_count ar_count en_exists ar_exists unit',edge)
    write('INVENTORY','file en_sha256 ar_sha256 unit en_dependencies ar_dependencies',book)
    write('IN031','file test en_total ar_total en_only ar_only en_lines ar_lines en_normalized_sha256 ar_normalized_sha256',occ)
    write('UNPAIRED','file problem',problems)
    (internal/'gaps.json').write_text(json.dumps(deltas,ensure_ascii=False,indent=1))
    summary={'english':len(a),'classical Arabic':len(b),'metadata':len(ci),'unpaired':len(problems),'median':med,'flags':dict(Counter(k for x in flagged for k in x[-1].split(',') if k)),'files_flagged':sum(bool(v[-1]) for v in flagged),'files_with_deltas':dict(Counter(x['kind'] for x in deltas)),'imports':dict(Counter(cmd for f,cmd,target,ec,mc,ea,ma,uid in edge for _ in range(ec))),'missing_import_targets':[v for v in edge if not v[-2] or not v[-3]],'missing_unit':[v[0] for v in book if not v[3]]}
    print(json.dumps(summary,indent=2))
    (out/'SUMMARY.json').write_text(json.dumps(summary,indent=2)+'\n')
if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--en',type=P,default=P('trees/en'))
    p.add_argument('--ar',type=P,default=P('work/locale/ar-classical'))
    p.add_argument('--out',type=P,default=P('run/records/ar-classical/structure/base'))
    p.add_argument('--internal',type=P,default=P('ac_temp/structure'))
    args=p.parse_args()
    audit(**vars(args))
