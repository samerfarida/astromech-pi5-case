"""Create readable labeled illustrations from the Text-to-CAD snapshots."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT=Path(__file__).parent
FONT='/System/Library/Fonts/Avenir Next.ttc'
INK='#183047'
BLUE='#1872AA'
AMBER='#906316'
PURPLE='#6646AB'
GREEN='#146347'

def font(size, bold=False):
    return ImageFont.truetype(FONT,size,index=3 if bold else 0)

def canvas(raw,title,subtitle):
    im=Image.new('RGB',(1600,1220),'#F5F7F9')
    d=ImageDraw.Draw(im)
    d.text((55,32),title,font=font(43,True),fill=INK)
    d.text((58,91),subtitle,font=font(23),fill='#45596C')
    im.paste(Image.open(ROOT/raw).convert('RGB'),(100,145))
    d.text((56,1170),'ASTROMECH V4  •  TEXT-TO-CAD STUDY  •  UNTESTED HARDWARE / CABLE PROXIES',font=font(22,True),fill='#526779')
    return im

def label(im,text,xy,target,color=INK):
    d=ImageDraw.Draw(im)
    x,y=xy; tx,ty=target[0]+100,target[1]+145
    f=font(24,True)
    bounds=d.multiline_textbbox((0,0),text,font=f,spacing=4)
    w=bounds[2]-bounds[0]+30; h=bounds[3]-bounds[1]+28
    # Connect the nearest horizontal edge of the label to the target.
    start=(x+w if tx >= x+w/2 else x,y+h/2)
    elbow=(start[0]+(18 if tx>=start[0] else -18),start[1])
    d.line([start,elbow,(tx,ty)],fill=color,width=4)
    d.ellipse((tx-6,ty-6,tx+6,ty+6),fill=color,outline='white',width=2)
    d.rounded_rectangle((x,y,x+w,y+h),radius=10,fill='#FFFFFF',outline=color,width=2)
    d.multiline_text((x+15,y+10),text,font=f,spacing=4,fill=color)

def save(im,name): im.save(ROOT/name,optimize=True)

im=canvas('Mounted_Stack_raw.png','Pi 5 installed inside the chassis','Dome and two case walls removed for visibility. Electronics sit in their nominal assembled positions.')
label(im,'M.2 HAT+ Standard',(77,207),(753,400),GREEN)
label(im,'2242 NVMe SSD',(1005,209),(873,439),GREEN)
label(im,'PCIe ribbon\nclearance',(1215,350),(965,369),AMBER)
label(im,'Shared Pi/HAT\nspacers',(1180,680),(1045,505),AMBER)
label(im,'Pi 5 board',(1120,940),(795,688),GREEN)
label(im,'4 USB-A cables',(75,925),(533,781),BLUE)
label(im,'Ethernet',(65,680),(485,643),AMBER)
save(im,'V4_Mounted_Pi_Stack_UNTESTED.png')

im=canvas('HAT_Lifted_raw.png','Cooler beneath the M.2 HAT+','HAT and SSD lifted 28 mm to reveal the stack. The lower Pi board remains seated.')
label(im,'SSD',(1090,255),(734,286),GREEN)
label(im,'M.2 HAT+ board',(57,240),(575,345),GREEN)
label(im,'Active Cooler\n(illustrative fins)',(70,575),(656,493),'#536B80')
label(im,'Shared spacer',(1210,655),(925,502),AMBER)
label(im,'Pi 5 PCB',(1126,845),(864,597),GREEN)
label(im,'Printed mounting\nboss',(1095,965),(719,681),INK)
save(im,'V4_Cooler_HAT_Exploded_UNTESTED.png')

im=canvas('Cables_Rear_raw.png','Rear and left cable exits','Viewed from behind. The front sensor face remains cable-free.')
label(im,'USB-C power',(45,578),(389,625),'#434D59')
label(im,'2 micro-HDMI',(48,842),(458,687),PURPLE)
label(im,'4 USB-A cables',(1210,796),(1053,747),BLUE)
label(im,'Ethernet',(945,1040),(936,797),AMBER)
save(im,'V4_Exterior_Cable_Exits_UNTESTED.png')

im=canvas('Cables_Top_raw.png','Desk layout, viewed from above','The front is at the bottom. Straight sample leads indicate where each cable leaves the enclosure.')
label(im,'REAR • HDMI 1',(375,158),(800,145),PURPLE)
label(im,'HDMI 0',(720,170),(886,104),PURPLE)
label(im,'USB-C power',(1180,165),(979,104),'#434D59')
label(im,'LEFT • Ethernet',(45,510),(275,503),AMBER)
label(im,'USB-A (2 stacked pairs)',(45,925),(275,738),BLUE)
label(im,'RIGHT • power button',(1138,503),(1138,552),INK)
label(im,'microSD access',(1160,695),(1135,620),INK)
label(im,'FRONT • no cables',(525,1070),(777,948),GREEN)
save(im,'V4_Desk_IO_Map_UNTESTED.png')
