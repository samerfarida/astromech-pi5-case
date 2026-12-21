"""Generate the V5.6 assembly and validation PDF using ReportLab and current CAD illustrations."""
from pathlib import Path
from io import BytesIO
from xml.sax.saxutils import escape

from PIL import Image
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas
from reportlab.platypus import Paragraph, Table, TableStyle
from reportlab.graphics.barcode.qr import QrCodeWidget
from reportlab.graphics.shapes import Drawing
from reportlab.graphics import renderPDF

ROOT = Path(__file__).resolve().parent
ASSETS = ROOT / 'MakerWorld_Post_Assets'
ILL = ASSETS / 'Guide_Illustrations'
OUTPUT = ROOT / 'V5_6_Assembly_Technical_Guide_UNTESTED.pdf'
W, H = A4
M = 38
CW = W - 2*M
NAVY = colors.HexColor('#142331')
INK = colors.HexColor('#20313E')
MUTED = colors.HexColor('#526575')
TEAL = colors.HexColor('#007D70')
GREEN = colors.HexColor('#DFF4EF')
ORANGE = colors.HexColor('#DB691F')
AMBER = colors.HexColor('#FFF1DD')
PAPER = colors.HexColor('#F0F4F6')
LINE = colors.HexColor('#D3DDE3')
WHITE = colors.white
GOLD = colors.HexColor('#C58832')
B = 'ArialB'
F = 'Arial'
fonts = Path('/System/Library/Fonts/Supplemental')
pdfmetrics.registerFont(TTFont(F, str(fonts/'Arial.ttf')))
pdfmetrics.registerFont(TTFont(B, str(fonts/'Arial Bold.ttf')))
pdfmetrics.registerFontFamily(F, normal=F, bold=B, italic=F, boldItalic=B)
styles={}
for name,size,leading,color,font in [
    ('body',10.7,14.4,INK,F), ('small',9.2,12.4,MUTED,F),
    ('caption',9.0,11.8,MUTED,F), ('section',13.5,17,TEAL,B),
    ('step',11.5,14,INK,B), ('intro',11.4,15.5,MUTED,F),
    ('table',9.7,12.5,INK,F), ('tablehead',9.5,12,WHITE,B),
    ('call',10.3,14,INK,F), ('white',13,18,WHITE,F),
    ('cover',34,38,WHITE,B), ('white_small',10,14,WHITE,F),
]:
    styles[name]=ParagraphStyle(name,fontName=font,fontSize=size,leading=leading,textColor=color,spaceAfter=0,allowWidows=0,allowOrphans=0)
c=canvas.Canvas(str(OUTPUT),pagesize=A4,pageCompression=1)
c.setTitle('Astromech Pi 5 V5.6 Assembly and Validation Guide')
c.setAuthor('Astromech Pi 5 Open Hardware Project')
c.setSubject('Technical assembly, fastener and adhesive placement guide - untested prototype')
c.setKeywords('Raspberry Pi 5, V5.6, M.2 HAT+, 3D printing, assembly, heat-set inserts')
TOTAL=23
y=0
page=0
section_name=''
image_cache={}
def para(text, x, top, width, style='body'):
    p=Paragraph(text,styles[style]);_,h=p.wrap(width, H);p.drawOn(c,x,top-h);return h
def p(text,style='body',gap=7):
    global y
    y-=para(text,M,y,CW,style)+gap
def heading(text):
    global y
    y-=para(text,M,y,CW,'section')+5
def rule():
    global y
    c.setStrokeColor(LINE);c.setLineWidth(.6);c.line(M,y,M+CW,y);y-=10
def foot():
    c.setStrokeColor(LINE);c.setLineWidth(.5);c.line(M,43,W-M,43)
    c.setFillColor(MUTED);c.setFont(F,8.4);c.drawString(M,27,'V5.6  |  TECHNICAL ASSEMBLY  |  UNTESTED PROTOTYPE')
    c.setFont(B,8.4);c.drawRightString(W-M,27,f'{page:02d} / {TOTAL}');c.showPage()
def begin(title,category,subtitle='',bookmark=None):
    global y,page,section_name
    page+=1;section_name=category
    c.bookmarkPage(bookmark or f'p{page}');c.addOutlineEntry(f'{page:02d}  {title}',bookmark or f'p{page}',0,False)
    c.setFillColor(NAVY);c.rect(0,H-58,W,58,stroke=0,fill=1)
    c.setFillColor(ORANGE);c.rect(M,H-58,4,58,stroke=0,fill=1)
    c.setFont(B,12);c.setFillColor(WHITE);c.drawString(M+13,H-33,'ASTROMECH / PI 5')
    c.setFont(F,9);c.drawRightString(W-M,H-33,f'V5.6    {category.upper()}')
    y=H-82
    title_style=ParagraphStyle('title',fontName=B,fontSize=25,leading=29,textColor=NAVY,spaceAfter=0)
    title_p=Paragraph(escape(title),title_style);_,h=title_p.wrap(CW,H);title_p.drawOn(c,M,y-h);y-=h+8
    if subtitle:y-=para(subtitle,M,y,CW,'intro')+12
    else:y-=5
def end():
    if y<54:raise RuntimeError(f'Page {page} overflow ({y:.1f}) in {section_name}')
    foot()
def image_reader(path):
    path=Path(path)
    if path not in image_cache:
        im=Image.open(path).convert('RGB')
        if im.width>1800 or im.height>1800:im.thumbnail((1800,1800),Image.Resampling.LANCZOS)
        buf=BytesIO();im.save(buf,format='JPEG',quality=90,optimize=True);buf.seek(0)
        image_cache[path]=(ImageReader(buf),im.size,buf)
    return image_cache[path][0:2]
def image(path,x,top,w,h,background=PAPER):
    reader,(iw,ih)=image_reader(path)
    c.setFillColor(background);c.roundRect(x,top-h,w,h,4,stroke=0,fill=1)
    scale=min(w/iw,h/ih);sw,sh=iw*scale,ih*scale
    c.drawImage(reader,x+(w-sw)/2,top-h+(h-sh)/2,sw,sh,mask='auto')
def figure(path,caption,height=278):
    global y
    image(path,M,y,CW,height);y-=height+6
    y-=para(caption,M,y,CW,'caption')+10
def pair(a,b,height=176):
    global y
    gap=12;w=(CW-gap)/2
    image(a[0],M,y,w,height);image(b[0],M+w+gap,y,w,height)
    y-=height+6
    h1=para(a[1],M,y,w,'caption');h2=para(b[1],M+w+gap,y,w,'caption')
    y-=max(h1,h2)+10
def quad(entries,height=130):
    pair(entries[0],entries[1],height);pair(entries[2],entries[3],height)
def step(number,title,body):
    global y
    c.setFillColor(TEAL);c.roundRect(M,y-18,24,18,4,fill=1,stroke=0)
    c.setFont(B,9);c.setFillColor(WHITE);c.drawCentredString(M+12,y-12,str(number))
    x=M+33;w=CW-33
    h=para(title,x,y,w,'step');h2=para(body,x,y-h-2,w,'body')
    y-=h+h2+9
def bullet(text,check=False):
    global y
    if check:
        c.setStrokeColor(TEAL);c.setLineWidth(1);c.rect(M+1,y-11,9,9,stroke=1,fill=0)
    else:
        c.setFillColor(TEAL);c.circle(M+5,y-7,2.5,stroke=0,fill=1)
    y-=para(text,M+17,y,CW-17,'body')+5
def callout(title,body,kind='info'):
    global y
    color=TEAL if kind=='info' else ORANGE;fill=GREEN if kind=='info' else AMBER
    w=CW-24
    ph=Paragraph(body,styles['call']);_,bh=ph.wrap(w,H)
    height=bh+34
    c.setFillColor(fill);c.roundRect(M,y-height,CW,height,5,stroke=0,fill=1)
    c.setFillColor(color);c.rect(M,y-height,4,height,stroke=0,fill=1)
    c.setFont(B,11);c.drawString(M+12,y-16,title)
    ph.drawOn(c,M+12,y-25-bh)
    y-=height+10
def table(headers,rows,widths):
    global y
    cells=[[Paragraph(escape(str(x)),styles['tablehead']) for x in headers]]
    for row in rows:cells.append([Paragraph(str(x),styles['table']) for x in row])
    t=Table(cells,colWidths=widths,repeatRows=1,hAlign='LEFT')
    t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),NAVY),('ROWBACKGROUNDS',(0,1),(-1,-1),[WHITE,PAPER]),
        ('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),7),('RIGHTPADDING',(0,0),(-1,-1),7),
        ('TOPPADDING',(0,0),(-1,-1),6),('BOTTOMPADDING',(0,0),(-1,-1),6),('LINEBELOW',(0,0),(-1,-1),.4,LINE)]))
    _,th=t.wrap(CW,H);t.drawOn(c,M,y-th);y-=th+10
def qr(url,x,top,size):
    q=QrCodeWidget(url);bounds=q.getBounds();bwidth=bounds[2]-bounds[0];bheight=bounds[3]-bounds[1]
    d=Drawing(size,size,transform=[size/bwidth,0,0,size/bheight,0,0]);d.add(q);renderPDF.draw(d,c,x,top-size)
    c.linkURL(url,(x,top-size,x+size,top),relative=0)
def img(name):return ILL/name
def gal(name):return ASSETS/name
def section_diagram():
    global y
    h=164
    c.setFillColor(PAPER);c.roundRect(M,y-h,CW,h,5,fill=1,stroke=0)
    x=M+38;top=y-20;floor=top-133;cx=x+64
    # Sectioned boss with nominal blind bore and insert shown in gold.
    c.setFillColor(colors.HexColor('#C8D3D9'));c.rect(x+25,floor,78,98,stroke=0,fill=1)
    c.setFillColor(WHITE);c.rect(cx-13,floor+34,26,64,stroke=0,fill=1)
    c.setFillColor(GOLD);c.rect(cx-14,floor+57,8,41,stroke=0,fill=1);c.rect(cx+6,floor+57,8,41,stroke=0,fill=1)
    c.setFillColor(colors.HexColor('#3A916A'));c.rect(x+12,floor+98,104,12,stroke=0,fill=1)
    c.setFillColor(colors.HexColor('#778B9B'));c.rect(cx-5,floor+40,10,70,stroke=0,fill=1);c.rect(cx-15,floor+110,30,10,stroke=0,fill=1)
    c.setStrokeColor(INK);c.setLineWidth(.75);c.line(cx+15,floor+116,M+176,floor+116);c.line(cx+16,floor+79,M+176,floor+79);c.line(cx+13,floor+35,M+176,floor+35)
    para('<b>M2.5 x 6 mm screw</b><br/>0.876 mm modeled tip clearance with vendor PCB',M+181,floor+124,CW-190,'small')
    para('<b>4 mm brass insert</b><br/>Flush top; Ø3.3 mm calibrated pilot',M+181,floor+85,CW-190,'small')
    para('<b>5.6 mm total blind depth</b><br/>Ø2.8 mm lower tip relief',M+181,floor+41,CW-190,'small')
    y-=h+6;y-=para('Section schematic, not to scale. Nominal 1.6 mm PCB yields 1.2 mm tip clearance; modeled 1.276 mm PCB yields 0.876 mm.',M,y,CW,'caption')+8

# 01 Cover
page=1;c.bookmarkPage('p1');c.addOutlineEntry('01  Cover','p1',0,False)
c.setFillColor(NAVY);c.rect(0,0,W,H,fill=1,stroke=0)
c.setFillColor(ORANGE);c.rect(M,H-82,5,49,fill=1,stroke=0)
c.setFillColor(WHITE);c.setFont(B,16);c.drawString(M+15,H-53,'ASTROMECH / PI 5')
c.setFont(F,11);c.drawRightString(W-M,H-53,'V5.6  |  GUIDE REV 1.2')
para('Assembly &amp;<br/>validation manual',M,H-108,CW,'cover')
para('An illustrated technical guide for the Raspberry Pi 5 upright enclosure',M,H-204,CW,'white')
image(gal('V5_6_Single_Color_Assembly_Front_UNTESTED.png'),M,H-248,CW,343,NAVY)
c.setFillColor(ORANGE);c.roundRect(M,229,186,28,4,stroke=0,fill=1);c.setFillColor(WHITE);c.setFont(B,11);c.drawCentredString(M+93,239,'UNTESTED PROTOTYPE')
para('Two independent mounting options<br/><b>Pi-only / official M.2 HAT+ Standard</b>',M,209,CW,'white')
para('Complete fastener inventory, coupon calibration, assembly order, optional accessory bonding, I/O access, and validation checks.',M,155,CW,'white_small')
c.setStrokeColor(colors.HexColor('#597280'));c.line(M,53,W-M,53)
c.setFont(F,9);c.setFillColor(WHITE);c.drawString(M,34,'Open-source case project  |  All dimensions in mm unless stated')
c.setFont(B,9);c.drawRightString(W-M,34,'01 / 23');c.showPage()

# 02 quick route + contents
begin('Start here','Quick reference','Use this sequence as a printable build checklist. Options A and B merge at the stand and shell assembly.')
callout('READ BEFORE PRINTING','This revision is a CAD-checked and sliced prototype. The selected insert coupon diameters passed the user’s fit check. Actual enclosure assembly, retention, thermal behavior and cable stability still need physical testing. Keep the Pi disconnected from power and remove electronics before heating or gluing the plastic.','warn')
heading('Assembly sequence')
for text in [
 'Confirm your own insert fit using the dual-insert coupon (pages 4–6); selected pilots are M3 Ø4.0 mm and M2.5 Ø3.3 mm.',
 'Remove supports; install all 16 brass inserts with electronics outside the chassis (page 7).',
 'Orient the board and fit the optional official Active Cooler (page 8).',
 'Choose <b>Option A</b> for the Pi only (page 9) or <b>Option B</b> for an M.2 HAT+ Standard (pages 10–11).',
 'Attach the stand, front hatch, collar and dome (pages 12–13).',
 'Fit core face pieces and the nine optional accents, then the removable crown (pages 14–17).',
 'Check I/O, cable stability, airflow and run staged physical tests (pages 18–20).',
]:bullet(text,True)
heading('Contents / jump to section')
index=[(3,'Printed parts & orientation'),(4,'Print setup'),(5,'Hardware BOM'),(6,'Coupon calibration'),(7,'Heat-set inserts'),(8,'Pi & cooler'),(9,'Option A — Pi only'),(10,'Option B — M.2 HAT+'),(11,'SSD & ribbon'),(12,'Stand & hatch'),(13,'Dome & crown'),(14,'Glue method / core face'),(15,'Antennas & front stripe'),(16,'Side utility panels'),(17,'Knee caps & treads'),(18,'I/O and airflow'),(19,'Inspection / startup'),(20,'Technical checks'),(21,'Sources & downloads'),(22,'Maker’s Supply BOM'),(23,'Tools & purchase exceptions')]
col=(CW-12)/2
for i,(n,text) in enumerate(index):
 row=i//2;colid=i%2;xx=M+colid*(col+12);yy=y-row*19
 c.setFillColor(TEAL);c.setFont(B,10);c.drawString(xx,yy-10,f'{n:02d}')
 c.setFillColor(INK);c.setFont(F,9.8);c.drawString(xx+22,yy-10,text)
 c.linkRect('',f'p{n}',(xx,yy-15,xx+col,yy),relative=0,thickness=0)
y-=((len(index)+1)//2)*19+6
end()

# 03
begin('Know the parts and orientation','Inventory','The front is the decorative eye/badge and vent hatch. Left and right refer to looking at the front of the finished case.')
pair((gal('V5_6_Single_Color_Assembly_Front_UNTESTED.png'),'Front view. No external cables belong on the decorative face.'),(gal('V5_6_Complete_Rear_IO_UNTESTED.png'),'Rear/left view. USB-C and micro-HDMI are rear; Ethernet and USB-A are left.'),185)
table(['Core printed piece','Qty / color','Role'],[
 ['Chassis (lower shell)','1 / gray','Board, insert sockets, ports and air openings'],
 ['Dome + collar','1 each / white + orange','Upper shell and clamped seam ring'],
 ['Crown','1 / black','Removable vented cap with friction lip'],
 ['Stand / dock','1 / black','Fixed angled legs and intake clearance'],
 ['Front hatch','1 / black','Removable louvered service panel'],
 ['Sensor eye + face badge','1 each / orange','Adhesive-mounted exterior details'],
 ],[155,100,CW-255])
p('<b>8 core parts + 9 optional parts = 17 printable enclosure pieces.</b> The additional test coupon is a sacrificial fit specimen. The stand is a single printed part; its fixed knee and shoulder shapes do not articulate.')
p('Optional gray details are the long and short antennas and upper maintenance stripe. Optional orange details are two utility panels, two knee inserts and two ribbed toe treads. The detailed adhesive map starts on page 14.')
callout('DIMENSIONAL ENVELOPE','Core assembly nominal envelope 145 x 97.1 x 126.8 mm. With decorative accessories the nominal envelope is approximately 145.8 x 97.1 x 158.7 mm. Allow additional cable and handling space.')
end()

#04
begin('Print and prepare the parts','Print setup','Use the current V5.6 files. The complete H2C project contains all 17 parts on four single-color plates, with no mid-print filament color changes.')
figure(img('Single_Color_Plates.png'),'Single-color plates: white dome, black stand and vents, orange accents, gray lower enclosure and antennas. Coupon separate.',165)
table(['Saved project','Prediction','Material / support'],[
 ['Coupon only','34m 22s / 11.56 g','Light PLA, no support generated'],
 ['Plate 1 / White','2h 53m / 68.96 g','Dome; tree auto supports'],
 ['Plate 2 / Black','1h 46m / 56.65 g','Stand, hatch, crown; stand normal auto'],
 ['Plate 3 / Orange','23m 37s / 8.16 g','Collar, eye, badge + six details; no supports'],
 ['Plate 4 / Gray','3h 9m / 78.37 g','Chassis normal auto; antennas and stripe'],
 ],[155,145,CW-300])
step('1','Confirm insert fit','Selected pilots passed the user’s coupon fit. New builders should use the same material, nozzle and layer settings to test their inserts. The four-plate project excludes the coupon.')
step('2','Check the slicing preview','H2C preset uses 0.4 mm nozzles and 0.20 mm layers. Chassis and stand require normal supports, dome tree supports. Verify supports are removable from ports, bosses, driver guides and mechanical leg recesses.')
step('3','Dry fit and finish','Once cool, remove brims, strings and support remnants. Check for undersized openings, loose walls, raised seams, straight seating surfaces and clear screw holes. Deburr carefully; do not enlarge an insert hole blindly.')
callout('FILAMENT / HEAT','Total 8h 11m, about 212 g PLA plus coupon. See page 22 for purchases. Test actual material strength, warping and operating temperature.')
end()

#05
begin('Hardware and tools','Hardware BOM','Screw lengths are measured from under the head to the tip. Compare the actual components to the nominal envelopes below; buy extra inserts for the coupon.')
table(['Qty','Fastener / spec','Placement'],[
 ['4','M2.5 x 4 mm heat-set insert; assumed Ø3.6 mm OD','Four Pi posts, Ø3.3 mm pilot (coupon fit)'],
 ['12','M3 x 5 mm heat-set insert; kit Ø4.2 mm OD','4 top, 4 underside, 4 front; Ø4.0 mm pilot (coupon fit)'],
 ['4','M3 x 12 mm SHCS (Bambu AA038)','Stand / underside counterbores'],
 ['4','M3 x 8 mm SHCS (Bambu AA037)','Front vent hatch'],
 ['4','M3 x 10 mm SHCS (Bambu AA159)','Dome and collar through guides'],
 ['4 opt.','Adhesive rubber feet','Underside dock outside intake'],
 ],[39,246,CW-285])
p('<b>M3 screw head envelope:</b> at most Ø6 x 3.2 mm. All twelve enclosure M3 screws use brass inserts. The four M2.5 board inserts bring total installed brass inserts to sixteen.')
heading('Select configuration A or B')
table(['A / Pi-only or cooler','B / official M.2 HAT+ Standard'],[
 ['4 x M2.5 x 6 mm SHCS (Bambu AA029), max head Ø4.5 x 2.5 mm.','4 x M2.5 male-to-female spacers, 16 mm body, 6 mm stud, max Ø5 mm across corners.'],
 ['1 x Pi 5; official Active Cooler optional.','1 x Pi 5, Active Cooler, original stacking header, supplied PCIe ribbon and compatible short upper HAT screws (4); M-key 2230/2242 SSD and supplied drive screw.'],
 ],[CW/2,CW/2])
heading('Tools and supplies')
p('Calipers; temperature-controlled insert tool with matching tips and a heat-safe stand; hand drivers matching M2.5/M3 screw heads; long dome driver with shaft ≤Ø6.4 mm; suitable slim tool for replacement spacers; flush cutters/deburring tools. Use thin removable double-sided tape, compatible cosmetic adhesive if desired, and removable tape shims.')
callout('CHECK BEFORE BUYING','The Bambu AB011 and AB012 inserts differ from the calibrated V5.6 insert bodies. See pages 22–23 for purchase codes, dimensional exceptions and suppliers. Verify replacement spacer stud and female thread depth before assembly.','warn')
end()

#06
begin('Calibrate the mounting coupon','Fit calibration','The coupon has four representative tall Pi posts, two cooler-pin reliefs and six labeled test sockets.')
figure(gal('V5_6_M2_5_M3_Coupon_UNTESTED.png'),'Read the raised labels directly. M3 row: 3.8 / 3.9 / 4.0 mm. M2.5 row: 3.2 / 3.3 / 3.4 mm. User coupon fit: M3 Ø4.0 mm and M2.5 Ø3.3 mm; repeat with your own hardware.',205)
step('1','Measure the actual brass inserts','Confirm body diameter, length, thread size and supplier-recommended entry. Try a spare insert in each test diameter using the same print material and procedure.')
step('2','Select and record the snug pilot','After the plastic cools, check insert flushness and alignment, screw starts by hand, no spinning, cracks or distortion. Confirm that the screw reaches through the expected PCB thickness without bottoming. Change the source pilot parameter and reslice if required.')
section_diagram()
callout('BLIND SOCKET','The center of each tall post accepts an insert from above. The narrower lower relief is blind; the insert is supported by the surrounding printed post and the screw has tip clearance. Never heat-set an insert with the Pi installed.','warn')
end()

#07
begin('Heat-set all sixteen inserts','Fastening','Perform this work with the chassis completely empty, using a temperature-controlled tool and your actual insert manufacturer’s method [3].')
quad([
 (img('Insert_M3_Top.jpg'),'A · 4 M3 inserts into the top seam pillars.'),
 (img('Insert_M3_Bottom.jpg'),'B · 4 M3 inserts into underside corner posts.'),
 (img('Insert_M3_Front.jpg'),'C · 4 M3 inserts into front hatch sockets.'),
 (img('Insert_M2_5_Pi.jpg'),'D · 4 M2.5 inserts into the four inner Pi posts.'),
 ],133)
step('1','Align and heat-set one at a time','Support the chassis flat for the direction being worked. Start the insert straight, heat gently and press until its face is flush. Follow the insertion temperature and tip instructions for your insert/material; validate first on the coupon. Keep the insert tool clear of surrounding thin walls.')
step('2','Cool and inspect each socket','Let the plastic cool fully before threading a screw. Count each group of four. Look for tilted rings, displaced plastic, protruding inserts, cracked posts and blocked threads. Clean debris before fitting the board.')
callout('NO ELECTRONICS NEAR THE INSERT TOOL','Do not apply adhesive to threads or structural sockets. Heat-setting is the intended attachment method for the brass inserts, and physical coupon testing establishes the appropriate pilot size. Use eye protection and a heat-safe work area.','warn')
end()

#08
begin('Prepare the Raspberry Pi and cooler','Electronics','The official Active Cooler is optional for configuration A. It is the specifically studied cooler for configuration B. Follow the manufacturer’s installation instructions [1].')
pair((img('Cooler_Installation.jpg'),'Cooler raised above vendor Pi CAD. The two push-pins are illustrated in orange.'),(img('Pi_Lowering.jpg'),'Lower the board from above, aligning its four mounting holes to the inner insert bosses.'),217)
step('1','Work on an unpowered board','Disconnect USB-C power and all external leads. Work on a clean, static-safe surface. If the cooler is already mounted and secure, leave it attached.')
step('2','Fit the official Active Cooler','Remove the protective film from pre-applied thermal pads, align its two spring-loaded pins with the dedicated holes and seat both evenly. Connect the oriented lead to the Pi connector marked FAN; stop if resistance or damage is apparent. The manufacturer discourages removing a mounted cooler [1].')
step('3','Check pin relief and board orientation','The two notched Pi posts are clearance features for the cooler push-pins. With the case front facing you, USB-C and two micro-HDMI face the rear, USB-A/Ethernet face left, and SD/power access face right. Lower the board gently. Do not trap the fan cable or press against connector housings.')
callout('CHECK THE PCB SEAT','All four Pi board holes align over the top-entry inserts at the 58 x 49 mm mounting pattern. The board underside datum is 14 mm above the chassis floor. Confirm the actual board is seated on the posts without rocking.')
end()

#09
begin('Option A / mount the Pi directly','Pi-only configuration','For either a standard bare Raspberry Pi 5 or Pi 5 with the official Active Cooler. Complete this route without fitting a HAT.')
figure(img('Pi_Screws.jpg'),'Four M2.5 x 6 mm screws descend from above through the Pi mounting holes into the flush M2.5 brass inserts.',220)
step('1','Start all four M2.5 screws by hand','Lower the Pi to its posts and insert four matching machine screws. The head envelope used in CAD is ≤Ø4.5 x 2.5 mm. Reuse HAT screws only if measurements and thread engagement match.')
step('2','Seat evenly without stressing the board','Check each under-head length against the actual board thickness and blind socket. Tighten with matching hand driver in an alternating corner sequence until the PCB is held securely. Stop if a screw binds, bottoms out, spins an insert or bows the PCB.')
pair((img('Pi_Screws_Seated.jpg'),'Seated four-screw configuration. Cooler pins retain their dedicated function.'),(gal('V5_6_Bare_Pi_Mount_Seated_UNTESTED.png'),'Coupon check can be made with hardware before the full enclosure build.'),139)
callout('NEXT','Configuration A is now ready for the common enclosure assembly on page 12. Confirm the cooler/fan cable has no interference before proceeding.')
end()

#10
begin('Option B / mount the HAT stack','M.2 HAT+ Standard','Use M2.5 male-to-female replacement standoffs and the official HAT+ Standard kit. Nominal standoff body height 16 mm; male thread 6 mm; maximum body across corners Ø5 mm envelope.')
pair((img('Standoffs.jpg'),'Replace the four direct screws with four standoffs that thread through PCB into the brass inserts.'),(img('HAT_Lowering.jpg'),'Lower the official HAT+ onto the four matching upper thread locations.'),224)
step('1','Fit the GPIO and Pi-side ribbon first','With power removed, fit the supplied 16 mm GPIO stacking header on the Pi pins. Release the supplied PCIe ribbon from the HAT; unlock the Pi connector gently and insert the Pi-side ribbon with its contacts toward the USB ports [2]. Secure both sides of the latch.')
step('2','Install the four replacement spacers','Seat the Pi on the four board posts, drive each male stud from above through the mounting hole into its brass insert, and confirm the female top thread accepts the compatible upper screw. Keep the standoffs perpendicular; do not use a wrench that hits the cooler.')
step('3','Lower the HAT and install upper screws','Align the stacked header with the HAT and the four HAT holes with the standoffs. Lower evenly. Start four compatible short upper M2.5 screws by hand, then seat gently. Use supplied upper screws only if measured female thread depth fits.')
callout('TIGHT COOLER / HAT GAP','CAD clearance is 0.132–0.456 mm under the checked stack datums. The actual stack must clear the cooler without forcing the GPIO header. A 0.5 mm shim is only a sensitivity study, not an approved modification.','warn')
end()

#11
begin('Connect and inspect the HAT / SSD','M.2 HAT+ Standard','The exact HAT board is modeled; the PCIe ribbon, SSD and upper screw shapes in the images are illustrative. Follow the official HAT instructions [2].')
pair((img('HAT_Upper_Screws.jpg'),'Four short upper screws seat the HAT against the standoffs.'),(img('SSD_Ribbon.jpg'),'2242-size SSD illustration with trial ribbon and supplied drive attachment screw.'),212)
step('4','Connect the HAT end of the PCIe ribbon','Open the HAT connector latch from both sides. Insert the ribbon evenly, contacts facing up at the HAT end, following the official instructions. Lock the latch; confirm contacts are fully seated and route a relaxed bend clear of the blower, fins and sharp print surfaces.')
step('5','Attach a compatible NVMe drive','Use M-key 2230 or 2242 SSD. Remove the original drive attachment screw, engage the connector at a slight angle, fit the screw flange into the drive notch, lower the drive and secure with the supplied screw. Use gentle pressure and avoid over-tightening.')
step('6','Inspect the assembled stack','Confirm no contact between cooler and HAT; both boards remain flat, ribbon stays clear, fan lead is connected and header is fully seated. Confirm the SSD does not extend into the shell or touch other hardware.')
callout('MODELED RIBBON ONLY','The trial 9 x 0.3 mm ribbon route uses a 3.5 mm bend radius and clears the cooler reference by at least 4.337 mm. Connector mating and actual cable strain are excluded. Measure the supplied cable and check the real bend before power-up.')
end()

#12
begin('Attach the stand and front hatch','Common enclosure','Either board option is assembled before the stand and front service hatch. Use the four correct M3 inserts for each exterior joint.')
pair((img('Dock_Screws.jpg'),'Stand underside. Four M3 x 12 mm screws travel upward through the recessed bores.'),(img('Hatch_Screws.jpg'),'Front hatch. Four M3 x 8 mm screws attach at the corner holes.'),192)
step('1','Secure the stand / M3 x 12 mm (4)','Set the chassis on the dock pads, align the four corner axes and install the machine screws upward through the underside counterbores into the lower brass inserts. Start all four by hand; seat evenly. Verify the base is flat and no screw is bottomed out.')
step('2','Attach the front hatch / M3 x 8 mm (4)','Place the black louvered panel against the front opening. Align its four holes to the four front inserts and fasten with matching screws. The grille remains removable for service and ventilation.')
step('3','Check base intake and service access','Remove supports from the dock intake and chassis floor vents. Check the legs for cracks, adequate bearing contact and secure seating. Test the actual rear and left plug heads with the dock attached; verify the microSD and power button are accessible.')
table(['Joint','CAD grip','Nominal insert entry'],[['Stand M3 x 12','7.1 mm','4.9 mm'],['Hatch M3 x 8','2.6 mm','5.4 mm']],[CW*.48,CW*.24,CW*.28])
p('The 5 mm M3 inserts are through-threaded with blind-tip relief beyond them. These are nominal geometry values; test actual fastener depth before tightening. No attachment in the cosmetic knee structures substitutes for the four stand screws.','small')
end()

#13
begin('Clamp the collar and dome','Common enclosure','Four M3 x 10 mm screws enter from above through the integrated 37 mm guide bores. Install the collar first, then the dome; leave the crown off until screws are accessible.')
figure(img('Dome_Screws.jpg'),'All four guide openings in the dome accept the M3 x 10 mm screws. They descend to the recessed seating shoulder and top chassis inserts.',255)
step('1','Clear the guide tubes','Remove all support and debris. Dry-fit a screw head and matching long hand driver in each opening before assembly. The nominal guide bore is Ø7 mm; driver shaft envelope ≤Ø6.4 mm.')
step('2','Seat the collar, then lower the dome','Place the orange seam ring on the lower chassis and ensure it sits level. Lower the dome; align all four axes so the collar is clamped by the same screws.')
step('3','Drop and seat four M3 x 10 mm screws','Drop one screw into each guide (two forward, two rear), start its thread with the long driver, and alternate corners until the dome/collar joint sits flush. CAD grip is 6 mm; screw enters the brass insert nominally 4 mm.')
callout('REMOVABLE CROWN','The circular crown is a service cap. Dry-fit its friction lip and use small removable tape shims only if necessary; never permanently bond the crown to the dome. Keep the vent openings and guide mouths clear. Add antennas while the crown is removed (page 15).')
end()

#14
begin('Bond the cosmetic pieces','Adhesive guide','Green highlight indicates the intended adhesive contact zone on the case. Apply adhesive on the accessory’s matching flat back or underside. The green zones are visualization markers, not additional pieces.')
figure(img('Front_Face_Bonding.png'),'Core orange eye and badge, plus optional gray upper stripe, attach to separate flat patches on the front dome. Patterned surfaces face outward.',221)
step('1','Dry-fit off the electronics','Remove burrs and residue; ensure each piece sits flat. Mark the position with a removable reference if needed. Work on the detached dome, stand or crown, with Pi, HAT and fan outside.')
step('2','Choose a compatible adhesive','Thin removable double-sided tape is preferred for color changes and service. Cut it smaller than the bonding surface. If you prefer permanent exterior bonds, test compatible plastic adhesive or tiny dots of gel CA on scrap of the same filament; follow its manufacturer instructions and ventilation guidance [4].')
step('3','Attach the core eye and badge','Circular eye on the case left (nominal X −8, Z 74; Ø22 mm). Rectangular badge on the case right (X +17, Z 74; 22 x 12 mm). Apply tape or sparing glue to their backs. Face recesses and markings outward; maintain the flat front and clear guide tubes.')
step('4','Align and allow to cure','Press according to the adhesive label, wipe away excess only as directed, and wait for full cure before electronics return. Verify each decorative part is secure; do not use those bonds as load-bearing joints.')
callout('KEEP SERVICE PARTS REMOVABLE','The crown must lift off, hatch screws must remain reachable, and dome/collar remain screw-clamped. Do not glue the case seam, brass threads, vents, driver openings, SD slot or power switch.','warn')
end()

#15
begin('Optional 1–3 / antennas and stripe','Adhesive guide','Attach both antennas to the solid perimeter of the removable crown. The upper face maintenance accent sits on the dome front.')
figure(img('Antenna_Locations.png'),'Two green footprints on the solid crown rim. Long antenna is case right; short antenna is case left. Shoes sit outside all crown vent slots.',214)
step('1','Attach the long antenna on the right','Dry-fit its 6 x 11 mm flat shoe at nominal X +30 mm, Y 0 on the solid crown top. Orient shaft outward. Use a trimmed piece of tape or sparing compatible adhesive under the shoe; keep it entirely off the radial vent slots.')
step('2','Attach the short antenna on the left','Place the second shoe at X −30 mm, Y 0 and orient the shaft outward. Both are adhered separately, leaving the crown free to lift from the dome. Align and allow the bond to set with the crown removed from the case.')
pair((img('Crown_Underside.png'),'Underside view. Apply tiny removable shims to the solid friction lip only if the crown is loose.'),(img('Front_Face_Bonding.png'),'The optional gray maintenance stripe attaches above the core eye and badge.'),126)
step('3','Attach the upper face accent','Locate the 20 x 5 mm strip centered above the orange eye/badge on the front flat (X 0, Z 90 mm). Tape/adhere its flat back; orient the three recessed squares outward. Keep it horizontal.')
end()

#16
begin('Optional 4–5 / side utility panels','Adhesive guide','Print two identical orange utility panels. Both attach to flat faces of the upper dome, above the IO chassis.')
pair((img('Left_Utility_Panel_Bonding.png'),'Case left. Nominal flat face X −49 mm, Y 0, center Z 76 mm.'),(img('Right_Utility_Panel_Bonding.png'),'Case right. Nominal flat face X +56 mm, Y 0, center Z 75 mm.'),240)
step('4','Left utility panel','Dry-fit the rectangular panel on the marked left dome flat. The ~21 x 12 mm contact footprint has its long dimension running front-to-back. Apply removable tape or tiny points of compatible adhesive on the flat reverse, then seat with the edge rails and markings outward. Center visually on the flat.')
step('5','Right utility panel','Repeat on the marked right dome flat using the second identical piece. Align the panels independently to their designed flats; the modeled left and right vertical center differs by 1 mm.')
heading('Fit check')
bullet('No adhesive overlaps upper screw guide mouths, crown vents or the collar seam.',True)
bullet('No decorative panel protrudes into the USB/Ethernet, SD or power access below.',True)
bullet('Raised rail detail and markings face outward; both pieces lie flat without rocking.',True)
callout('ADHESIVE PLACEMENT','Green markers show an inset within the actual mating footprint, not a measured adhesive specification. Select tape thickness that preserves the intended flat fit. Keep the panel optional and replaceable if possible.')
end()

#17
begin('Optional 6–9 / knee caps and toe treads','Adhesive guide','The legs form a fixed integrated stand. Only the small orange knee inserts and tread accents are glued. They carry no enclosure load.')
pair((img('Left_Knee_Tread_Bonding.png'),'Left dock knee and top foot pod. Green disk = recess floor; green rectangle = tread area.'),(img('Right_Knee_Tread_Bonding.png'),'Right dock knee and top foot pod. Repeat with the identical second pair of details.'),240)
step('6–7','Fit the two knee color inserts','Locate the outward-facing shallow recess in each rounded knee (nominal Ø6.3 mm recess, insert body Ø5.7 mm). Test the fit after removing support. Place a tiny adhesive dot or inset tape in the recess floor or on the flat back of the cap. Seat with the raised bar facing outward. Do not drill the knee or glue moving joints; these are fixed cosmetic shapes.')
step('8–9','Attach the two dock toe treads','Fit the ribbed 12 x 20 mm pieces on the upper flat foot pods. Nominal centers X ±62 mm, Y −12 mm, Z −5 mm bonding surface. Long 20 mm axis front-to-back; ribs face up. Put thin tape or sparing adhesive on the flat underside, not in the grooves.')
heading('Finish inspection')
bullet('Each of the nine optional accents is secure and fully cured before handling.',True)
bullet('No adhesive has entered dock intake, stand screw counterbores or underside rubber-foot locations.',True)
bullet('The crown remains removable and the integrated stand supports the enclosure independently of cosmetic pieces.',True)
end()

#18
begin('I/O access, ventilation and stability','Integration','Check the complete case with actual intended cable heads and the dock attached. Eight assumed straight plug heads were previously modeled and checked against the unchanged stand geometry.')
figure(gal('V5_6_All_8_Cable_Heads_Cutaway_UNTESTED.png'),'HAT configuration with dome removed. Dark = USB-C power; purple = two micro-HDMI; gold = Ethernet; blue = four USB-A. Cable tails are illustrative.',253)
table(['Edge / area','Checks before use'],[
 ['Rear','Power and both micro-HDMI connectors fully seat; no case recess jams plug bodies.'],
 ['Left','Ethernet latch is usable; stacked four USB-A heads can coexist with RJ45 without wedging.'],
 ['Right','microSD insertion/removal and power button access; no glued details obstruct them.'],
 ['Front / top','Hatch and crown vents open; driver guides accessible during service.'],
 ['Under dock','Intake and lower chassis vents clear; no rubber feet cover opening.'],
 ],[104,CW-104])
p('Modeled stand-to-plug minimum gap is 2.5104 mm across eight assumed heads. The dock intake section is 2,116 mm², and the nominal conservative support polygon is 145 x 91 mm. Physical cable boots, bend radii, cable loads and stability are unverified.')
callout('CABLE MANAGEMENT','Route cables clear of the desk and fixed legs with sufficient slack. Perform a gentle physical tipping check on a level surface under normal cable loads. Fit optional thin rubber feet outside the intake if needed. Verify airflow with the actual fan and enclosure.')
end()

#19
begin('Inspect, power up and troubleshoot','Final checks','Complete all mechanical and unpowered electrical inspections before connecting the power supply. The following are test gates for an unvalidated prototype.')
heading('Before connecting power')
for text in [
 'PCB is seated on all four posts. Fasteners start, grip and stop as intended; no loose brass, bottoming or board distortion.',
 'Fan lead (if fitted) is oriented and fully plugged into FAN. No metal or adhesive residue contacts exposed circuitry.',
 'If fitted, HAT pins are aligned and fully mated; standoff tops support the board without touching the cooler. Ribbon contact orientation, latches and bend verified.',
 'SSD is secure on the appropriate mounting position. Check clearances to the shell, ribbon and HAT components.',
 'M3 fasteners secure stand, hatch and dome. Crown is removable; vents and intake unobstructed.',
 'All optional adhesive bonds have fully cured. Check external cables and power-button/SD access on the assembled stand.',
]:bullet(text,True)
heading('First power and thermal trial')
p('Connect the specified suitable Pi 5 power supply after inspection. Verify display/input/network operation. For the HAT build, confirm SSD detection in the operating system; check the fan status and cable seating. Run a monitored, repeatable workload on an open-bench setup and in the enclosure at similar ambient conditions. Track Pi and SSD temperatures and fan response. Stop if temperatures rise abnormally, the plastic softens, a fan is blocked, connectors loosen or instability appears. Confirm material suitability before any ordinary or unattended use.')
heading('Common problems')
table(['Symptom','Action'],[
 ['Insert loose / tilted','Re-test coupon diameter and tool alignment. Replace damaged post or insert.'],
 ['Screw bottoms out / PCB bows','Stop, remeasure thread depth, PCB stack and screw length.'],
 ['HAT will not seat','Remove power; verify spacer and header alignment, ribbon and actual cooler gap.'],
 ['Plug interference or tipping','Check head/latch dimensions, slack, and stand contact on a level surface.'],
 ['Loose antenna / cap','Remove electronics, clean and dry-fit the part, reapply compatible adhesive.'],
 ],[140,CW-140])
end()

#20
begin('Technical validation record','Engineering appendix','CAD calculations establish modeled clearances only. The physical tests below remain the builder’s responsibility.')
table(['CAD measurement / region','Result (mm)'],[
 ['Post to detailed cooler reference','1.513 minimum'],
 ['M2.5 insert to cooler / direct screw head to cooler','2.614 / 2.164'],
 ['Top driver to cooler / replacement standoff to cooler','0.664 / 0.414'],
 ['HAT-to-cooler on 1.276 mm vendor PCB +16 mm spacer','0.132 after refined solid-pair check'],
 ['HAT-to-cooler on nominal 1.6 mm PCB +16 mm spacer','0.456'],
 ['Trial ribbon to cooler / to actual HAT','4.337 minimum / 0.100'],
 ['2242 SSD exposed allowance to chassis','22.567 minimum'],
 ['HAT to chassis, both heights','2.014'],
 ['Narrow assumed plug envelope to stand','2.510 minimum'],
 ],[CW*.66,CW*.34])
p('User coupon fit confirmed M2.5 Ø3.3 mm and M3 Ø4.0 mm. Fresh Text-to-CAD checks passed for every production socket. Zero positive-volume overlap was found for the studied mounting hardware against the vendor Pi model and aligned third-party cooler model. The original compound-distance check returned zero at the thinner vendor-board datum; refined per-solid checks resolved the distance to 0.132 mm. The source cooler is a third-party reference with alignment residual ~0.162 mm per pin. These small margins require real measurements.')
heading('Print-and-fit record')
table(['Physical test','Result / notes (fill in)'],[
 ['Material / printer / layer height','________________________________'],
 ['M2.5 insert & selected pilot','________________________________'],
 ['M3 insert & selected pilot','________________________________'],
 ['Actual screw/stud lengths & PCB seat','________________________________'],
 ['Actual HAT-cooler / ribbon gap','________________________________'],
 ['Cable clearance / stand stability','________________________________'],
 ['Open-bench vs enclosed temperatures','________________________________'],
 ],[CW*.52,CW*.48])
p('The 0.5 mm shim sensitivity added 0.5 mm to modeled vertical clearance; it is not a validated assembly change. Inspect actual stacking-header mating and screw engagement before considering any spacer-height adjustment.','small')
end()

#21
begin('Downloads, references and service','Support & credits','All drawings are based on the current V5.6 model. This printable guide is self-contained; source links are provided for the original manufacturer instructions and current project files.')
project='https://github.com/samerfarida/astromech-pi5-case'
ref='https://github.com/samerfarida/astromech-pi5-case/tree/main/Astromech_Pi5_V5_6_UNTESTED'
heading('Official product and technique references')
sources=[
 ('1','Raspberry Pi Active Cooler — official product brief & assembly instructions','https://pip-assets.raspberrypi.com/categories/993-raspberry-pi-active-cooler/documents/RP-008188-DS-2-raspberry-pi-active-cooler-product-brief.pdf','Cooler fit, push pins, pads and FAN lead.'),
 ('2','Raspberry Pi M.2 HAT+ — official installation guide','https://www.raspberrypi.com/documentation/accessories/m2-hat-plus.html','Standard HAT GPIO stacking header, PCIe ribbon orientation and SSD attachment.'),
 ('3','CNC Kitchen — heat-set insert technique','https://www.cnckitchen.com/blog/tips-and-tricks-for-heat-set-inserts','General insert technique reference; follow your insert/filament supplier and validate the printed coupon.'),
 ('4','Loctite — general adhesive application guidance','https://www.loctiteproducts.com/ideas/fix-stuff/super-glue-uses-you-really-can-judge-a-glue-by-its-name.html','Ventilation, dry/pre-fit surfaces and product-specific application/cure instructions.'),
 ('5','Raspberry Pi official Pi 5 CAD and hardware documents','https://pip.raspberrypi.com/categories/892-raspberry-pi-5','Pi vendor model, under supplied MIT license.'),
 ('6','Raspberry Pi official HAT+ Standard CAD and documents','https://pip.raspberrypi.com/categories/1000-raspberry-pi-m-2-m-key-hat','HAT SC1166 vendor model, under supplied MIT license.'),
 ('7','Ruiz Brothers / Adafruit — Pi 5 case source CAD','https://learn.adafruit.com/pi-5-case/cad-files','Detailed aligned third-party Active Cooler reference used in rendered studies. The raw reference is retained locally.'),
]
for num,title,url,desc in sources:
 p(f'<b>[{num}] <link href="{escape(url)}" color="#007D70">{escape(title)}</link></b><br/>{escape(desc)}','small',gap=7)
heading('Project files and support')
x=M;y0=y
qr(project,x,y0,86)
h=para(f'<b><link href="{project}" color="#007D70">Project repository / latest V5.6</link></b><br/><link href="{ref}" color="#007D70">STLs, STEP, parametric CAD, hardware list, sliced Bambu projects, media and validation reports</link><br/>Scan to access the current downloads, report a reproducible fit issue, and identify your printer/material/hardware dimensions.',M+102,y,CW-102,'body')
y-=max(86,h)+11
callout('SERVICE AND MAINTENANCE','Power off and disconnect leads. Remove the crown and four dome screws for service. The front hatch is removable. Remove either the four direct Pi screws or unmount the HAT and replacement standoffs before removing the Pi. Do not pull against a latched ribbon connector. Keep all ventilation openings clear.')
p('Original enclosure and documentation are released under the project MIT license. Raspberry Pi vendor CAD retains vendor license notices. The credited cooler render reference and illustrative SSD/ribbon/fasteners are used for technical visualization. The project is untested pending the physical procedures in this manual.','small')
end()


#22
begin('Maker’s Supply purchasing BOM','Shopping list','Use the following product IDs for the current white/black/orange/gray V5.6 design. Installed quantities are for one build; packs include spares.')
def linked(label,url):
    return f'<link href="{escape(url)}" color="#007D70">{escape(label)}</link>'
pla='https://bambulab-us.myshopify.com/products/pla-basic-filament'
m3='https://bambu-lab-global.myshopify.com/en-hk/products/m3-socket-head-cap-machine-screws-shcs-1'
m25='https://www.innoaddi.com/products/m2-5-socket-head-cap-machine-screws-shcs'
heading('Bambu PLA Basic / 1.75 mm')
table(['Plate / Bambu color ID','Used incl. supports','Purchase allowance'],[
 ['1 / '+linked('Jade White 10100',pla),'68.96 g','85 g'],
 ['2 / '+linked('Black 10101',pla),'56.65 g','70 g'],
 ['3 / '+linked('Pumpkin Orange 10301',pla),'8.16 g','15 g'],
 ['4 / '+linked('Gray 10103',pla),'78.37 g','100 g'],
 ['Total','212.14 g','270 g'],
 ],[CW*.49,CW*.27,CW*.24])
p('One spool or refill of each color is sufficient when enough filament remains. Allow additional material for coupons. White and gray are approximate visual matches to the current Generic PLA presets; reslice with the actual filament selected. PLA operating temperature still requires testing.','small')
heading('Maker’s Supply hardware')
table(['Product ID / selection','Installed','Retail pack'],[
 [linked('AA037 / M3 × 8 SHCS',m3),'4 hatch','20 pcs'],
 [linked('AA159 / M3 × 10 SHCS',m3),'4 dome','20 pcs'],
 [linked('AA038 / M3 × 12 SHCS',m3),'4 stand','20 pcs'],
 [linked('AA029 / M2.5 × 6 SHCS',m25),'4 Pi-only','20 pcs'],
 ],[CW*.53,CW*.24,CW*.23])
p('Bambu M3 head Ø5.4 × 2.8 mm, H2.5 driver. M2.5 head Ø4.3 × 2.35 mm, H2 driver. Both are within the modeled screw-head envelopes. Measure actual parts and test engagement.','small')
callout('INSERT DIMENSIONS DIFFER','Bambu AB011: M2.5 with Ø4 × 4 mm body; AB012: M3 with Ø5 × 4 mm body. They require a separate coupon and socket/engagement review. Use V5.6 insert dimensions: M2.5 approx. Ø3.6 × 4 mm; M3 Ø4.2 × 5 mm. Do not force Bambu inserts into the current print.','warn')
p('Download the full '+linked('MakerWorld purchasing BOM and CSV worksheet','https://github.com/samerfarida/astromech-pi5-case/blob/main/Astromech_Pi5_V5_6_UNTESTED/MAKERWORLD_BOM.md')+' for catalog sources and tool options.','small')
end()

#23
begin('Tools and externally sourced parts','Shopping list','Reusable workshop tools and the parts requiring separate sourcing are listed here. Select exact dimensions and validate any replacement on the coupon.')
heading('Current V5.6 insert and HAT hardware')
table(['Required part / source','Quantity and fit notes'],[
 [linked('M2.5 inserts — Partsbuilt 3D','https://partsbuilt.com/m2-5-heat-set-thread-insert-4mm-long-4-pack/'),'4 installed, 8 purchase; Ø3.55 × 4 mm near-match candidate. Calibrate.'],
 [linked('M3 inserts — Spool3D','https://spool3d.ca/m3-knurled-brass-threaded-insert/'),'12 installed, 15+ purchase; choose Ø4.2 × 5 mm.'],
 [linked('M2.5 spacers — Adafruit #2337','https://www.adafruit.com/product/2337'),'B only, 4 pcs (2 packs). 16 mm body, 6 mm stud; confirm ≤5 mm body and female depth.'],
 [linked('Official Raspberry Pi products','https://www.raspberrypi.com/products/'),'1 Pi 5, 27 W PSU; Active Cooler, SD, M.2 HAT+ Standard and SSD as selected.'],
 ],[CW*.43,CW*.57])
heading('Tools and consumables')
table(['Tool / material','Use'],[
 [linked('Bambu USB-C insert iron kit','https://www.innoaddi.com/products/usb-c-soldering-iron-kit-for-heat-set-inserts'),'Temperature controlled; M2.5 and M3 tips. Check power kit and safe rest.'],
 [linked('Bambu screwdriver kit / H2.0','https://www.3dpexperts.com/shop/bambu-lab-maker-s-supply-screwdriver-kit')+' and '+linked('H2.5 QA006','https://www.3dpexperts.com/shop/bambu-lab-l-type-hex-wrench'),'Use a long straight H2.5 driver with shaft ≤6.4 mm and reach >37 mm as needed.'],
 [linked('Bambu needle files','https://www.3dpexperts.com/shop/bambu-lab-4-piece-needle-file-set')+'; flush cutter, pliers','Remove supports; clean openings without enlarging pilots.'],
 ['Calipers, heat-safe stand/mat, glasses, scissors, slim spacer tool','Ordinary workshop tools; exact Bambu SKUs not verified.'],
 [linked('Bambu NB001 foam tape','https://bambu-lab-global.myshopify.com/products/square-double-sided-foam-tape')+' or '+linked('3M thin removable tape','https://www.3m.com/3M/en_XW/p/d/v000090367/'),'NB001 1.1 mm strong foam for flat accents only. Use thin removable tape for tight details and crown. Test adhesive.'],
 ],[CW*.45,CW*.55])
p('The Bambu catalog insert candidates are documented on page 22. They are excluded from the compatible V5.6 MakerWorld listing. The original insert pilots passed coupon fit with the owner’s own hardware. Full assembly and thermal testing remain pending.','small')
end()

assert page==TOTAL, (page,TOTAL)
c.save()
print('Wrote',OUTPUT)
