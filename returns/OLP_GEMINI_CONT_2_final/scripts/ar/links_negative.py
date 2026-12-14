# SPDX-License-Identifier: MIT
"""Independently perturb the native probe in memory. All controls must fail planning."""
import sys,json
from links_geometry import *
def run(src):
 payload=src.read_bytes()
 result={'probe_sha256':dig(payload),'geometry_sha256':dig(Path(sys.modules['links_geometry'].__file__).read_bytes()),'checks':[]}
 for bad in ['none','missing_annotation','broken_destination','black_overprint','foreign_box','missing_scope','unsupported_quad','unsupported_color','other_baseline']:
  with F.open(stream=payload,filetype='pdf') as doc:
   p=doc[0]
   q=p.get_links()[0]
   x=q['xref']
   y=p.get_contents()[0]
   code=p.read_contents()
   token=b'1 0 0 rg 1 0 0 RG'
   assert token in code
   if bad=='missing_annotation':p.delete_link(q)
   elif bad=='broken_destination':doc.xref_set_key(x,'A/D','(not.an.anchor)')
   elif bad=='black_overprint':
    # Paint the exact same run at exactly the same position in black.
    body=code.split(token,1)[1].split(b'0 g 0 G',1)[0]
    doc.update_stream(y,code.replace(token,b'0 g 0 G'+body+token,1))
   elif bad=='foreign_box':
    doc.update_stream(y,b'q 0 g 505 580 45 21 re f Q\n'+code)
   elif bad=='missing_scope':doc.update_stream(y,code.replace(token,b'0 g 0 G',1))
   elif bad=='unsupported_quad':doc.xref_set_key(x,'QuadPoints','[1 1 10 1 1 10 10 10]')
   elif bad=='unsupported_color':doc.xref_set_key(x,'C','[0.5 0.5 0.5]')
   elif bad=='other_baseline':doc.xref_set_key(x,'Rect','[500 411 549 424]')
   with F.open(stream=doc.tobytes(),filetype='pdf') as changed:
    try:_,problems,_=page_plan(changed[0])
    except AssertionError as e:out=['rejected by structural assertion']
    else:out=sorted(set(k[1]for k in problems))
   assert bool(out)==(bad!='none'),(bad,out)
   result['checks'].append({'probe_change':bad,'detected':out})
 assert payload==src.read_bytes()
 return result
if __name__=='__main__':print(json.dumps(run(Path(sys.argv[1])),indent=2))
