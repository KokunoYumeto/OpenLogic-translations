# SPDX-License-Identifier: MIT
"""Create contact sheets from reviewed-target renders without reducing the resolution of archived individual views."""
import csv,hashlib,sys,math,json
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
sys.path.append(str(Path(__file__).resolve().parents[1]))
from inputs import digest
from pages import out
def sheets(t,start,end,cols=4,rows=3,width=358):
 src=out/'builds'/t/'view'
 outputs=out/'builds'/t/'sheets';outputs.mkdir(exist_ok=True)
 a=Image.open(src/f'{start:04d}.png');height=round(width*a.height/a.width)
 font=ImageFont.truetype("DejaVuSans.ttf",16)
 for i in range(start,end+1,cols*rows):
  last=min(i+cols*rows-1,end)
  contact=Image.new('RGB',((width+4)*cols,(height+26)*math.ceil((last-i+1)/cols)),(225,230,236));d=ImageDraw.Draw(contact)
  for pg in range(i,last+1):
   f=src/f'{pg:04d}.png';im=Image.open(f).convert('RGB')
   im.thumbnail((width,height),Image.Resampling.LANCZOS)
   col,row=(pg-i)%cols,(pg-i)//cols;x=col*(width+4)+2;y=row*(height+26)
   d.text((x+5,y+2),f'{t}  {pg}',font=font,fill=(22,40,68))
   contact.paste(im,(x,y+23))
  dest=outputs/f'{i:04d}-{last:04d}.jpg'
  contact.save(dest,quality=91,subsampling=0)
  print(dest.name,digest(dest))
if __name__=='__main__':sheets(sys.argv[1],*map(int,sys.argv[2:]))
