r"""mr_oblique.py [--go]: Marathi: a token before a case ending or postposition stands in its oblique form with the ending attached:
!!{formula}s चा -> \printtoken{oblique plural}{formula}चा ("सूत्रे चा" becomes "सूत्रांचा"), as the chapters write it in 840 other places. Without --go it only lists.
After tb7/mr/OPEN_TOKEN_FORMS.tsv (helper A, Claude Opus 5.6 at effort max). Fork 2, Claude Opus 5.6 at effort max, 22 Dec 2026"""
import re,sys,glob,collections
sys.stdout.reconfigure(encoding='utf-8'); go='--go' in sys.argv; B='F:/olp_lang_20261220/'
CASE='चा|ची|चे|च्या|ला|ना|ने|नी|मध्ये|मधील|मधला|मधली|मधले|मधल्या|मधून|साठी|वरील|वरून|पासून|द्वारे|शी|हून|पर्यंत|विषयी|खालील|सह|प्रमाणे|नुसार|पेक्षा|पैकी|बद्दल|मुळे|करिता|सारखे|सारखी|सारखा|सारख्या|बरोबर|विरुद्ध|शिवाय|ऐवजी|जवळ|कडे|कडून|कडील|संबंधी|विना|वर|खाली|त'
TAIL='(?:चा|ची|चे|च्या|च|ही|सुद्धा|देखील|चाच|चीच|चेच|च्याच|चही)?'
RX=re.compile(r'!!\^?a?\{([^}]*)\}(s?)((?:[ \n~]|%\n)+)(?!नाही)((?:'+CASE+')'+TAIL+r')(?![\u0900-\u097F\u200c\u200d])([ ]?)')
AT=re.compile(r'!!\^?a?\{([^}]*)\}(s?)((?:'+CASE+')'+TAIL+r')(?![\u0900-\u097F\u200c\u200d])')
conf=open(B+'min/mr/open-logic-config.sty',encoding='utf-8').read(); OB=dict(re.findall(r'\\definetoken\{oblique\}\{([^}]*)\}\{([^}]*)\}',conf)); OP=dict(re.findall(r'\\definetoken\{oblique plural\}\{([^}]*)\}\{([^}]*)\}',conf)); D=dict((k,(a,b)) for k,a,b in re.findall(r'\\settexttoken\{([^}]*)\}\{([^}]*)\}\{([^}]*)\}',conf))
ADV=[('tableaux.tex','वर लिहा')]      # an adverb, not a postposition: "write ... on top"
n=collections.Counter(); miss=collections.Counter(); out=[]; at=[]
F=glob.glob(B+'fork2/work/mr/content/**/*.tex',recursive=True)+glob.glob(B+'fork2/slc/mr/*.tex')+glob.glob(B+'tb7/mr/run/T/en/*.tex')
for f in F:
    b=open(f,encoding='utf-8',newline='').read(); k=f.replace('\\','/').split('/content/')[-1] if '/content/' in f.replace('\\','/') else f.replace('\\','/').split('/olp_lang_20261220/')[1]
    def one(m):
        t,s,ws,p,sp=m.groups(); t=re.sub(r'\s+',' ',t)
        if any(k.endswith(a) and b[m.start(4):].startswith(c) for a,c in ADV): n['adverb left']+=1; return m.group(0)
        if b.rfind('\n',0,m.start())>=0 and '%' in re.sub(r'\\%','',b[b.rfind('\n',0,m.start())+1:m.start()]): n['in a comment']+=1; return m.group(0)
        if t=='height' and not s: r='!!{height}'+p
        elif t not in OB: miss[t]+=1
        q=p
        if s: q=re.sub(r'^ला','ना',re.sub(r'^ने','नी',p)) if re.match(r'(?:ला|ने)',p) else p
        if not (t=='height' and not s): r='\\printtoken{oblique%s}{%s}%s'%(' plural' if s else '',t,q)
        nl=re.search(r'\n([ \t]*)',ws)
        r=r+('\n'+nl.group(1) if nl and sp else sp); n[p]+=1; ln=b.count('\n',0,m.start())+1
        out.append((k,ln,re.sub(r'\s+',' ',m.group(0)),r.replace('\n','\\n'),re.sub(r'\s+',' ',b[max(0,m.start()-45):m.end()+35])))
        return r
    s=RX.sub(one,b)
    for m in AT.finditer(s):
        t,pl,p=m.groups(); d=D.get(t,('?','?'))[1 if pl else 0]; o=(OP if pl else OB).get(t)
        if o!=d: at.append((k,s.count('\n',0,m.start())+1,m.group(0),d+p,(o or '?')+p))
    if go and s!=b: open(f,'w',encoding='utf-8',newline='').write(s)
print(len(out),'places',dict(n.most_common(60))); print('no oblique form:',dict(miss)); print('attached to the direct form, which differs from the oblique one:',len(at))
for x in at[:40]: print('  ',x)
H={(r[0],int(r[1])) for r in (x.split('\t') for x in open(B+'tb7/mr/OPEN_TOKEN_FORMS.tsv',encoding='utf-8').read().split('\n')[1:] if x.strip())}
open(B+'fork2/t/mr_oblique.tsv','w',encoding='utf-8',newline='\n').write('\n'.join('\t'.join(map(str,x)) for x in out)+'\n')
if not go:
    print('--- adverb or postposition?')
    for x in out:
        if re.search(r'\}(?:वर|खाली|त|विना|जवळ|संबंधित|विरुद्ध)(?![\u0900-\u097F])',x[3]): print(x[0].split('/')[-1],x[1],'|',x[4])
if go: open(B+'fork2/read_mr/TERMS_CHANGED.tsv','a',encoding='utf-8',newline='\n').write(''.join('\t'.join([x[0],str(x[1]),'token before a case ending',x[2],x[3],'grammar'])+'\n' for x in out))
