-- SPDX-License-Identifier: MIT
-- The Arabic-Indic digit face increases the radii of nodes in the last column.
local treefile = "/content/normal-modal-logic/filtrations/examples-of-filtrations.tex"
luatexbase.add_to_callback("process_input_buffer",function(line)
  local file=status.filename or ""
  if file:sub(-#treefile)==treefile and line:find("right=of 0[01], yshift=%-?%.8cm,") and
     token.get_macro("OLNotationProfile")=="machrek" then
    texio.write_nl("OLP-TREE-SPACING=0.95cm")
    line=line:gsub("%.8cm,", ".95cm,")
  end
  return line
end,"olp-machrek-node-space")
