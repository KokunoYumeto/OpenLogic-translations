# SPDX-License-Identifier: MIT
"""Render the raw PDF glyph inventory in mathematical notation, preserving the encoding losslessly."""
from checks import *
import io
codes={0x3d:'=',0x3c:'<',0x7c:r'\mid',0x2208:r'\in',0x2248:r'\approx',0x2261:r'\equiv',0x2286:r'\subseteq',0x2291:r'\sqsubseteq',0x22a2:r'\vdash',0x22a8:r'\models',0x2aaf:r'\preceq'}
def display(char):return r'\('+codes[ord(char)]+r'\)'
def index(log_counts):
 q=d/'proof_trials/other-editions/STROKES.tsv'
 a=read(q)
 header='edition target page token x y'
 assert len(a)==2210
 trans=[];labels=collections.defaultdict(collections.Counter)
 prior=io.StringIO()
 w=csv.writer(prior,delimiter='\t')
 w.writerow((header+' symbol status').split())
 for r in a:
  ch=chr(int(r['glyph'][2:],16)) if 'glyph'in r else r['symbol']
  pos=[r[k] for k in header.split()]
  assert r['status']=='paired'
  w.writerow([*pos,ch,r['status']])
  trans.append([*pos,f'U+{ord(ch):04X}',display(ch),r['status']])
  labels[r['edition'],r['target']][display(ch)]+=1
 assert hashlib.sha256(prior.getvalue().encode()).hexdigest()=='657b595dded17c61d1b93b1a091929a22d2b7a5d65e2a1d59be6e88b47faf717'
 write(q,header+' glyph symbol status',trans)
 assert len(labels)==10
 if log_counts:
  for (ed,t),c in labels.items():
   key='separate-'+ed+'-'+t
   y=old['c2-ar-classical-'+key]
   assert y[4]=='pass' and f'has {sum(c.values())} combining' in y[6]
   lines=[i+2 for i,r in enumerate(a) if r['edition']==ed and r['target']==t]
   assert lines==list(range(lines[0],lines[-1]+1))
   log('notation-'+key,'LaTeX transcription of PDF codepoint counts',y[3],str(q.relative_to(R))+f' lines {lines[0]}–{lines[-1]}, '+sha(q),f'The raw glyph keys in {y[0]} identify {sum(c.values())} pairs. The lossless mathematical transcription gives '+', '.join(f'{s} in {n}' for s,n in c.items())+'.',kind=auto)
 print('Transcribed and round-tripped',len(a),'glyphs in',len(labels),'nonempty jobs')
if __name__=='__main__':index(True)
