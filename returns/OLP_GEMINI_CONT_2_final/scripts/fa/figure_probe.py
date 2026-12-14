# SPDX-License-Identifier: MIT
"""Probe table descent and loop clearance in four content units before changing reader layout."""
from reader_common import *
import order_probe,figures,shutil
DEST=R/'figure_trials'
UNITS=[154,449,459,686]
STYLE=order_probe.STYLE
LUA='open-logic-figure-layout.lua'
SUFFIX=br'\directlua{dofile("\luaescapestring{\olpath/locale/\ollangid/open-logic-figure-layout.lua}")}'+b'\n'
def adapter():
 snippets=[]
 for fn,n in [('first-order-logic/syntax-and-semantics/main-operator.tex',78),('normal-modal-logic/completeness/frame-completeness.tex',28),('proof-theory/propositions-as-types/introduction.tex',128),('normal-modal-logic/filtrations/euclidean-filtrations.tex',67)]:
  f='content/'+fn
  lines=(order_probe.LOCALE/f).read_text().splitlines()
  if 'euclidean' in fn:
   s,=[x.rstrip() for x in lines if 'label={right:$[w_1]=[w_3]$}' in x]
   k=s.replace('label={right:', 'label={[yshift=4pt]right:')
  else:
   s=lines[n-1].rstrip()
   assert s.endswith('\\\\') and lines[n].strip().startswith(r'\hline')
   k=s[:-2]+r'\rule[-6pt]{0pt}{6pt}\\'
  snippets.append('  {"/'+f+'",[=['+s+']=],[=['+k+']=]},')
 return r'''-- SPDX-License-Identifier: MIT
-- Give three rows a zero-width strut for low ink and raise a loop label.
-- Match the complete input line as well as the source file. Preserve all cell,
-- formula and edge tokens in these four cases.
local rows = {
'''+ '\n'.join(snippets)+r'''
}
luatexbase.add_to_callback("process_input_buffer",function(line)
  if not line:find("\\\\",1,true) and not line:find("label={right:$[w_1]",1,true) then return line end
  local file=status.filename or ""
  for _,row in ipairs(rows) do
    if file:sub(-#row[1])==row[1] and line:gsub("%s+$","")==row[2] then
      texio.write_nl("OLP-INK-CLEARANCE="..row[1]:sub(2))
      return row[3]
    end
  end
  return line
end,"olp-fa-rule-clearance")
'''
def prepare(src,variant):
 a=R/'proof_trials/fixed'/STYLE
 (src/STYLE).write_bytes(a.read_bytes()+(SUFFIX if variant=='fixed' else b''))
 if variant=='fixed':(src/LUA).write_text(adapter())
 elif (src/LUA).exists():(src/LUA).unlink()
def collect(test,install):
 handles=[]
 for v in ['ctrl','fixed']:
  path=Path('fa_temp/reader')/test/v
  s=path/'locale/fa'
  base=DEST/v;base.mkdir(parents=True,exist_ok=True)
  for f in ('proofs.pdf','proofs.tex','proofs.coverage.csv'):shutil.copyfile(s/f,base/f)
  logs=[]
  for i in (1,2):
   f=path/f'pass-{i}.log';log=f.read_text()
   assert 'Output written on proofs.pdf' in log and 'Missing character:' not in log and 'Overfull ' not in log
   x=log.count('OLP-INK-CLEARANCE=')
   assert x==(0 if v=='ctrl' else 4),x
   logs.append([i,sha(f),x,0,0])
  dump(base/'PASSES.tsv','pass log_sha256 layout_matches missing_character overfull',logs)
  figures.audit(v,base/'proofs.pdf',base)
  handles.append([v,sha(base/'proofs.pdf'),sha(base/'proofs.tex'),sha(base/'proofs.coverage.csv'),len(read(base/'CONTACTS.tsv')),sha(s/STYLE),sha(s/LUA) if v=='fixed' else ''])
 assert handles[0][2:4]==handles[1][2:4] and handles[0][4]==5 and handles[1][4]==0
 dump(DEST/'TRIALS.tsv','layout pdf_sha256 driver_sha256 coverage_sha256 contact_count page_layout_sha256 figure_adapter_sha256',handles)
 notes=['The letter descends above the rule in the main operator heading.','The ezafe is visible and separate below the inclusion word in the left condition.','The ezafe below the canonical model phrase clears the lower header rule.','The equality label remains below the upper diagonal and the closing bracket is separate from the reflexive loop.','The final empty type row leaves a white strip below the descending letter.']
 crops=[]
 with fitz.open(DEST/'fixed/proofs.pdf') as d:
  for ix,row in enumerate(load(DEST/'ctrl/EDGES.json')['exception_details']):
   pn,_,_,_,box,_=row
   x,y,x2,y2=box;clip=fitz.Rect(x-55,y-25,x2+55,y2+25)
   dest=DEST/'fixed'/('detail-%02d.png'%(ix+1))
   d[pn-1].get_pixmap(dpi=260,clip=clip).save(dest)
   crops.append([pn,ix+1,dest.name,sha(dest),notes[ix]])
 dump(DEST/'fixed/DETAILS.tsv','page number file image_sha256 observation',crops)
 if install:
  a=order_probe.LOCALE
  assert sha(a/STYLE)==handles[0][-2] and not (a/LUA).exists()
  for name in (STYLE,LUA):shutil.copyfile(s/name,a/name)
  dump(DEST/'CHANGES.tsv','file before_sha256 after_sha256 reason',[[STYLE,handles[0][-2],sha(a/STYLE),'Load the four targeted adjustments to table baselines and the filtration label.'],[LUA,'',sha(a/LUA),'Three zero-width struts clear low ink and two ezafe marks. Raise the equality label in the Euclidean filtration so the reflexive loop clears the closing bracket.']])
if __name__=='__main__':
 test,v=sys.argv[1:]
 if v in ('collect','install'):collect(test,v=='install')
 else:order_probe.build(test,v,prepare,UNITS)
