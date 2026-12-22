# termsample.py <l> <seed> <n> [regex of the English term | !regex to leave out]: random changes of the last word check with the sentence as it stands now and his English. Fork 2, Claude Opus 5.6 at effort max, 22 Dec 2026
import re,sys,random,json,collections,os
sys.stdout.reconfigure(encoding='utf-8'); l,seed,n=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); pat=sys.argv[4] if len(sys.argv)>4 else ''
R=[x.split('\t') for x in open('read_%s/TERMS_CHANGED.tsv'%l,encoding='utf-8').read().split('\n') if x.strip()][1:]
R=[r for r in R if len(r)>=5 and (not pat or (re.search(pat,r[2],re.I) if pat[0]!='!' else not re.search(pat[1:],r[2],re.I)))]
P=json.load(open('read_%s/para.json'%l,encoding='utf-8'))['pairs']; ix=collections.defaultdict(list)
for q in P: ix[q['path']].append(q)
def one(s): return re.sub(r'\s+',' ',s)
def sent(t,w):
    t=one(t); w=one(w).strip(); i=t.find(w)
    if i<0: return None
    a=max([m.end() for m in re.finditer(r'(?:[।.?!:](?=\s)|\\item(?:\[[^\]]*\])?|\\end\{[^}]*\}|\\begin\{[^}]*\})',t[:i])] or [0]); m=re.search(r'[।.?!](?=\s|$)|\\end\{|\\item',t[i+len(w):]); b=i+len(w)+(m.end() if m else 160); return t[max(a,i-260):min(b,i+len(w)+260)].strip()
random.Random(seed).shuffle(R); k=0
for r in R:
    f=r[0].replace('\\','/').split('content/')[-1]; ln=int(re.findall(r'\d+',r[1])[0]) if re.findall(r'\d+',r[1]) else 0; new=r[4]
    c=[q for q in ix.get(f,[]) if one(new).strip() in one(q['tr'])]
    if not c: continue
    q=min(c,key=lambda q:abs(q['ltr']-ln)); s=sent(q['tr'],new); e=one(q['en']); w=re.sub(r'[^a-z]','',r[2].split(',')[0].split('(')[0].split('/')[0].lower())[:6]
    m=re.search(w,e,re.I) if w else None; e=e if len(e)<330 else (e[max(0,m.start()-170):m.start()+170] if m else e[:330])
    print('%d. [%s] %s:%d  %s → %s\n   EN %s\n   %s %s'%(k+1,r[2][:40],f.split('/')[-1],q['ltr'],r[3][:60],new[:60],e,l,s)); k+=1
    if k>=n: break
print('of',len(R))
