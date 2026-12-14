-- SPDX-License-Identifier: MIT
-- Give the three descending dot pairs above the two-model diagram a gap,
-- keeping the width and both vertical box dimensions exactly as before.
local figure = "/content/model-theory/lindstrom/ls-property.tex"
luatexbase.add_to_callback("process_input_buffer", function(line)
  local filename = status.filename or ""
  if filename:sub(-#figure) ~= figure then return line end
  if line:match("^%s*\\begin{tikzpicture}") then
    texio.write_nl("OLP-LS-DIAGRAM=lower2pt")
    return [[  \raisebox{-2pt}[\height][\depth]{]] .. line
  elseif line:match("^%s*\\end{tikzpicture}%s*$") then
    return line .. "}"
  end
  return line
end, "olp-ls-diagram-clearance")
