# SPDX-License-Identifier: MIT
"""Historical flags are leads. Keep the distance search separate from the final attribution."""
from fa_proposals import *
rr=list(reviews())
def get():
 for j,r in enumerate(findings,1):
  f=units[r['unit']]
  if not(E/f).exists():print('missing',j,f);continue
  en=locate(f,first(r['line'])or 1,r['English'])
  fa=mapped(f,en,2)
  keys=byfile[f]+[f'E{i}'for i in err[f]]
  if keys:dist=min(interval(source(k).get('affected',source(k)['en']),en)for k in keys)
  else:dist=999
  cand=[k for k in keys if interval(source(k).get('affected',source(k)['en']),en)<=max(dist,1)]
  carries=[z for z in rr if z[1]==f and z[2]!='-' and interval(z[2],en)<=2]
  yield j,r,f,en,fa,cand,carries,dist
if __name__=='__main__':
 rows=list(get())
 print('distribution',Counter(('local'if d<=2 else 'adjacent'if d<10 else 'none',bool(t))for j,r,f,en,fa,c,t,d in rows))
 for j,r,f,en,fa,c,t,d in rows:
  if t and 'all'not in sys.argv:continue
  if len(sys.argv)>1 and sys.argv[1].isdigit()and not int(sys.argv[1])<=j<=int(sys.argv[2]):continue
  print(j,f.split('/')[-1][:-4][:16],en,' '.join(c[:1])if d<=3 else '-',flat(r['correction'])[:86])
