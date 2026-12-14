# SPDX-License-Identifier: MIT
"""Probe relation overlays on directed mathematical lists.
Replay in clean scratch with 7 ctrl, 7 fixed (intermediate) and 8 fixed.
The control uses the original native callback from the supplied tree.
"""
from order_probe import *
CORE='open-logic-rtl-math.tex'
LUA='open-logic-relation-ink.lua'
def draft(src,v):
 if v=='ctrl':
  shutil.copyfile(HOME/'trees/ar-classical'/CORE,src/CORE)
  (src/LUA).unlink(missing_ok=True)
  return
 assert v=='fixed'
 if sys.argv[1]=='7':
  shutil.copyfile(HOME/'run/records/ar-classical/proof_trials/overlay/short-tack'/LUA,src/LUA)
if __name__=='__main__':build('overlay'+sys.argv[1],sys.argv[2],draft,[7,14,16,205,206,207,298])
