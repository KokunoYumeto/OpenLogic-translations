r"""check_min4.py <lang> <repo>: what must be true of min/<lang> before it is committed.
- the files are those of a published edition (min/es), apart from fonts, credits and the like, which are listed;
- every relative link of README.md, INDEX.md and the textbooks' READMEs leads to a file; the release files they link to are listed once;
- no English left where the books print a word: "Fall 2025", "TODO", "Chapter", "Summary" ...; no local path, no key, no private address;
- every textbook driver names files that exist; every own text of the books is there.
Fork 2, Claude Opus 5.6 at effort max, 22 Dec 2026"""
import os,re,sys,collections
l,repo=sys.argv[1:3]; R='F:/olp_lang_20261220/'; M=R+'min/%s/'%l; bad=0
def files(d): return {os.path.relpath(os.path.join(r,f),d).replace('\\','/') for r,_,fs in os.walk(d) for f in fs}
A=files(M); B=files(R+'min/es/'); n=lambda S,x: {re.sub(r'-%s(?=[./])'%x,'-XX',p) for p in S}
a,b=n(A,l),n(B,'es'); print('files',len(A),'| not in the Spanish edition:',sorted(p for p in a-b if not p.startswith('fonts/'))[:20],'| fonts',sum(p.startswith('fonts/') for p in a-b),'| only there:',sorted(b-a)[:20])
rel=collections.Counter(); built=[]; ES=set(re.findall(r'\]\(([^)\s]+)\)',open(R+'min/es/INDEX.md',encoding='utf-8').read()))
for p in sorted(A):
    if not p.endswith('.md'): continue
    t=open(M+p,encoding='utf-8').read()
    for u in re.findall(r'\]\(([^)\s]+)\)',t)+re.findall(r'(?:src|href)="([^"]+)"',t):
        m=re.match(r'https://github\.com/KokunoYumeto/([^/]+)/releases/(?:latest/download|download/[^/]+)/(.+)',u)
        if m:
            rel[m.group(2)]+=1
            if m.group(1)!=repo: print('  other repository in',p,u); bad+=1
        elif re.match(r'[a-z]+:|#',u): pass
        elif not os.path.exists(os.path.normpath(os.path.join(M,os.path.dirname(p),u.split('#')[0]))):
            if p=='INDEX.md' and u.replace('-%s.'%l,'-es.') in ES: built.append(u)      # built files, linked as in Richard's own INDEX
            else: print('  no such file:',p,'->',u); bad+=1
    if re.search(r'KokunoYumeto/OpenLogic-(?!%s)'%re.escape(repo[len('OpenLogic-'):]),t): print('  names another edition:',p,re.findall(r'KokunoYumeto/OpenLogic-[\w-]+',t)[:4])
print('built files linked in INDEX.md as in the Spanish edition:',len(built)); print('release files linked',len(rel),sorted(rel))
E=re.compile(r'Fall 20|TODO|XXX|FIXME|\bChapter\b|\bSummary\b|\bPreface\b|\bGlossary\b|\bProblems\b|\bTextbook\b')
P=re.compile(r'[A-Z]:[\\/]Users|F:/olp|/f/olp|gh[pousr]_[A-Za-z0-9]{20}|sk-[A-Za-z0-9]{20}|@(?:proton|gmail|hotmail|outlook|live)\.')
for p in sorted(A):
    if not p.endswith(('.tex','.sty','.md','.cff','.tsv','.cfg','Makefile','latexmkrc','.txt')): continue
    t=open(M+p,encoding='utf-8',errors='replace').read()
    for m in P.finditer(t): print('  private or local:',p,repr(t[max(0,m.start()-30):m.end()+20])); bad+=1
    if p.startswith('textbooks/') and p.endswith('.tex'):
        for i,x in enumerate(t.split('\n')):
            y=re.sub(r'(?<!\\)%.*','',x); y=re.sub(r'\\[A-Za-z@]+\*?|\[[^\]]*\]|https?://\S+','',y) if not re.search('Fall 20',y) else y
            if E.search(y): print('  English?',p,i+1,x.strip()[:140])
    if p.startswith('textbooks/') and p.endswith(('-screen.tex','-print.tex','-print-cover.tex','-main.tex','-content.tex')):
        for f in re.findall(r'\\(?:input|include)\{([^}\\#]+)\}',re.sub(r'(?m)(?<!\\)%.*','',t)):
            q=os.path.join(M,os.path.dirname(p),f)
            if not any(os.path.exists(q+e) for e in ('','.tex','.sty')): print('  \\input of a missing file:',p,f)
for d in sorted({p.split('/')[1] for p in A if p.startswith('textbooks/') and p.count('/')>1}): print('  ',d,sum(p.startswith('textbooks/%s/'%d) for p in A),'files', '' if d in {q.split('/')[1] for q in B if q.count('/')>1 and q.startswith('textbooks/')} else 'NOT in es')
print('problems',bad)
