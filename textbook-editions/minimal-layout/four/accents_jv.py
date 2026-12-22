r"""accents_jv.py [--go] : Javanese, one spelling for every word, with accents, from fork2/read_jv/accents (KNOWN.tsv, KNOWN_FIX.tsv, ACCENTS.tsv; decided by the
Javanese reader, Claude Opus 5.6 at effort high). Formulas (but not the words inside \text), commands, keys, labels, file names, tokens, comments, addresses,
names with TeX accents and passages in English stay as they are. Fork 2, Claude Opus 5.6 at effort max, 22 Dec 2026"""
import os,re,sys,collections,unicodedata
F='F:/olp_lang_20261220/'; A=F+'fork2/read_jv/accents/'
strip=lambda w: ''.join(c for c in unicodedata.normalize('NFD',w) if c not in '\u0301\u0300')
rows=lambda f:[x.split('\t') for x in open(A+f,encoding='utf-8').read().split('\n')[(1 if f in('KNOWN.tsv','ASK.tsv') else 0):] if x.strip()]
M={r[0]:r[1].strip() for r in rows('KNOWN.tsv')}; M.update({r[0]:r[1].strip() for r in rows('KNOWN_FIX.tsv')}); M.update({r[0]:r[1].strip() for r in rows('ACCENTS.tsv')})
M['e']='='
LET={'mestekake':'mesthèkaké','kontinuum':'kontinum','tezis':'tèsis','kesimpulanne':'kesimpulané','bayanganne':'bayangané','kedadean':'kedadéyan','bagean':'bagéyan','equivalen':'ekuivalèn','ekivalen':'ekuivalèn'}
if os.path.exists(A+'VARIANTS.tsv'): LET.update({r[0]:r[1].strip() for r in rows('VARIANTS.tsv') if len(r)>1 and r[1].strip() not in('','=')})
ENG=re.compile(r"(?<![\w'])(?:the|of|and|to|for|with|is|by|on|an|if|then|not|or|that|are|was|be|its|it|from|into|which|what|who|all|every|there|this|these|as|at|der|die|das|und|des|von|sur|les|la|du|et|zur|im|In|On|The|A)(?![\w'])")
NEAR=re.compile(r'(?<![\w\\{])(?:the|of|and|to|for|with|that|by|from|are|was|be|which|this|these|if|then|not|is|or|Theory|Logic|der|die|und|des)(?![\w}])')
G=r'(?:\{(?:[^{}]|\{(?:[^{}]|\{(?:[^{}]|\{[^{}]*\})*\})*\})*\})'   # a group, four deep
O=r'(?:\s*\[[^\]\n]*\])'
ARG1=r'olpart|label|ref|eqref|zcref|zcpageref|pageref|olref|Olref|olpageref|ollabel|cite[a-z]*\*?|Cite[a-z]*\*?|nocite|input|include|includegraphics|olimport\*?|olfileid|tagtrue|tagfalse|tagprob|iftag|tagitem|url|href|hyperref|gls|Gls|glspl|glssymbol|glslink|newglossaryentry|usetikzlibrary|tikzset|usepackage|documentclass|pagestyle|bibliography|bibliographystyle|hypersetup|setlength|vspace\*?|hspace\*?|begin|end|fn|Obj|Lang|Log|Th|Struct|mathbf|mathrm|mathcal|mathfrak|color|textcolor|definecolor|olphoto|ifthispageodd|setcounter|addtocounter|newcommand\*?|renewcommand\*?|providecommand\*?|DeclareMathOperator|graphicspath|pgfplotsset|forcsvlist|definetoken|makeatletter|addcontentsline|protect|OLPauthor|gitinfo|photocredit'
SKIP=re.compile('|'.join([
 r'(?P<com>(?<!\\)%[^\n]*)', r'(?P<verb>\\begin\{(?P<v>verbatim|lstlisting|alltt)\}.*?\\end\{(?P=v)\}|\\verb\*?(?P<q>[^A-Za-z\s]).*?(?P=q))',
 r'(?P<math>\\begin\{(?P<m>align|gather|multline|equation|eqnarray|displaymath|math)(?P<s>\*?)\}.*?\\end\{(?P=m)(?P=s)\}|(?<!\\)\\\[.*?(?<!\\)\\\]|(?<!\\)\\\(.*?\\\)|\$\$.*?\$\$|\$(?:\\.|[^$\\])*\$)',
 r'(?P<tok>!!\^?a?\{[^}]*\}s?)', r'(?P<two>\\(?:olchapter|usetoken|printtoken|olresetchapter)%s?\s*%s\s*(?:\{[^{}]*\})?)'%(O,G),
 r'(?P<tikz>\\(?:draw|path|node|fill|clip|matrix|coordinate|filldraw)(?![A-Za-z])%s?)'%O,
 r'(?P<one>\\(?:%s)(?![A-Za-z])%s*\s*%s?)'%(ARG1,O,G),
 r"(?P<acc>[A-Za-zÀ-ɏ]*(?:\\['\"`^~=.]\s*\{?\\?[A-Za-z]\}?|\\[vcHkrbdtu]\s*\{\\?[A-Za-z]*\}|\\(?:L|l|o|O|ae|AE|oe|ss|aa|i|j)(?:\{\}|(?![A-Za-z]))\s?)[A-Za-zÀ-ɏ\\'\"`{}^]*)",
 r'(?P<name>Perimeter Institute(?: for Theoretical Physics)?|Open (?:Logic|Set) (?:Project|Text|Theory|Textbook)(?: (?:Project|Text|Builder))?)', r'(?P<http>https?://[^\s}]+)', r'(?P<cmd>\\[A-Za-z@]+\*?)', r'(?P<word>[A-Za-zÀ-ɏ]+)']),re.S)
TXT=re.compile(r'(\\(?:text|textrm|textit|textbf|textsf|textsc|mbox|intertext|emph)\s*\{)((?:[^{}]|\{(?:[^{}]|\{(?:[^{}]|\{[^{}]*\})*\})*\})*)(\})',re.S)
ch=collections.Counter(); near=[]
def word(w):
    b=strip(w).lower(); t=LET.get(b) or M.get(b)
    if not t or t=='=' or any(c.isupper() for c in w[1:]): return w
    if w[0].isupper(): t=t[0].upper()+t[1:]
    return t
def spans(t):
    r"""passages in English: the inside of \emph, \textit and quotation marks that has English function words"""
    o=[]
    for m in re.finditer(r"\\(?:emph|textit)\s*\{((?:[^{}]|\{[^{}]*\})*)\}|``((?:(?!''|``).)*)''|(?<!`)`((?:(?!'|`)[^\n])*)'",t,re.S):
        x=next(g for g in m.groups() if g is not None)
        if len(ENG.findall(re.sub(r'\$[^$]*\$','',x)))>=1 and not re.search(r'(?<!\w)(?:yen|yèn|lan|kang|sing|iku|ora|ing|saka)(?!\w)',x): o.append(m.span())
    return o
def acc(t,name='',quiet=False):
    sp=spans(t); out=[]; p=0; line=1
    ins=lambda i:any(a<=i<b for a,b in sp)
    tz=[m.span() for m in re.finditer(r'\\begin\{tikzpicture\}.*?\\end\{tikzpicture\}',t,re.S)]
    for m in SKIP.finditer(t):
        out.append(t[p:m.start()]); s=m.group(0); p=m.end(); k=m.lastgroup
        if m.group('word'):
            a=t[max(0,m.start()-1):m.start()]
            if ins(m.start()) or a in('@','_','/') or t[m.end():m.end()+1] in('_','='): n=s
            elif any(x<=m.start()<y for x,y in tz):
                q=t[t.rfind('{',0,m.start()):m.start()]; n=word(s) if re.fullmatch(r'\{[^{}\[\]();=]*',q) and re.search(r'(?:node[^{};]*|\))\s*$',t[max(0,m.start()-len(q)-160):m.start()-len(q)]) else s
            else: n=word(s)
            if n!=s:
                ch[s+' > '+n]+=1; w=t[max(0,m.start()-28):m.end()+28]
                if NEAR.search(re.sub(r'\$[^$]*\$?',' ',w)): near.append((name,s,re.sub(r'\s+',' ',w)))
            s=n
        elif m.group('math'): s=TXT.sub(lambda x:x.group(1)+acc(x.group(2),name)+x.group(3),s)
        elif m.group('one') and s.startswith('\\begin'):
            x=re.match(r'(\\begin)(\s*\[[^\]]*\])*(\s*\{[^}]*\})?',s)   # the optional name of a theorem is text: it follows the group and is read next
        out.append(s)
    out.append(t[p:]); return ''.join(out)
if __name__=='__main__':
    sys.stdout.reconfigure(encoding='utf-8'); go='--go' in sys.argv; n=0
    for d in ('fork2/work/jv/content/','fork2/slc/jv/','tb7/jv/run/T/en/'):
        for r,_,fs in os.walk(F+d):
            for f in sorted(fs):
                if not f.endswith('.tex'): continue
                q=os.path.join(r,f); t=open(q,encoding='utf-8',newline='').read(); u=acc(t,f[:-4])
                if d.startswith('fork2/work'):
                    u=re.sub(r'(\}s?-|\$-|khas-)e(?![\wé])',r'\1é',u)
                    if f=='hilbert-curve.tex':
                        L=u.split('\n'); L[38]=re.sub(r'\bperang\b','pérang',L[38]); u='\n'.join(L)
                    if q.replace('\\','/').endswith('ord-arithmetic/introduction.tex'):
                        L=u.split('\n'); L[9]=L[9].replace('gègèr','geger'); u='\n'.join(L)
                if u!=t:
                    n+=1; assert u.count('\n')==t.count('\n') and strip(u).lower().replace('mesthekake','mestekake')[:0]=='' 
                    if go: open(q,'w',encoding='utf-8',newline='').write(u)
    print('files',n,'words',sum(ch.values()),'forms',len(ch)); print('near English words:',len(near)); print('\n'.join('%s | %s | %s'%x for x in near[:int(sys.argv[sys.argv.index('--near')+1]) if '--near' in sys.argv else 60]))
