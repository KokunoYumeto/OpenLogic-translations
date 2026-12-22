r"""terms_sync.py <l> [--go] : the public list TERMS.tsv of a language with the words the edition uses now: the rules that were applied to the chapters
(terms_<l>_rules*.tsv, names_<l>*.tsv) applied to its translations, the Javanese accents, and one row for every token as the configuration prints it.
Result: fork2/work/<l>/TERMS.tsv, which mkloc4.py takes when it is there. Fork 2, Claude Opus 5.6 at effort max, 22 Dec 2026"""
import re,sys,csv,io,glob,os,importlib,unicodedata,collections
sys.stdout.reconfigure(encoding='utf-8'); R='F:/olp_lang_20261220/'; sys.path[:0]=[R,R+'fork2']
l=sys.argv[1]; go='--go' in sys.argv
import mkloc4
B=mkloc4.base(l); rows=list(csv.reader(io.StringIO(mkloc4.terms_tsv(B['TERMS.tsv']).decode('utf-8')),delimiter='\t'))[1:]
L=importlib.import_module('lang.'+l); cfg=L.config(B['open-logic-config.sty'].decode('utf-8-sig').replace('\r\n','\n'))
RU=[]
for f in sorted(glob.glob(R+'fork2/terms_%s_rules*.tsv'%l)):
    for x in open(f,encoding='utf-8').read().split('\n'):
        if x.strip() and not x.startswith('#'):
            c=x.split('\t'); 
            if len(c)>=4: RU.append((re.compile(c[1],re.I),re.compile(c[2]),c[3]))
rng={'bn':'\u0980-\u09ff','gu':'\u0a80-\u0aff','mr':'\u0900-\u0963\u0966-\u097f','jv':'A-Za-zÀ-ɏ'}[l]
NA=[]
for f in sorted(glob.glob(R+'fork2/names_%s*.tsv'%l)):
    for x in open(f,encoding='utf-8').read().split('\n'):
        if x.strip() and not x.startswith('#'): a,b=x.split('\t')[:2]; NA.append((re.compile('(?<![%s])(?:%s)'%(rng,a.replace('$','(?![%s])'%rng))),b))
if l=='gu':
    s=open(R+'fork2/names_gu.py',encoding='utf-8').read(); g={}; i=s.index('L='); exec('import re\n'+s[i:s.index('SPEC=')].replace("sys.stdout.reconfigure(encoding='utf-8')",''),g); NA+=[(re.compile(g['B']+'(?:'+a+')'),b) for a,b in g['R']]
acc=(lambda t:t)
if l=='jv':
    import accents_jv; acc=lambda t: accents_jv.acc(t,'terms')
out=[]; seen=set(); ch=[]
for e,t in rows:
    u=unicodedata.normalize('NFC',t) if l!='bn' else t
    for c,a,b in RU:
        if c.search(e): u=a.sub(b,u)
    for a,b in NA: u=a.sub(b,u)
    u=acc(u); u=re.sub(r'\s{2,}',' ',u).strip()
    if u!=t: ch.append((e,t,u))
    k=(e.lower(),re.sub('[\u200c\u200d]','',unicodedata.normalize('NFC',u)))
    if k in seen: continue
    seen.add(k); out.append((e,u))
# the tokens as printed
D=collections.defaultdict(list)
for e,u in out: D[e.lower()].append(u)
NAMES={'predicate':'predicate symbol','constant':'constant symbol','function':'function symbol','operator':'logical operator','identity':'identity predicate'}
for m in re.finditer(r'\\settexttoken\{([^}]*)\}\{([^}]*)\}\{([^}]*)\}',cfg):
    k,sg,pl=m.groups(); n=NAMES.get(k,k)
    if sg not in D.get(n.lower(),[]) and sg not in D.get(k.lower(),[]):
        print('token',k,'prints',sg,'| list:',D.get(n.lower()) or D.get(k.lower()))
        i=next((i for i,(e,u) in enumerate(out) if e.lower()==n.lower()),None)
        if i is None: out.append((n,sg))
        else: out.insert(i+1,(n+' (as a proof-system term)',sg))   # the ordinary word keeps its own row
print(l,'rows',len(rows),'->',len(out),'changed',len(ch)); print('\n'.join('%s: %s > %s'%x for x in ch[:400:max(1,len(ch)//45)]))
if go:
    o=io.StringIO(); w=csv.writer(o,delimiter='\t',lineterminator='\n'); w.writerow(['english','translation']); w.writerows(out); open(R+'fork2/work/%s/TERMS.tsv'%l,'w',encoding='utf-8',newline='').write(o.getvalue())
