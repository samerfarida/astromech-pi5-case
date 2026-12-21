"""Annotate actual-vendor Pi+HAT renders with verified and provisional fit facts."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
ROOT=Path(__file__).parent
FONT='/System/Library/Fonts/Avenir Next.ttc'
def f(size,bold=False):return ImageFont.truetype(FONT,size,index=1 if bold else 0)
INK='#203A4A';GREEN='#246948';BLUE='#185F9B';PURPLE='#6548A3';AMBER='#956119';RED='#A3322C'
def base(raw,title,subtitle,footer):
    im=Image.new('RGB',(1740,1370),'#F2F5F7');d=ImageDraw.Draw(im)
    d.text((55,25),title,font=f(44,True),fill=INK)
    d.text((58,91),subtitle,font=f(24),fill='#436070')
    im.paste(Image.open(ROOT/raw).convert('RGB'),(120,142))
    d.text((57,1260),footer,font=f(23,True),fill=INK)
    d.text((58,1303),'PRE-PRINT CAD STUDY • DRAWING-BASED COOLER ILLUSTRATION • PHYSICAL FIT AND TEMPERATURE UNTESTED',font=f(23,True),fill=RED)
    return im
def tag(im,text,xy,target,color=INK):
    d=ImageDraw.Draw(im);x,y=xy;tx,ty=target[0]+120,target[1]+142
    ft=f(24,True);b=d.multiline_textbbox((0,0),text,font=ft,spacing=2);w=b[2]-b[0]+30;h=b[3]-b[1]+26
    edge=x+w if tx>x+w/2 else x
    d.line([(edge,y+h/2),(edge+(19 if tx>edge else -19),y+h/2),(tx,ty)],fill=color,width=4)
    d.ellipse((tx-7,ty-7,tx+7,ty+7),fill=color,outline='white',width=2)
    d.rounded_rectangle((x,y,x+w,y+h),9,fill='#FFFFFF',outline=color,width=2)
    d.multiline_text((x+15,y+8),text,font=ft,spacing=2,fill=color)

im=base('V5_3_Cutaway_raw.png','Astromech V5.3 • stock hardware fit review','Actual Pi 5 and HAT+ STEP geometry, cooler illustrated from the official drawing.',
        'V5.3 COOLER-CHASSIS GAP 1.51 mm • EIGHT MODELED CABLES CLEAR THE DOCK')
tag(im,'Actual M.2 HAT+\nStandard STEP',(64,182),(606,385),GREEN)
tag(im,'2242 SSD\nsize allowance',(1180,178),(784,396),GREEN)
tag(im,'Official HAT FFC\nconnector',(80,350),(632,334),AMBER)
tag(im,'Active Cooler\ndrawing illustration',(64,550),(654,497),'#506878')
tag(im,'USB-C power',(54,820),(276,593))
tag(im,'2 micro-HDMI',(70,1000),(389,672),PURPLE)
tag(im,'4 USB-A',(1430,795),(1194,688),BLUE)
tag(im,'Ethernet',(1370,1050),(1080,713),AMBER)
tag(im,'Actual Pi 5 PCB',(565,1100),(784,654),GREEN)
im.save(ROOT/'MakerWorld_Post_Assets/V5_3_Cutaway_All_8_Cables_UNTESTED.png',optimize=True)

im=base('V5_3_All_Cables_Exterior_raw.png','Astromech V5.3 • cable-free front','Rear power and two micro-HDMI. Left-side Ethernet and four USB-A.', 
        'MINIMUM MODELED CABLE-TO-STAND GAP 2.51 mm • VENTED CROWN AND SIDE WALLS')
tag(im,'USB-C power',(55,845),(235,738),INK)
tag(im,'2 micro-HDMI',(70,1050),(391,805),PURPLE)
tag(im,'4 USB-A',(1420,815),(1192,735),BLUE)
tag(im,'Ethernet',(1360,1025),(1073,853),AMBER)
tag(im,'Enlarged crown vents',(55,220),(779,85),'#506878')
tag(im,'Enlarged side vents',(1320,350),(1055,600),'#506878')
im.save(ROOT/'MakerWorld_Post_Assets/V5_3_Cable_Exits_UNTESTED.png',optimize=True)
