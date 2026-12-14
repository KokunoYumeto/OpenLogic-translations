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
