"""Create an annotated engineering preview from CAD and the static geometry study."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import json,itertools
p=Path(__file__).resolve().parent;g=p/'MakerWorld_Post_Assets'
r=json.loads((p/'stability_report.json').read_text())
f=json.loads((p/'leg_fit_report.json').read_text())
im=Image.new('RGB',(1800,1270),'#F3F6F7');d=ImageDraw.Draw(im)
ink='#193344';blue='#176E92';muted='#546C78';orange='#C66C28'
def font(size,b=False):return ImageFont.truetype('/System/Library/Fonts/HelveticaNeue.ttc',size,index=1 if b else 0)
def txt(x,y,t,size=26,c=ink,b=False):d.multiline_text((x,y),t,font=font(size,b),fill=c,spacing=5)
txt(50,30,'ASTROMECH V5.3  |  ANGLED LINKAGE DOCK',46,b=True)
txt(52,95,'Original mechanical knee housings and swept legs • static CAD stability study',27,muted)
raw=Image.open(g/'V5_3_Angled_Linkage_Assembly_UNTESTED.png').convert('RGB');raw.thumbnail((1000,750));im.paste(raw,(30,160))
side=Image.open(g/'V5_3_Right_Side_UNTESTED.png').convert('RGB');side=side.crop((470,625,1115,1175));side.thumbnail((385,310));im.paste(side,(60,900))
txt(488,944,'Swept upper and lower links',27,b=True)
txt(488,992,'Solid static knee housings',26,muted)
txt(488,1036,'Recessed color inserts',26,muted)
txt(488,1080,'145 × 91 mm floor footprint',26,blue,True)
txt(1070,164,'Static contact geometry',34,b=True)
# Conservative support rectangle and projected center of mass for the 32 assumed scenarios.
x0,y0,x1,y1=1080,275,1710,670
def transform(x,y):return (x0+(x+72.5)/145*(x1-x0),y1-(y+47.5)/91*(y1-y0))
d.rounded_rectangle((x0,y0,x1,y1),radius=5,fill='#DCEAF0',outline=blue,width=4)
# Actual dock pod contact strip areas.
for a,b in [(-72.5,-47.5),(47.5,72.5)]:
    xlo,_=transform(a,0);xhi,_=transform(b,0);d.rectangle((xlo,y0,xhi,y1),fill='#A4BFCD')
printed=r['uniform_printed_COM_mm']
for pm,em,ex,ey,ez in itertools.product((150,230),(50,140),(-40,40),(-25,25),(15,42)):
    x=(pm*printed[0]+em*ex)/(pm+em);y=(pm*printed[1]+em*ey)/(pm+em)
    tx,ty=transform(x,y);d.ellipse((tx-5,ty-5,tx+5,ty+5),fill=orange)
txt(1080,232,'Rear   +Y',23,muted);txt(1080,679,'Front   −Y',23,muted)
txt(1110,716,'Orange dots = assumed loaded COM projections',23,muted)
txt(1070,777,'Minimum edge margin',29,b=True)
txt(1070,814,f'{r["worst_COM_edge_margin_mm"]:.1f} mm',45,blue,True)
txt(1070,884,'Smallest modeled plug-to-dock gap',29,b=True)
txt(1070,921,f'{f["minimum_cable_to_dock_mm"]:.2f} mm',45,blue,True)
txt(1070,996,'Dock intake section remains 2,116 mm²',25,muted,True)
txt(1070,1050,'Mass and cable force are assumptions.\nPhysical tipping, adhesion and strength remain untested.',24,muted)
txt(52,1226,'CAD PROTOTYPE  •  NO PHYSICAL STABILITY OR LOAD TESTS  •  NO PRINT STARTED',23,muted,True)
im.save(g/'V5_3_Stability_Cable_Study_UNTESTED.png',optimize=True)
