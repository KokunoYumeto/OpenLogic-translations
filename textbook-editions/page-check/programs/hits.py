# hits.py OLD.json NEW.json PAIRS.json CLS.json [all] : the pages that reach the thresholds of the protocol, with the paired page's value; print PDFs are folded into their screen twin when both show it
import json,sys,re,collections
O,N,P,C=[json.load(open(x,encoding='utf-8')) for x in sys.argv[1:5]]; ragged=lambda f:'screen' in f and 'settheory' not in f or f.startswith(('spt-print','wi-print','bd-print'))
def heads(e): return bool(re.search(r'Bold|Heros',e.get('lastfont',''))) and not re.search(r'[.:;,]$',e.get('last','')) and float(e['lastfont'].split()[-1])>=9.5 and len(e.get('last',''))>3 and abs(e.get('lastleft',0))<1.5 and not re.search(r'[⊨⊢⊩=∧∨→]|\. \.|\d{3,4}$',e.get('last','')) and not (e['lastfont'].startswith('TeXGyrePagella-Bold') and float(e['lastfont'].split()[-1])<11.5)
H=collections.defaultdict(list)
for f in N:
    for i,e in enumerate(N[f]):
        j=P[f]['pairs'][str(i+1)][0]-1; o=O[f][j]; b=f.replace('-fr.pdf',''); k=i+1
        nxt=N[f][i+1] if i+1<len(N[f]) else {}; chend=nxt.get('top',0)>40 or nxt.get('empty') or i+1==len(N[f])
        def add(w,v,w0): H[w].append((b,k,j+1,v,w0))
        if 'foot' not in e: continue
        if heads(e): add('heading last',e['last'][:50],'the same before' if heads(o) and o.get('last')==e.get('last') else 'new')
        if e['hdlines']>1: add('head in two lines',e['hd'][:90],'before too' if o.get('hdlines',1)>1 else 'new')
        if e.get('hdgap') is not None and e['hdgap']<6: add('head near the number',(e['hdgap'],e['hd'][:80]),'before too' if (o.get('hdgap') or 99)<6 else 'new')
        for x in e['stretch']: add('stretched header',x,'before too' if any(q[0]==x[0] for q in o.get('stretch',[])) else 'new')
        for x in e['disp']: add('display under header',x,'before too' if any(q[0]==x[0] for q in o.get('disp',[])) else 'new')
        if e['out']: add('outside the text block',e['out'][0],'before too' if o.get('out') else 'new')
        if e['foot']>=.15 and not chend and e['foot']-o.get('foot',0)>=.10: add('white at the foot',(e['foot'],e.get('last','')[:40]),o.get('foot'))
        if e['white']-o.get('white',0)>=4.5: add('white between blocks',e['white'],o.get('white'))
json.dump(H,open('hits.json','w',encoding='utf-8'),ensure_ascii=False)
for w,L in H.items():
    print('==',w,len(L),'| new:',sum(1 for x in L if x[4]=='new' or not isinstance(x[4],str)))
    for x in L:
        if 'all' in sys.argv or x[4]=='new' or not isinstance(x[4],str): print('  ',*x)
