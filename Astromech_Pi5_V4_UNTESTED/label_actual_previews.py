"""Annotate rendered view-only images, distinguishing actual Pi geometry from stand-ins."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
ROOT=Path(__file__).parent
FONT='/System/Library/Fonts/Avenir Next.ttc'
def f(size,bold=False): return ImageFont.truetype(FONT,size,index=0 if not bold else 1)
INK='#21394A'
def base(raw,title,subtitle):
    im=Image.new('RGB',(1740,1370),'#F2F5F7');d=ImageDraw.Draw(im)
    d.text((55,25),title,font=f(48,True),fill=INK)
    d.text((58,93),subtitle,font=f(25),fill='#436070')
    im.paste(Image.open(ROOT/raw).convert('RGB'),(120,142))
    d.text((57,1270),'V4 • ACTUAL RASPBERRY PI 5 STEP • COOLER, HAT, SSD AND CABLES ILLUSTRATIVE',font=f(25,True),fill=INK)
    d.text((58,1311),'CAD study only — physical cable seating, thermal performance and print fit remain untested.',font=f(23),fill='#516674')
    return im
def tag(im,text,xy,target,color=INK):
    d=ImageDraw.Draw(im);x,y=xy;tx,ty=target[0]+120,target[1]+142
    ft=f(25,True);b=d.multiline_textbbox((0,0),text,font=ft,spacing=2);w=b[2]-b[0]+30;h=b[3]-b[1]+26
    edge=x+w if tx>x+w/2 else x
    d.line([(edge,y+h/2),(edge+(19 if tx>edge else -19),y+h/2),(tx,ty)],fill=color,width=4)
    d.ellipse((tx-7,ty-7,tx+7,ty+7),fill=color,outline='white',width=2)
    d.rounded_rectangle((x,y,x+w,y+h),9,fill='#FFFFFF',outline=color,width=2)
    d.multiline_text((x+15,y+8),text,font=ft,spacing=2,fill=color)
green='#246948';blue='#185F9B';purple='#6548A3';amber='#936011'
im=base('Actual_Pi_Cutaway_raw.png','Actual Pi 5 mounted • all eight leads connected','Rear-left cutaway, with dome and two wall sections removed solely for viewing.')
tag(im,'M.2 HAT+ Standard\nillustrative board',(64,182),(610,382),green)
tag(im,'2242 NVMe SSD',(1180,178),(755,370),green)
tag(im,'PCIe ribbon\nclearance',(80,360),(555,300),amber)
tag(im,'Active Cooler\nillustrative fins',(64,540),(675,527),'#506878')
tag(im,'USB-C power',(54,820),(276,593))
tag(im,'2 micro-HDMI',(70,1000),(389,672),purple)
tag(im,'4 USB-A',(1430,795),(1194,688),blue)
tag(im,'Ethernet',(1370,1050),(1080,713),amber)
tag(im,'Actual vendor Pi 5 PCB',(565,1100),(784,654),green)
im.save(ROOT/'V4_Actual_Pi_All_8_Cables_Cutaway_UNTESTED.png',optimize=True)
im=base('Actual_Pi_Stack_raw.png','Actual Pi 5 • installed cooler and HAT stack','Front-left cutaway. The HAT is seated in its nominal position above the Active Cooler.')
tag(im,'M.2 HAT+ Standard',(75,250),(688,424),green)
tag(im,'SSD',(1160,220),(842,405),green)
tag(im,'Active Cooler\nillustrative fins',(1290,570),(1080,514),'#506878')
tag(im,'Shared spacer',(1360,745),(1155,501),amber)
tag(im,'Actual vendor Pi 5 PCB',(1125,1090),(1088,580),green)
tag(im,'Actual stacked\nUSB-A receptacles',(45,800),(725,545),'#506878')
tag(im,'Stand leg clearance',(80,1095),(680,624))
im.save(ROOT/'V4_Actual_Pi_Cooler_HAT_Installed_UNTESTED.png',optimize=True)
im=base('Actual_Pi_Exterior_raw.png','Astromech V4 • all eight cable exits','Rear and left side shown with the fully assembled outer case. Front remains cable-free.')
tag(im,'Rear USB-C power',(55,710),(382,719))
tag(im,'Rear micro-HDMI ×2',(60,1040),(447,790),purple)
tag(im,'Left USB-A ×4',(1360,710),(1151,808),blue)
tag(im,'Left Ethernet',(1250,1070),(1012,839),amber)
im.save(ROOT/'V4_Actual_Pi_Exterior_All_8_Cables_UNTESTED.png',optimize=True)
