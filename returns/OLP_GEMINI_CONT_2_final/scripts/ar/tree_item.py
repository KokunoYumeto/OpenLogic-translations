# SPDX-License-Identifier: MIT
"""Finish the pending list label before changing direction within the proof."""
from edits import *
def apply():
 z=D/'proof_tables'
 (z/'BEFORE_ITEM.tsv').write_bytes((D/'PRINTING.tsv').read_bytes())
 v=read(D/'PRINTING.tsv');r=v[1];p=root/r['file']
 assert digest(p)==r['after_sha256']
 old=p.read_bytes();key=rb'          \begingroup\bbl@setdirs'
 assert old.count(key)==1
 p.write_bytes(old.replace(key,rb'          \ifvmode\if@inlabel\leavevmode\fi\fi%'+(b'\r\n' if b'\r\n' in old else b'\n')+key))
 r['after_sha256']=digest(p)
 r['reason']+=' Start the two list labels in their original paragraph direction before switching direction inside the proof in the exercise on admissibility.'
 dump(D/'PRINTING.tsv',list(v[0]),[list(r.values())for r in v])
if __name__=='__main__':apply()
