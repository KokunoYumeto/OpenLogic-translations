-- SPDX-License-Identifier: MIT
-- Move the second column in the filtration diagram away from the central equality.
local filterfile="/content/normal-modal-logic/filtrations/euclidean-filtrations.tex"
luatexbase.add_to_callback("process_input_buffer", function(line)
  local file = status.filename or ""
  if file:sub(-#filterfile)==filterfile and
     (line:find([[right=of w1, yshift=1.5cm] {$[w_2]$};]],1,true) or
      line:find([[right=of w1,yshift=-1.5cm] {$[w_4]$};]],1,true)) then
    texio.write_nl("OLP-FILTRATION-COLUMN=10pt")
    line=line:gsub("right=of w1,","right=of w1,xshift=10pt,")
  end
  return line
end, "olp-filtration-loop-clearance")
