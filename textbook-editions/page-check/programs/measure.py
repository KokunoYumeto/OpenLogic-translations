# measure.py FOLDER OUT.json : the measures of the page check, for every page of the PDFs in FOLDER (covers and debug files are left out). Claude Opus 5.6 at effort max, 27 December 2026
# For each page: white at the foot (share of the text height), white between the blocks (in lines), the last thing on the page and its font, running head in two lines or close to
# the page number, stretched heads of statements, a display directly under such a head, end-of-proof marks, text outside the text block, a hash of the picture.
# geo() has the text blocks of the complete text, of the screen and of the print versions; NAMES the names of the statements in English and French.
import fitz,sys,os,re,json,hashlib,numpy as np
from concurrent.futures import ProcessPoolExecutor
NAMES='Definition|Theorem|Lemma|Corollary|Example|Problem|Remark|Axiom|Claim|Case|Définition|Théorème|Proposition|Lemme|Corollaire|Exemple|Exercice|Problème|Remarque|Axiome|Affirmation|Convention|Cas|Règle|Conjecture|Fait|Thèse|Note'
def geo(f):
    if 'complete' in f: return dict(head=102,top=134,bot=672,foot=697,sides=[(109,449),(163,502)],bl=12.0)
    if 'screen' in f: return dict(head=24,top=54,bot=528,foot=556,sides=[(31,330)],bl=13.6)
    return dict(head=48,top=101,bot=575,foot=602,sides=[(103,402),(134,433)],bl=13.6)
def one(a):
    F,f,lo,hi=a; d=fitz.open(F+'/'+f); g=geo(f); O=[]; H=g['bot']-g['top']+g['bl']*.8
    for i in range(lo,min(hi,len(d))):
        p=d[i]; dc=p.get_text('dict',flags=fitz.TEXTFLAGS_DICT&~fitz.TEXT_PRESERVE_IMAGES); L=[]
        for b in dc['blocks']:
            for l in b.get('lines',[]):
                t=''.join(s['text'] for s in l['spans'])
                if t.strip(): L.append((l['spans'][0]['origin'][1],l['bbox'],t,l['spans']))
        L.sort(key=lambda x:(x[0],x[1][0])); body=[x for x in L if g['head']+9<x[0]<g['foot']-9]; hd=[x for x in L if x[0]<=g['head']+9]
        xs=[x[1][0] for x in body]; hx=min((x[1][0] for x in hd),default=None); hr=max((x[1][2] for x in hd),default=None); side=min(g['sides'],key=lambda s:min(abs(hx-s[0]),abs(hr-s[1]))) if hx is not None and min(min(abs(hx-s[0]),abs(hr-s[1])) for s in g['sides'])<3 else min(g['sides'],key=lambda s:sum(abs(x-s[0])<1.5 for x in xs)*-1) if xs else g['sides'][0]
        clip=fitz.Rect(side[0]-6,g['head']+7,side[1]+32,g['foot']-8); s=2; px=p.get_pixmap(matrix=fitz.Matrix(s,s),clip=clip,colorspace=fitz.csGRAY); A=np.frombuffer(px.samples,np.uint8).reshape(px.height,px.stride)[:,:px.width]
        ink=(A<200).any(axis=1); r=np.flatnonzero(ink); e={'p':i+1,'pic':hashlib.md5(p.get_pixmap(dpi=50).samples).hexdigest()[:12],'txt':hashlib.md5(p.get_text().encode()).hexdigest()[:12],'chars':sum(len(x[2]) for x in body)}
        if len(r)==0: e['empty']=1; O.append(e); continue
        y=lambda k:clip.y0+k/s; e['foot']=round(max(0,(g['bot']+3-y(r[-1]))/H),3); e['top']=round(y(r[0])-g['top']+8,1)
        gaps=[(r[k+1]-r[k])/s for k in range(len(r)-1) if (r[k+1]-r[k])/s>g['bl']*.75]; e['white']=round(sum(x-g['bl']*.45 for x in gaps)/g['bl'],1)
        def head(x): sp=x[3][0]; return ('Bold' in sp['font'] or 'Heros' in sp['font']) and sp['size']>=9.5 and abs(x[1][0]-side[0])<2
        fn=[x for x in body if max(s['size'] for s in x[3])<9.3]; main=[x for x in body if x not in fn or x[0]<(fn[0][0] if fn else 0)]
        if main:
            last=max(x[0] for x in main); q=[x for x in main if abs(x[0]-last)<2]; t=' '.join(x[2] for x in q).strip(); sp=q[0][3][0]; e['last']=t[:70]; e['lastfont']='%s %.1f'%(sp['font'],sp['size']); e['lastleft']=round(q[0][1][0]-side[0],1)
        ys=sorted({round(x[0]) for x in hd}); e['hd']=' | '.join(x[2].strip() for x in hd)[:120]; e['hdlines']=len([1 for k,v in enumerate(ys) if k==0 or v-ys[k-1]>5])
        hs=sorted((x[1][0],x[1][2],x[2]) for x in hd); gp=[hs[k+1][0]-hs[k][1] for k in range(len(hs)-1)]; e['hdgap']=round(min(gp),1) if gp else None
        W=p.get_text('words'); st=[]
        for k in range(len(W)-1):
            if re.fullmatch(NAMES,W[k][4]) and re.fullmatch(r'(?:\d+|[A-Z])\.\d+\.?',W[k+1][4]) and abs(W[k][3]-W[k+1][3])<3 and W[k][0]<side[0]+40 and W[k+1][0]-W[k][2]>4.3: st.append((W[k][4]+' '+W[k+1][4],round(W[k+1][0]-W[k][2],1)))
        e['stretch']=st
        dd=[]
        for x,z in zip(body,body[1:]):
            if re.fullmatch(r'(?:%s) (?:\d+|[A-Z])\.\d+\.?(?: \(.*\)\.?)?'%NAMES,x[2].strip()) and z[1][0]>side[0]+25 and 3<z[0]-x[0]<g['bl']*1.45: dd.append((x[2].strip()[:40],round(z[0]-x[0],1)))
        e['disp']=dd
        q=[(round(x[1][0]),round(x[1][2]),round(x[0])) for x in body if x[2].strip() in ('□','\u25a1','\uf0a3','')]; e['qed']=q; e['qedtop']=bool(q and body and body[0][2].strip()=='□')
        e['out']=[(x[2][:40],round(x[1][2]-side[1],1)) for x in body if x[1][2]>side[1]+3 or x[1][0]<side[0]-24][:5]
        O.append(e)
    return f,O
if __name__=='__main__':
    F=sys.argv[1]; J=[]
    for f in sorted(os.listdir(F)):
        if f.endswith('.pdf') and 'cover' not in f and 'debug' not in f:
            n=len(fitz.open(F+'/'+f)); J+=[(F,f,k,k+90) for k in range(0,n,90)]
    R={}
    with ProcessPoolExecutor(6) as ex:
        for f,o in ex.map(one,J): R.setdefault(f,[]).extend(o)
    json.dump(R,open(sys.argv[2],'w',encoding='utf-8'),ensure_ascii=False); print({f:len(v) for f,v in R.items()})
