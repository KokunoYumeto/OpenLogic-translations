-- SPDX-License-Identifier: MIT
-- Give three rows a zero-width strut for low ink and raise a loop label.
-- Match the complete input line as well as the source file. Preserve all cell,
-- formula and edge tokens in these four cases.
local rows = {
  {"/content/first-order-logic/syntax-and-semantics/main-operator.tex",[=[عملگر اصلی & نوع فرمول & نمونه\\]=],[=[عملگر اصلی & نوع فرمول & نمونه\rule[-6pt]{0pt}{6pt}\\]=]},
  {"/content/normal-modal-logic/completeness/frame-completeness.tex",[=[        کانونیِ~$\Sigma$ چنین است:} \\]=],[=[        کانونیِ~$\Sigma$ چنین است:} \rule[-6pt]{0pt}{6pt}\\]=]},
  {"/content/proof-theory/propositions-as-types/introduction.tex",[=[    $\lfalse$ & نوع تهی \\]=],[=[    $\lfalse$ & نوع تهی \rule[-6pt]{0pt}{6pt}\\]=]},
  {"/content/normal-modal-logic/filtrations/euclidean-filtrations.tex",[=[            label={right:$[w_1]=[w_3]$},]=],[=[            label={[yshift=4pt]right:$[w_1]=[w_3]$},]=]},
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
