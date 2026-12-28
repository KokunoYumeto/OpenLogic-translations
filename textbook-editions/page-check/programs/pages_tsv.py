# pages_tsv.py OLD.json NEW.json PAIRS.json CLS.json OUT.tsv : one line for every page of the new PDFs: the paired page of the old build, what changed, the measures, what they marked
# (run hits.py with the same four files first: it writes hits.json). Claude Opus 5.6 at effort max, 28 December 2026
import json,sys,collections
O,N,P,C=[json.load(open(x,encoding='utf-8')) for x in sys.argv[1:5]]; H=json.load(open('hits.json',encoding='utf-8'))
K={'same':'the same','moved':'the same text and picture, moved','text':'other text on the page','picture':'the same text, other picture'}
M=collections.defaultdict(list)
for w,L in H.items():
    for b,k,j,v,w0 in L:
        new=w0=='new' or not isinstance(w0,str); M[b,k].append(w+('' if new else ' (as before)'))
n=collections.Counter(); R=[]
for f in sorted(N,key=lambda x:(not x.startswith('open'),x)):
    b=f.replace('-fr.pdf','')
    for i,e in enumerate(N[f]):
        c=C[f][i]; assert c[0]==i+1; k=c[2]; n[k]+=1
        R.append((b,i+1,P[f]['pairs'][str(i+1)][0],K.get(k,k),'' if 'foot' not in e else '%.0f'%(100*e['foot']),'' if 'white' not in e else e['white'],'; '.join(sorted(set(M.get((b,i+1),[]))))))
open(sys.argv[5],'w',encoding='utf-8',newline='\n').write('\t'.join(('PDF','page','page in v1.8.0','compared with it','white at the foot, % of the text height','widest white between two blocks, lines','marked by the measure'))+'\n'+''.join('\t'.join(map(str,r))+'\n' for r in R))
print(len(R),'pages',dict(n),'| marked',sum(1 for r in R if r[6]))
