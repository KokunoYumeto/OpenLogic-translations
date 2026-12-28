# classes.py OLDDIR NEWDIR PAIRS.json OLD.json NEW.json OUT.json : a class for every page of the new build. "same" = every word at the same place (0.3 pt) and the same picture (blurred, 60 dpi)
import fitz,sys,json,collections,numpy as np,cv2
from concurrent.futures import ProcessPoolExecutor
def pic(p):
    q=p.get_pixmap(dpi=60,colorspace=fitz.csGRAY); a=np.frombuffer(q.samples,np.uint8).reshape(q.height,q.stride)[:,:q.width].astype(np.float32); return cv2.GaussianBlur(a,(0,0),1.6)
def job(a):
    OD,ND,f,P,lo,hi=a; o,n=fitz.open(OD+'/'+f),fitz.open(ND+'/'+f); R=[]
    for i in range(lo,min(hi,len(n))):
        j=P[str(i+1)][0]-1; A=o[j].get_text('words'); B=n[i].get_text('words'); x,y=pic(o[j]),pic(n[i]); d=float(np.abs(x-y).max()) if x.shape==y.shape else 999
        wa,wb=[w[4] for w in A],[w[4] for w in B]; mv=0
        if len(wa)==len(wb): mv=max([max(abs(p[0]-q[0]),abs(p[1]-q[1])) for p,q in zip(A,B)] or [0]); same=sum(p==q for p,q in zip(wa,wb))/max(1,len(wa))
        else: mv=99; same=0
        c='same' if mv<.3 and same>.7 and d<26 else 'picture' if mv<.3 and same>.7 else 'moved' if same>.985 else 'text'
        R.append((i+1,j+1,c,round(mv,1),round(d)))
    return f,R
if __name__=='__main__':
    OD,ND,pj,_,_,out=sys.argv[1:7]; PP=json.load(open(pj,encoding='utf-8')); J=[(OD,ND,f,r['pairs'],k,k+80) for f,r in PP.items() for k in range(0,len(r['pairs']),80)]; T=collections.defaultdict(list)
    with ProcessPoolExecutor(8) as ex:
        for f,R in ex.map(job,J): T[f]+=R
    json.dump(T,open(out,'w',encoding='utf-8')); tot=collections.Counter()
    for f in sorted(T): c=collections.Counter(x[2] for x in T[f]); tot+=c; print('%-28s %4d pages: %s'%(f,len(T[f]),dict(c)))
    print('all',sum(tot.values()),dict(tot))
