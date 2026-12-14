# SPDX-License-Identifier: MIT
"""Merge disjoint manually written observation records, validating their input image, PDF and physical page hashes."""
import csv,json,sys
from pathlib import Path
from edits import R,D,read,dump
L=R/"releases/ps"
from inputs import digest
def collect(t):
 d=L/'builds'/t
 g=json.loads((d/'GATES.json').read_text())
 ph=digest(d/g['pdf']);assert ph==g['pdf_sha256']
 notes={};seen=set()
 for p in sorted((D/'views'/t).glob('*.tsv')):
  for r in read(p):
   i=int(r['page']);assert i not in notes and 1<=i<=g['pages']
   assert r['verdict'] in ('pass','finding','fail')
   assert r['observations'] not in seen and len(r['observations'])>10
   seen.add(r['observations']);image=digest(d/f'view/{i:04d}.png')
   assert ph==r['pdf_sha256'] and image==r['image_sha256']
   notes[i]=['ps',g['pdf'],ph,i,image,r['observations'],r['verdict']]
 dump(L/f'PAGE_RECORDS_{t}.tsv','edition pdf pdf_sha256 page image_sha256 observations verdict'.split(),[notes[k] for k in sorted(notes)])
 print(t,len(notes),'of',g['pages'],'issues',[k for k in notes if notes[k][-1]!='pass'])
if __name__=='__main__':collect(sys.argv[1])
