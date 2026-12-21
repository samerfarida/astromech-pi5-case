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
    d.text((58,1303),'PRE-PRINT CAD STUDY • THIRD-PARTY COOLER REFERENCE • PHYSICAL FIT AND TEMPERATURE UNTESTED',font=f(23,True),fill=RED)
    return im
def tag(im,text,xy,target,color=INK):
    d=ImageDraw.Draw(im);x,y=xy;tx,ty=target[0]+120,target[1]+142
    ft=f(24,True);b=d.multiline_textbbox((0,0),text,font=ft,spacing=2);w=b[2]-b[0]+30;h=b[3]-b[1]+26
    edge=x+w if tx>x+w/2 else x
    d.line([(edge,y+h/2),(edge+(19 if tx>edge else -19),y+h/2),(tx,ty)],fill=color,width=4)
    d.ellipse((tx-7,ty-7,tx+7,ty+7),fill=color,outline='white',width=2)
    d.rounded_rectangle((x,y,x+w,y+h),9,fill='#FFFFFF',outline=color,width=2)
    d.multiline_text((x+15,y+8),text,font=ft,spacing=2,fill=color)

im=base('CoolerReview_Public_Cutaway_raw.png','Astromech V4 • cooler clearance reviewed','Actual Pi 5 and HAT+ STEP geometry, cooler illustrated from the official drawing.',
        'REFINED RIBBON: 4.54 mm MIN. TO THIRD-PARTY COOLER CAD • EIGHT CABLES CLEAR STAND')
tag(im,'Actual M.2 HAT+\nStandard STEP',(64,182),(606,385),GREEN)
tag(im,'2242 SSD\nsize allowance',(1180,178),(784,396),GREEN)
tag(im,'Official HAT FFC\nconnector',(80,350),(632,334),AMBER)
tag(im,'Active Cooler\ndrawing illustration',(64,550),(654,497),'#506878')
tag(im,'USB-C power',(54,820),(276,593))
tag(im,'2 micro-HDMI',(70,1000),(389,672),PURPLE)
tag(im,'4 USB-A',(1430,795),(1194,688),BLUE)
tag(im,'Ethernet',(1370,1050),(1080,713),AMBER)
tag(im,'Actual Pi 5 PCB',(565,1100),(784,654),GREEN)
im.save(ROOT/'V4_Cooler_Reviewed_All_8_Cables_UNTESTED.png',optimize=True)
im=base('CoolerReview_Public_Stack_raw.png','Installed cooler and official M.2 HAT+','The referenced cooler fits under the actual HAT with modeled clearance.',
        'THIRD-PARTY CAD: 0.46 mm MIN. TO HAT • 0.41 mm TO CHASSIS • PHYSICAL CHECK REQUIRED')
tag(im,'Actual M.2 HAT+', (75,250),(668,445),GREEN)
tag(im,'2242 SSD allowance',(1160,220),(801,407),GREEN)
tag(im,'Active Cooler\ndrawing illustration',(1290,570),(1080,514),'#506878')
tag(im,'Shared spacer',(1360,745),(1155,501),AMBER)
tag(im,'Actual Pi 5 PCB',(1125,1090),(1088,580),GREEN)
tag(im,'Vendor USB-A\nreceptacles',(45,800),(725,545),'#506878')
tag(im,'Stand leg clearance',(80,1095),(680,624))
im.save(ROOT/'V4_Cooler_Reviewed_Stack_UNTESTED.png',optimize=True)
im=base('CoolerReview_Public_Ribbon_raw.png','Refined PCIe ribbon route • digitally clear','Actual Pi and HAT CAD. Cooler is an independent drawing-based illustration.',
        '3.5 mm TRIAL BEND • 4.54 mm TO DETAILED COOLER CAD • 12.65 mm TO CHASSIS')
tag(im,'Actual HAT+ PCB',(60,185),(650,335),GREEN)
tag(im,'2242 SSD\nexposed allowance',(1190,195),(789,372),GREEN)
tag(im,'Vendor M.2 receptacle',(1200,520),(751,509),INK)
tag(im,'Vendor HAT FFC',(70,495),(609,557),AMBER)
tag(im,'Trial ribbon\n3.5 mm bend radius',(62,755),(588,652),AMBER)
tag(im,'Vendor Pi FFC',(67,1065),(590,764),AMBER)
tag(im,'Active Cooler\ndrawing illustration',(1220,870),(859,687),'#506878')
tag(im,'Actual Pi board',(1090,1100),(837,825),GREEN)
im.save(ROOT/'V4_Cooler_Reviewed_Ribbon_UNTESTED.png',optimize=True)
if (ROOT/'CoolerReview_Detailed_Local_raw.png').exists() and (ROOT/'CoolerReview_Detailed_Ribbon_Local_raw.png').exists():
    im=base('CoolerReview_Detailed_Local_raw.png','Detailed cooler reference • actual Pi and HAT','Ruiz Brothers / Adafruit cooler CAD aligned to the Raspberry Pi mounting holes.',
            'LOCAL CAD STUDY • SOURCE COMPARISON / 4.54 mm RIBBON CLEARANCE')
    tag(im,'Actual M.2 HAT+', (75,250),(668,405),GREEN)
    tag(im,'2242 SSD allowance',(1160,220),(801,397),GREEN)
    tag(im,'Detailed third-party\ncooler CAD',(64,610),(654,497),'#506878')
    tag(im,'Actual Pi 5 board',(1125,1090),(784,654),GREEN)
    im.save(ROOT/'V4_Detailed_Cooler_Reference_LOCAL_UNTESTED.png',optimize=True)
    im=base('CoolerReview_Detailed_Ribbon_Local_raw.png','Detailed cooler CAD • refined PCIe ribbon','Exact third-party cooler reference, official Pi and HAT boards, illustrative SSD and trial ribbon.',
            '3.5 mm TRIAL BEND • ZERO MODELED INTERSECTION • 4.54 mm TO REFERENCE COOLER')
    tag(im,'Actual HAT+ PCB',(60,185),(650,335),GREEN)
    tag(im,'2242 SSD allowance',(1190,195),(789,372),GREEN)
    tag(im,'Trial ribbon',(62,755),(588,652),AMBER)
    tag(im,'Detailed cooler\nreference',(1200,840),(859,687),'#506878')
    tag(im,'Pi 5 PCB',(1090,1100),(837,825),GREEN)
    im.save(ROOT/'V4_Detailed_Cooler_Ribbon_LOCAL_UNTESTED.png',optimize=True)
