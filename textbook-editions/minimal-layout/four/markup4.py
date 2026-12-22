r"""markup4.py <l> [root] : Richard's marks in every paragraph against the translation: quotation marks (`` and `), emphasis (\emph, {\em, \textbf, \textit, \textsc),
dots in the running text, footnotes, tokens (!!{...} by name), references and names of systems in the running text (\olref, \Log, \Rule-like commands).
Reads read_<l>/para.json (made by ratio5.py); writes read_<l>/MARKUP.md with every paragraph where a count differs. Fork 2, Claude Opus 5.6 at effort max, 22 Dec 2026"""
import re,json,sys,collections
sys.stdout.reconfigure(encoding='utf-8')
R='F:/olp_lang_20261220/fork2/'; l=sys.argv[1]
P=json.load(open(R+'read_%s/para.json'%l,encoding='utf-8'))['pairs']
def nocom(t): return re.sub(r'(?<!\\)%[^\n]*','',t)
def nomath(t):
    t=re.sub(r'\\begin\{(align|gather|equation|multline|eqnarray|prooftree|oltableau|tikzpicture|tabular|array)(\*?)\}.*?\\end\{\1\2\}',' ',t,flags=re.S)
    return re.sub(r'\\\[.*?\\\]|\\\(.*?\\\)|\$\$.*?\$\$|(?<!\\)\$(?:\\.|[^$\\])*\$',' ',t,flags=re.S)
def sig(t):
    t=nocom(t); m=nomath(t); c=collections.Counter()
    c['quotes']=len(re.findall(r'``|“',t)); c['single quotes']=len(re.findall(r'(?<!`)`(?!`)|‘',t))
    c['emph']=len(re.findall(r'\\emph\b',t)); c['em']=len(re.findall(r'\{\s*\\em\b',t))
    for k in ('textbf','textit','textsc','textsf','footnote','paragraph'): c[k]=len(re.findall(r'\\%s\b'%k,t))
    c['dots']=len(re.findall(r'\\(?:l?dots|cdots)\b',m))
    for n in re.findall(r'!!\^?a?\{([^}]*)\}',t): c['token '+n.strip()]+=1
    for n in re.findall(r'\\(?:printtoken|usetoken)\{[^}]*\}\{([^}]*)\}',t): c['token '+n.strip()]+=1
    for n in re.findall(r'\\(olref|Olref|eqref|ref|Log|Th|Lang|CutCS|Cut|RightR|LeftR|Intro|Elim|Weakening|Contraction|Exchange|cite[a-z]*|Citet?|citet?)\b',m): c['\\'+n]+=1
    return c
o=[]; K=collections.Counter()
for r in P:
    a,b=sig(r['en']),sig(r['tr']); d={k:(a[k],b[k]) for k in set(a)|set(b) if a[k]!=b[k]}
    if d:
        for k in d: K[k.split(' ')[0] if k.startswith('token') else k]+=1
        o.append((r,d))
s='\n'.join('### %s:%d (here line %d) | %s\nHIS:\n%s\nHERE:\n%s\n'%(r['path'],r['len'],r['ltr'],'; '.join('%s: his %d, here %d'%(k,*v) for k,v in sorted(d.items())),r['en'],r['tr']) for r,d in o)
open(R+'read_%s/MARKUP.md'%l,'w',encoding='utf-8',newline='\n').write(s)
print(l,'paragraphs with a difference',len(o),'of',len(P),'characters',len(s),dict(K.most_common()))
