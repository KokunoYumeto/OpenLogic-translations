
-- SPDX-License-Identifier: MIT
-- Equation references inside the Arabic explanations in three aligned
-- derivations. A local left-to-right box keeps the reference brackets
-- inward. It leaves the Arabic label, link, number and target untouched.
local olp_annotation_scope = {
  ["/content/incompleteness/representability-in-q/minimization-representable.tex"] = [[\olref{step%d+}]],
  ["/content/incompleteness/incompleteness-provability/second-incompleteness-thm.tex"] = [[\olref{G2%-%d+}]],
  ["/content/incompleteness/incompleteness-provability/lob-thm.tex"] = [[\olref{L%-%d+}]],
}
local olp_annotation_count=0
luatexbase.add_to_callback("process_input_buffer", function(line)
  if not line:find([[\text{]],1,true) or not line:find([[\olref{]],1,true) then return line end
  local file=status.filename or ""
  for suffix,pattern in pairs(olp_annotation_scope) do
    if file:sub(-#suffix)==suffix then
      local fixed,n=line:gsub(pattern,[[\hbox dir TLT{%0}]])
      olp_annotation_count=olp_annotation_count+n
      texio.write_nl("OLP-ALIGN-REFERENCE-SCOPE="..olp_annotation_count)
      return fixed
    end
  end
  return line
end, "olp-align-reference-direction")
