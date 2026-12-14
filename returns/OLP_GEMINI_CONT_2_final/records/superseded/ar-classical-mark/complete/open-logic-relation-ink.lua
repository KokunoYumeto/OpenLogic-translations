-- SPDX-License-Identifier: MIT
-- In right-to-left TeX mathematics the native CMSY negation has zero
-- advance. Align its ink to the following relation without touching widths.
-- Slots 48 through 57 contain symbols, not a sequence of decimal digits.
-- Mark only these native symbols as already directed in the Babel basic
-- scanner. Otherwise it groups successive relation signs into an LTR run.
local glyph = node.id('glyph')
local hlist = node.id('hlist')
local vlist = node.id('vlist')
local function protect(head)
 for n in node.traverse(head) do
  if n.id == glyph and n.char >= 48 and n.char <= 57 then
   local f=font.getfont(n.font)
   if f and string.match(f.name, '^cmsy%d+$') then
    node.set_attribute(n, Babel.attr_dir, 128)
    local following=n.next
    if n.char == 54 and n.width == 0 and n.xoffset == 0 and following and following.id == glyph then
      -- The kernel builds the semantic tack from a short vertical bar
      -- followed by a negative join and an equality. Use the full
      -- relation advance in this case. For simple relations center
      -- the slash on the actual glyph, including at script size.
      local emrel=f.characters[119].width
      local width=following.width
      if following.char == 106 and following.font == n.font then
        width=emrel
      end
      n.xoffset=math.floor((emrel+width)/2+0.5)
    end
   end
  elseif n.id == hlist or n.id == vlist then
   if n.head and n.dir == 'TRT' then protect(n.head) end
  end
 end
end
return protect
