# pub.py <owner/repo> <branch> <expected head prefix> <folder with files> <message file> [--delete list.json] [--new-branch name] [--go]
# One commit through GitHub's Git Data API. Text goes inline in the tree, the rest as blobs. Every file is compared with GitHub's copy afterwards.
import sys,os,json,subprocess,hashlib,base64,tempfile,time
def gh(path,method='GET',data=None):
    a=['gh','api',path,'-X',method]
    if data is not None:
        f=tempfile.NamedTemporaryFile('wb',delete=False,suffix='.json',dir='F:/olp_lang_20261220'); f.write(json.dumps(data).encode()); f.close(); a+=['--input',f.name]
    try:
        for k in range(4):
            r=subprocess.run(a,capture_output=True)
            if r.returncode==0: return json.loads(r.stdout) if r.stdout.strip() else None
            e=r.stderr.decode('utf-8','replace')[:400]
            if any(x in e for x in('HTTP 422','HTTP 404','HTTP 401','HTTP 409')): break
            time.sleep(8*(k+1))
        raise SystemExit('gh failed: '+path+' '+e)
    finally:
        if data is not None: os.unlink(f.name)
def bh(b): return hashlib.sha1(b'blob %d\0'%len(b)+b).hexdigest()
def main():
    a=sys.argv[1:]; go='--go' in a; repo,branch,exp,folder,msgf=a[:5]
    dele=json.load(open(a[a.index('--delete')+1])) if '--delete' in a else []
    new=a[a.index('--new-branch')+1] if '--new-branch' in a else None
    head=gh(f'repos/{repo}/git/ref/heads/{branch}')['object']['sha']
    if not head.startswith(exp): raise SystemExit('head is '+head+', expected '+exp+': stop')
    c=gh(f'repos/{repo}/git/commits/{head}'); base=c['tree']['sha']
    cur={}; t=gh(f'repos/{repo}/git/trees/{base}?recursive=1'); assert not t.get('truncated'),'tree truncated'
    for x in t['tree']:
        if x['type']=='blob': cur[x['path']]=(x['sha'],x['mode'])
    F={}
    for d,_,fs in os.walk(folder):
        for f in fs: p=os.path.join(d,f); F[os.path.relpath(p,folder).replace('\\','/')]=open(p,'rb').read()
    ch={p:b for p,b in F.items() if cur.get(p,('',))[0]!=bh(b)}; dele=[p for p in dele if p in cur]
    print(repo,branch,head[:10],'| given',len(F),'changed or new',len(ch),'of which new',sum(p not in cur for p in ch),'deleted',len(dele),'| bytes',sum(map(len,ch.values())))
    if not go: print('   new:',[p for p in ch if p not in cur][:40]); print('   changed:',[p for p in ch if p in cur]); return
    ent=[]; inline=0
    for p,b in sorted(ch.items()):
        e={'path':p,'mode':cur.get(p,('','100644'))[1],'type':'blob'}
        try: s=b.decode('utf-8'); ok='\0' not in s and len(b)<900000
        except UnicodeDecodeError: ok=False
        if ok: e['content']=s; inline+=1
        else: e['sha']=gh(f'repos/{repo}/git/blobs','POST',{'content':base64.b64encode(b).decode(),'encoding':'base64'})['sha']; assert e['sha']==bh(b),p
        ent.append(e)
    ent+=[{'path':p,'mode':cur[p][1],'type':'blob','sha':None} for p in dele]
    tree=base; part=[]; size=0
    def flush():
        nonlocal tree,part,size
        if part: tree=gh(f'repos/{repo}/git/trees','POST',{'base_tree':tree,'tree':part})['sha']; part=[]; size=0
    for e in ent:
        n=len(e.get('content') or '')*2+200
        if part and (size+n>3500000 or len(part)>=400): flush()
        part.append(e); size+=n
    flush()
    who={'name':'KokunoYumeto','email':'208192274+KokunoYumeto@users.noreply.github.com','date':time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime())}
    k=gh(f'repos/{repo}/git/commits','POST',{'message':open(msgf,encoding='utf-8').read().strip()+'\n','tree':tree,'parents':[head],'author':who,'committer':who})['sha']
    if new: gh(f'repos/{repo}/git/refs','POST',{'ref':'refs/heads/'+new,'sha':k})
    else: gh(f'repos/{repo}/git/refs/heads/{branch}','PATCH',{'sha':k,'force':False})
    v=gh(f'repos/{repo}/git/commits/{k}'); t=gh(f'repos/{repo}/git/trees/{v["tree"]["sha"]}?recursive=1'); now={x['path']:x['sha'] for x in t['tree'] if x['type']=='blob'}
    bad=[p for p,b in F.items() if now.get(p)!=bh(b)]+[p for p in dele if p in now]+[p for p in cur if p not in now and p not in dele]
    print('commit',k,'| author',v['author']['email'],'| committer',v['committer']['email'],'| files now',len(now),'| inline',inline,'| differences',bad[:5])
main()
