from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
p=Path(__file__).resolve().parent
out=p/'MakerWorld_Post_Assets';out.mkdir(exist_ok=True)
im=Image.new('RGB',(1820,1410),'#F2F5F7');d=ImageDraw.Draw(im)
INK='#193344';BLUE='#176E92';ORANGE='#B75D23'
def font(s,b=False):
    return ImageFont.truetype('/System/Library/Fonts/HelveticaNeue.ttc',s,index=1 if b else 0)
def text(x,y,s,sz=25,color=INK,b=False):
    d.multiline_text((x,y),s,font=font(sz,b),fill=color,spacing=4)
text(48,32,'ASTROMECH V5.1  |  ASSEMBLY GUIDE',48,b=True)
text(50,97,'Metal screws and threaded inserts • separate printed colors • untested prototype',27,'#536E7C')
raw=Image.open(p/'V5_1_Exploded_Print_Parts_UNTESTED.png').convert('RGB')
im.paste(raw.crop((410,0,1250,1200)),(460,151))
def label(x,y,s,target,color=INK):
    b=d.multiline_textbbox((0,0),s,font=font(25,True),spacing=4)
    w=b[2]-b[0]+28;h=b[3]-b[1]+28
    tx,ty=target;tx=460+tx-410;ty=151+ty
    edge=x+w if tx>x+w/2 else x
    d.line([(edge,y+h/2),(edge+25*(1 if tx>edge else -1),y+h/2),(tx,ty)],fill=color,width=4)
    d.ellipse((tx-7,ty-7,tx+7,ty+7),fill=color,outline='white',width=2)
    d.rounded_rectangle((x,y,x+w,y+h),10,fill='white',outline=color,width=2)
    text(x+14,y+10,s,25,color,True)
label(48,200,'Crown vent\nRemovable tape shims',(908,89),BLUE)
label(1315,325,'Dome\n4 × M3 × 10 mm',(1045,328))
label(55,500,'Eye & badge\nThin adhesive tape',(551,528),ORANGE)
label(1315,620,'Color collar\nClamped by dome screws',(1061,513),ORANGE)
label(53,840,'Front service hatch\n4 × M3 × 8 mm',(553,816),BLUE)
label(1320,845,'Chassis\n4 × M2.5 × 16 mm\nfrom underside to spacers',(790,834))
label(1320,1155,'Dock\n4 × M3 × 14 mm\nfrom underneath',(1019,1015),BLUE)
text(48,1348,'12 M3 HEAT-SET INSERTS • 4 STOCK HAT SPACERS • HEAD AND THREAD DIMENSIONS REQUIRE PHYSICAL CONFIRMATION',24,'#536E7C',True)
im.save(out/'V5_1_Assembly_Hardware_UNTESTED.png',optimize=True)
