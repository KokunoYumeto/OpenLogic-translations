# SPDX-License-Identifier: MIT
"""Match ten specific rows in six files. The strut is in the typesetting hook, never part of an entry."""
from edits import *
rows={
'first-order-logic/syntax-and-semantics/main-operator.tex':[78],
'normal-modal-logic/frame-definability/properties-accessibility.tex':[28,138],
'normal-modal-logic/completeness/frame-completeness.tex':[27],
'applied-modal-logic/temporal-logic/properties-accessibility.tex':[27],
'applied-modal-logic/epistemic-logic/properties-accessibility.tex':[25,37,42],
'proof-theory/propositions-as-types/introduction.tex':[109,119]}
def block():
 chunks=[]
 for f,ns in rows.items():
  a=(root/'content'/f).read_text().splitlines()
  for n in ns:
   s=a[n-1].rstrip(); assert s.endswith('\\\\') and a[n].strip().startswith('\\hline')
   k=s[:-2]+r'\rule[-5.5pt]{0pt}{5.5pt}\\'
   assert ']=]' not in s
   z='  [=[%s]=]'%s
   entry='  {"/content/'+f+'",[=['+s+']=],[=['+k+']=]},'
   if entry not in chunks:chunks.append(entry)
 assert len(chunks)==9
 return r'''
-- Only rows whose last dots abut the bottom rule in the Arabic fonts.
local rules = {
'''+ '\n'.join(chunks)+r'''
}
luatexbase.add_to_callback("process_input_buffer", function(line)
  if not line:find("\\\\",1,true) then return line end
  local filename = status.filename or ""
  for _,row in ipairs(rules) do
    if filename:sub(-#row[1]) == row[1] and line:gsub("%s+$","") == row[2] then
      texio.write_nl("OLP-TABLE-STRUT=" .. row[1]:sub(2))
      return row[3]
    end
  end
  return line
end, "olp-table-dots")
'''
if __name__=='__main__':print(block())
