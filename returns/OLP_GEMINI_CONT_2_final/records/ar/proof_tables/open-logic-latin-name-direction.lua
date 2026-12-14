-- Exact Latin-name direction scope. New code MIT.
-- The original TeX argument is preserved byte for byte inside English scope.
local suffix = "/content/history/biographies/alfred-tarski.tex"
local before = [[Stanis\l{}aw Le\'{s}niewski.]]
local after = [[\foreignlanguage{english}{Stanis\l{}aw Le\'{s}niewski.}]]
local hits = 0
luatexbase.add_to_callback("process_input_buffer", function(line)
  local filename = status.filename or ""
  if filename:sub(-#suffix) == suffix and line == before then
    hits = hits + 1
    texio.write_nl("OLP-LATIN-NAME-SCOPE=alfred-tarski;exact-line;occurrence=" .. hits)
    return after
  end
  return line
end, "olp-latin-name-direction")

-- Keep each Łukasiewicz name together. The Polish initial uses Pagella, while
-- the remainder retains the Arabic text face. Grouping both in a Latin run
-- preserves their original advances. The PDF string is the Unicode name.
local first = [[\texorpdfstring{\babelsublr{\L]]
local last = [[ukasiewicz}}{Łukasiewicz}]]
local matches = 0
local carry
luatexbase.add_to_callback("process_input_buffer", function(line)
  local file = status.filename or ""
  if not file:find("content/many%-valued%-logic/") or not file:match("%.tex$") then
    return line
  end
  if carry then
    assert(file == carry and line:match("^ukasiewicz"), "Unpaired name continuation")
    line = line:gsub("^ukasiewicz", last)
    carry = nil
  end
  local updated,n = line:gsub([[\L ukasiewicz]], first.." "..last)
  if (file:match("three%-valued%-logics/goedel%.tex$") or
      file:match("three%-valued%-logics/lukasiewicz%.tex$")) and updated:match([[\L$]]) then
    updated = updated:gsub([[\L$]], first)
    carry = file
    n = n+1
  end
  if n>0 then
    matches = matches+n
    texio.write_nl("OLP-LUKASIEWICZ-SCOPE="..matches)
  end
  return updated
end, "olp-Polish-name-direction")

-- Keep the two names in the Rózsa Péter biography together without
-- replacing any accented letters, changing faces or altering the caption.
local biofile = "content/history/biographies/rozsa-peter.tex"
local names = {[[R\'ozsa Politzer]], [[E\"otv\"os Lor\'and University]]}
luatexbase.add_to_callback("process_input_buffer", function(line)
  local file = status.filename or ""
  if file:sub(-#biofile) ~= biofile then return line end
  for i, name in ipairs(names) do
    local a,b = line:find(name,1,true)
    if a then
      texio.write_nl("OLP-PETER-NAME-SCOPE="..i)
      line = line:sub(1,a-1)..[[\babelsublr{]]..name.."}"..line:sub(b+1)
    end
  end
  return line
end,"olp-Peter-name-direction")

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


-- Only rows whose last dots abut the bottom rule in the Arabic fonts.
local rules = {
  {"/content/first-order-logic/syntax-and-semantics/main-operator.tex",[=[!!^{main operator} & نوع ال!!{formula} & مثال\\]=],[=[!!^{main operator} & نوع ال!!{formula} & مثال\rule[-5.5pt]{0pt}{5.5pt}\\]=]},
  {"/content/normal-modal-logic/frame-definability/properties-accessibility.tex",[=[      {\emph{إذا كانت~$R$ \dots}} & {\emph{فإن \dots{} صادقة في~$\mModel{M}$:}} \\]=],[=[      {\emph{إذا كانت~$R$ \dots}} & {\emph{فإن \dots{} صادقة في~$\mModel{M}$:}} \rule[-5.5pt]{0pt}{5.5pt}\\]=]},
  {"/content/normal-modal-logic/completeness/frame-completeness.tex",[=[        القانوني لـ$\Sigma$ يكون:} \\]=],[=[        القانوني لـ$\Sigma$ يكون:} \rule[-5.5pt]{0pt}{5.5pt}\\]=]},
  {"/content/applied-modal-logic/temporal-logic/properties-accessibility.tex",[=[    {\emph{إذا كانت~$\prec$ \dots}} & {\emph{فإن~\dots{} تصدق في~$\mModel{M}$:}} \\]=],[=[    {\emph{إذا كانت~$\prec$ \dots}} & {\emph{فإن~\dots{} تصدق في~$\mModel{M}$:}} \rule[-5.5pt]{0pt}{5.5pt}\\]=]},
  {"/content/applied-modal-logic/epistemic-logic/properties-accessibility.tex",[=[      {\emph{إذا كانت $R$ \dots}} & {\emph{فإن \dots{} صادقة في~$\mModel{M}$:}} \\]=],[=[      {\emph{إذا كانت $R$ \dots}} & {\emph{فإن \dots{} صادقة في~$\mModel{M}$:}} \rule[-5.5pt]{0pt}{5.5pt}\\]=]},
  {"/content/applied-modal-logic/epistemic-logic/properties-accessibility.tex",[=[           \newline{(الاستبطان الإيجابي)} \\]=],[=[           \newline{(الاستبطان الإيجابي)} \rule[-5.5pt]{0pt}{5.5pt}\\]=]},
  {"/content/applied-modal-logic/epistemic-logic/properties-accessibility.tex",[=[        \newline{(الاستبطان السلبي)} \\]=],[=[        \newline{(الاستبطان السلبي)} \rule[-5.5pt]{0pt}{5.5pt}\\]=]},
  {"/content/proof-theory/propositions-as-types/introduction.tex",[=[    المنطق & البرنامج \\]=],[=[    المنطق & البرنامج \rule[-5.5pt]{0pt}{5.5pt}\\]=]},
  {"/content/proof-theory/propositions-as-types/introduction.tex",[=[    $\lfalse$ & النمط الخالي \\]=],[=[    $\lfalse$ & النمط الخالي \rule[-5.5pt]{0pt}{5.5pt}\\]=]},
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
