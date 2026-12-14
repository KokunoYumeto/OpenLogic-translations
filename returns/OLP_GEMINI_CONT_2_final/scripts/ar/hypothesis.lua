-- SPDX-License-Identifier: MIT
-- Keep the mixed text and maths brackets in this discharged axiom together.
local file_suffix="/content/first-order-logic/natural-deduction/quantifier-rules.tex"
luatexbase.add_to_callback("process_input_buffer",function(line)
  if line==[=[\AxiomC{[$\Atom{!A}{a}$]$^n$}]=] and
     (status.filename or ""):sub(-#file_suffix)==file_suffix then
    texio.write_nl("OLP-HYPOTHESIS-BRACKETS=math")
    return [=[\AxiomC{$[\Atom{!A}{a}]^n$}]=]
  end
  return line
end,"olp-axiom-hypothesis")
