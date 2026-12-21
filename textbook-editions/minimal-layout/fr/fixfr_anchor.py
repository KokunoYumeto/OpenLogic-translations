r"""where each of Richard's 50 editorial notes goes in the French file: returns (line index after which to insert, how)"""
import re,json
R='F:/olp_lang_20261220/'
def nc(s): return re.sub(r'(?<!\\)%.*','',s)
def find(rel,i,en,fr):
    """en, fr: lists of lines; i: index of the note among English editorials. Returns French line index after which to insert, or ('notice',a,b) for an OLPartNotice block"""
    E=[j for j,x in enumerate(en) if re.match(r'\s*\\begin\{editorial\}',x)]; s=E[i]
    prev=[j for j in range(s) if en[j].strip() and not en[j].strip().startswith('%')]; a=en[prev[-1]].strip() if prev else ''
    m=re.match(r'\\olpart\{(\w+)\}',a)
    if m:
        for j,x in enumerate(fr):
            if re.search(r'\\begin\{OLPartNotice\}\{\\olpart\{%s\}'%m.group(1),x):
                k=next(k for k in range(j,len(fr)) if '\\end{OLPartNotice}' in fr[k]); return ('notice',j,k)
        js=[j for j,x in enumerate(fr) if re.search(r'\\olpart\{%s\}'%m.group(1),nc(x))]; assert len(js)==1,(rel,a); return js[0]
    m=re.search(r'\\olchapter\{(\w+)\}\{(\w+)\}',a)
    if m:
        js=[j for j,x in enumerate(fr) if re.search(r'\\olchapter\{%s\}\{%s\}'%(m.group(1),m.group(2)),nc(x))]; assert len(js)==1,(rel,a,js); return js[0]
    if a.startswith('\\olsection'):
        k=sum(1 for j in range(prev[-1]+1) if nc(en[j]).strip().startswith('\\olsection'))
        js=[j for j,x in enumerate(fr) if nc(x).strip().startswith('\\olsection')]; return js[k-1]
    if a=='\\begin{document}':
        js=[j for j,x in enumerate(fr) if x.strip()=='\\begin{document}']; assert len(js)==1; return js[0]
    m=re.match(r'\\end\{(\w+)\}$',a)
    if m:
        k=sum(1 for j in range(prev[-1]+1) if en[j].strip()==a)
        js=[j for j,x in enumerate(fr) if x.strip()==a]; return js[k-1]
    return ('text',a)
