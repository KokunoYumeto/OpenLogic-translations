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

-- SPDX-License-Identifier: MIT
-- Keep each implication and both of its linked item numbers in source order.
local olp_arrow_pairs = {
  ["/content/set-theory/ord-arithmetic/using-addition.tex"] = {
    {"ord:notinomega","ord:omegaplus"}, {"ord:omegaplus","ord:oneplus"},
    {"ord:oneplus","ord:plusone"}, {"ord:plusone","ord:infinite"},
    {"ord:infinite","ord:notinomega"}
  },
  ["/content/set-theory/choice/hartogs.tex"] = {
    {"equivwo","equivcompare"}, {"equivcompare","equivwo"}
  }
}
luatexbase.add_to_callback("process_input_buffer",function(line)
  if not line:find([[\emph{\olref{]],1,true) then return line end
  local file=status.filename or ""
  for suffix,pairs_in_proof in pairs(olp_arrow_pairs) do
    if file:sub(-#suffix)==suffix then
      for _,pair in ipairs(pairs_in_proof) do
        local phrase=[[\emph{\olref{]]..pair[1]..[[} $\Rightarrow$ \olref{]]..pair[2]..[[}.}]]
        local a,b=line:find(phrase,1,true)
        if a then
          texio.write_nl("OLP-ITEM-ARROW="..pair[1].."->"..pair[2])
          return line:sub(1,a-1)..[[\babelsublr{]]..phrase.."}"..line:sub(b+1)
        end
      end
    end
  end
  return line
end,"olp-linked-item-arrows")
