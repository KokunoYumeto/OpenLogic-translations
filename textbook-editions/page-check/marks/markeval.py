# markeval.py LOG ROOT... : proofs whose mark goes to a display or list that is not the last thing in the proof (protocol of markrec.tex)
# ROOT: folders in which the files are looked for (the text between the display and \end{proof} is read there)
import sys,re,os,glob
t=open(sys.argv[1],encoding='utf-8',errors='replace').read().replace('\r','')
t=re.sub(r'(?m)^(.{79})\n',r'\1',t); P={}; M={}; D={}          # MiKTeX breaks the lines of the log at 79 characters
for k,n,m,f,ln,mode,sk,nt in re.findall(r'(MARKREC|PROOFEND|COUNT)\s*\|(\d+)\|(\d+)\|([^|]*?)\s*:(\d+)\|(h|v)\|([^|]*)\|(-?\d+)',t):
    n,m,ln=int(n),int(m),int(ln)
    if k=='PROOFEND': P[n]=(m,f,ln,mode,sk,nt)
    elif k=='MARKREC': M[n]=m
    else: D.setdefault((n,m),(f,ln))
def src(f):
    f=f.lstrip('/'); 
    for r in sys.argv[2:]:
        p=os.path.join(r,f)
        if os.path.exists(p): return open(p,encoding='utf-8',errors='replace').read().replace('\r\n','\n').split('\n')
    b=f.split('/')[-1]
    for r in sys.argv[2:]:
        g=[x for x in glob.glob(r+'/content/**/'+b,recursive=True)]
        if len(g)==1: return open(g[0],encoding='utf-8',errors='replace').read().replace('\r\n','\n').split('\n')
bad=[]; uns=[]
for n,m in M.items():
    if m==0 or n not in P: continue
    f,ln,end=P[n][1],None,P[n][2]
    d=D.get((n,m))
    if not d: uns.append((n,m,P[n])); continue
    L=src(f) if d[0]==f else None
    if L is None: uns.append((n,m,d,P[n])); continue
    h=L[d[1]-1]; k=[x.end() for x in re.finditer(r'\\\]|\\end\{[a-zA-Z*]+\}',h)]; a='\n'.join([h[k[-1]:] if k and d[1]<end else ('' if k else h)]+L[d[1]:end]); a=a.split('\\end{proof}')[0]      # what stands after the display
    a=re.sub(r'(?<!\\)%[^\n]*','',a); a=re.sub(r'\\end\{[a-zA-Z*]+\}|\\endgroup\b|\\\]|\\olref\b|[{}\s.,;:]','',a)
    if a: bad.append((n,m,f,d[1],end,a[:70]))
print('proofs %d, mark at a display or list %d, wrong place %d, not decided %d'%(len(P),sum(1 for m in M.values() if m),len(bad),len(uns)))
for b in bad[:60]: print('  WRONG proof %d: %s, mark at line %d, proof ends at line %d; after the mark: %s'%(b[0],b[2],b[3],b[4],b[5]))
for u in uns[:10]: print('  look:',u)
