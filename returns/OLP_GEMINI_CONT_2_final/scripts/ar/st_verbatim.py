# SPDX-License-Identifier: MIT
"""Compare program examples and literal paths in the two source trees."""
from st_audit import P,re,csv,hashlib,sys
pattern=re.compile(r'\\begin\{verbatim\*?\}\n?(.*?)\\end\{verbatim\*?\}|\\verb\*?([^a-zA-Z\s])(.*?)\2',re.S)
wrapper=re.compile(r'\\OLPLatinPhrase\{\\texttt\{([^{}]+)\}\}')
def scan(p,expected=None):
 s=p.read_text(encoding='utf-8-sig')
 out=[(1+s.count('\n',0,m.start()),m[1] if m[1]!=None else m[3],'verbatim' if m[1] is not None else 'verb') for m in pattern.finditer(s)]
 if expected:
  for m in wrapper.finditer(s):
   if m[1] in expected:out.append((1+s.count('\n',0,m.start()),m[1],'Latin monospace'))
 return sorted(out)
def run(root,dest):
 def sha(s):return hashlib.sha256(s.encode()).hexdigest()
 n=0;review=[]
 with dest.open('w') as f:
  w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow('file en_count ar_count en_lines ar_lines en_sha256 ar_sha256 literal_equal'.split())
  for src in sorted(P('trees/en/content').rglob('*.tex')):
   p=src.relative_to('trees/en')
   e=scan(src);ex=[r[1]for r in e]
   a=scan(root/p,ex);ar=[r[1]for r in a]
   for (i,x,u),(j,y,v) in zip(e,a,strict=True):
    if x!=y:
     assert p.name=='fixed-point-thm.tex' and x.startswith('getinput(y);\n') and x.replace(';\n','; ')==y
     reason='The semicolon still separates the two statements. The line break outside the string becomes a space and the exact quoted program is unchanged.'
    elif v=='Latin monospace':
     reason='The file name or path '+y+' is in the edition’s directional wrapper with the same literal characters.'
    else:reason='Identical program example at English line '+str(i)+', including the quoted string where present.'
    review.append((p,i,j,u,v,sha(x),sha(y),reason))
   n+=len(e)
   w.writerow([p,len(e),len(a),','.join(str(r[0]) for r in e),','.join(str(r[0])for r in a),','.join(map(sha,ex)),','.join(map(sha,ar)),ex==ar])
 with (dest.parent/'VERBATIM_REVIEW.tsv').open('w')as f:
  w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow('file en_line ar_line en_mode ar_mode en_sha256 ar_sha256 reason'.split());w.writerows(review)
 print(n,'English literals examined')
if __name__=='__main__':run(*map(P,sys.argv[1:]))
