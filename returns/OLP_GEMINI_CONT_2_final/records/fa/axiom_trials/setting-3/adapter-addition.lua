
-- Reserve room for the terminal box on the long derivation equivalence.
luatexbase.add_to_callback("process_input_buffer",function(line)
  local name="/content/incompleteness/arithmetization-syntax/proofs-in-ax.tex"
  if line:gsub("%s+$","")==[=[  \fn{Deriv}(d) \defiff \fn{Seq}(d)\land \len{d}>0\land]=] and (status.filename or ""):sub(-#name)==name then
    texio.write_nl("OLP-AXIOM-DISPLAY-QED=compact")
    return [=[\textstyle\thinmuskip=1mu\relax\medmuskip=1mu\relax\thickmuskip=1mu\relax ]=]..line
  end
  return line
end,"olp-fa-axiom-display")
