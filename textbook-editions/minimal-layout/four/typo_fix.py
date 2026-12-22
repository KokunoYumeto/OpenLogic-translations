r"""typo_fix.py <lang> [--go]: spacing and quotation marks in fork2/work/<lang>/content and fork2/slc/<lang> (after the readers).
- a tie (~) at the beginning of a line, after a blank or before one prints a double space: one space is left (his own "\begin{ex} ~" stays);
- the marks “ ” ‘ ’ — – (Unicode) become ``  ''  `  '  ---  -- as he writes them; they print the same;
- "x" with straight marks becomes ``x'' as in his text (paragraph by paragraph, only where the marks pair up).
Comments, verbatim text and tikz pictures are left alone. Without --go: counts and examples only. Log: fork2/typo_<lang>.tsv."""
import os,re,sys,collections
R='F:/olp_lang_20261220/fork2/'; l=sys.argv[1]; go='--go' in sys.argv
SKIP=re.compile(r'(?<!\\)%[^\n]*|\\begin\{(verbatim|lstlisting|alltt|tikzpicture)\}.*?\\end\{\1\}|\\verb\*?([^a-zA-Z\s*]).*?\2|\\begin\{[a-zA-Z*]+\}(?:\[[^\]]*\])?[ \t]*~[ \t]*\n',re.S)
C=collections.Counter(); log=[]
def tie(m):
    a,b=m.group(1),m.group(2)      # blanks before and after the tie
    if not a and not b: return m.group(0)
    if '\n' in a: C['~ at line start']+=1; r=a
    elif '\n' in b: C['~ at line end']+=1; r=b
    elif a and re.search(r'(?:[.।:;?!]|\\item(?:\[[^\]]*\])?|\})$',m.string[:m.start()]): C['blank and ~ after a stop']+=1; r=' '
    else: C['blank beside ~']+=1; r='~'
    log.append((q,repr(m.string[max(0,m.start()-20):m.end()+15]),repr(r))); return r
def quotes(p):
    k=[m.start() for m in re.finditer(r'(?<!\\)"',p)]
    if not k: return p
    if len(k)%2: C['straight marks left (odd)']+=len(k); log.append((q,repr(p[:120]),'odd number of marks')); return p
    o=[]; e=0
    for i,x in enumerate(k):
        # an opening mark follows a blank or an opening sign, a closing one does not
        before=p[x-1] if x else ' '; opening=i%2==0
        if opening and not re.match(r'[\s(\[{~—–-]',before): C['straight marks left (unclear)']+=len(k); log.append((q,repr(p[max(0,x-40):x+40]),'unclear')); return p
        o.append(p[e:x]+("``" if opening else "''")); e=x+1
    C['straight marks changed']+=len(k); return ''.join(o)+p[e:]
UNI=[('“‘',"``\\,`"),('’”',"'\\,''"),('‘‘',"``"),('’’',"''"),('“',"``"),('”',"''"),('‘',"`"),('’',"'"),('—','---'),('–','--')]
def uni(s):
    for a,b in UNI:
        n=s.count(a)
        if n: C['Unicode '+a]+=n; s=s.replace(a,b)
    return s
# a rule or principle name written as a command: the blank after it is lost before a word, so he writes \\MP{} there
CW=re.compile(r'\\(CutCS|Cut|MP|Dual|FalseCl|FalseInt|limofsize|QR|stagesinf|stagesinex|stagescofin|stageshier|stagesacc|stagessucc|stagesord|Nec|RK|PL)(?=(?:[ \t]+|[ \t]*\n[ \t]*)(?:[^\W_]|[$(`!]|\\(?:emph|text|olref|Log|citep?|citealt)\b))')
def braces(m):
    C['blank lost after \\'+m.group(1)]+=1; log.append((q,repr(m.string[max(0,m.start()-20):m.end()+15]),'{} added')); return m.group(0)+'{}'
def run(s):
    s=uni(s); s=CW.sub(braces,s)
    s=re.sub(r'([ \t]*(?:\n[ \t]*)?)~([ \t]*(?:\n(?![ \t]*\n)[ \t]*)?)',tie,s)
    return s
def fix(t):
    # the parts to leave alone are taken out first and put back at the end
    keep=[]
    def out(m): keep.append(m.group(0)); return '\x00%d\x01'%(len(keep)-1)
    s=SKIP.sub(out,t); s=run(s); s=''.join(quotes(x) if i%2==0 else x for i,x in enumerate(re.split(r'(\n[ \t]*\n)',s)))
    while '\x00' in s: s=re.sub(r'\x00(\d+)\x01',lambda m: keep[int(m.group(1))],s)
    return s
n=0
for top in (R+'work/%s/content'%l,R+'slc/%s'%l):
    for r,_,fs in os.walk(top):
        for f in sorted(fs):
            if not f.endswith('.tex'): continue
            p=os.path.join(r,f); q=os.path.relpath(p,R).replace('\\','/'); t=open(p,encoding='utf-8',newline='').read(); assert '\x00' not in t and '\x01' not in t
            s=fix(t)
            if s!=t:
                n+=1
                N=lambda x: re.sub(r'\{\}|\\,(?=[`\'])|[\s~"`\'“”‘’—–-]','',x)
                assert N(s)==N(t),q
                if go: open(p,'w',encoding='utf-8',newline='').write(s)
open(R+'typo_%s.tsv'%l,'w',encoding='utf-8',newline='\n').write('file\tplace\tresult\n'+''.join('\t'.join(x)+'\n' for x in log))
print(l,'changed' if go else 'would change',n,'files',dict(C))
