from pathlib import Path
import json
from PIL import Image,ImageDraw,ImageFont
p=Path(__file__).resolve().parent
out=p/'MakerWorld_Post_Assets';out.mkdir(exist_ok=True)
r=json.loads((p/'boss_airflow_report.json').read_text())
def font(size,bold=False):
    return ImageFont.truetype('/System/Library/Fonts/HelveticaNeue.ttc',size,index=1 if bold else 0)
ink='#193344';blue='#176E92';muted='#536E7C';orange='#D36126'
im=Image.new('RGB',(1800,1200),'#F4F7F8');d=ImageDraw.Draw(im)
def txt(x,y,s,size=28,fill=ink,b=False):d.text((x,y),s,font=font(size,b),fill=fill)
def place(name,xy,size):
    src=Image.open(p/name).convert('RGB');src.thumbnail(size);im.paste(src,xy)
txt(55,35,'ASTROMECH V5  |  COOLING GEOMETRY',49,b=True)
txt(58,98,'Open vent paths and relieved cooler push-pin clearance',29,muted)
place('V5_Assembly_UNTESTED.png',(40,160),(990,745))
place('V5_Underside_UNTESTED.png',(98,850),(380,285))
txt(504,862,'Dock intake opening',29,b=True)
txt(504,905,'Seven bottom slots',26)
txt(504,943,'7 mm underbody gap',26)
txt(504,981,'Side access for air',26,muted)
# Mark intended pathways on the CAD view without presenting them as measured airflow.
def arrow(points,color):
    import math
    d.line(points,fill=color,width=9,joint='curve');a,b=points[-2:];ang=math.atan2(b[1]-a[1],b[0]-a[0])
    d.polygon([b,(b[0]-25*math.cos(ang-.52),b[1]-25*math.sin(ang-.52)),(b[0]-25*math.cos(ang+.52),b[1]-25*math.sin(ang+.52))],fill=color)
arrow([(95,782),(258,782),(390,737)],blue)
txt(80,744,'Intake path',24,blue,True)
arrow([(632,335),(632,236),(632,180)],orange)
txt(660,185,'Upper vent path',25,orange,True)
txt(1070,175,'Measured open sections',36,b=True)
txt(1072,224,'V4',24,muted,True);txt(1150,224,'V5',24,blue,True)
labels=[('Floor slots','floor_slots_mm2'),('Left vent band','left_vent_band_mm2'),('Right vent band','right_vent_band_mm2'),('Front hatch','front_hatch_slots_mm2'),('Crown vent','crown_vent_region_mm2')]
for i,(name,key) in enumerate(labels):
    y=280+i*127;old=r['vent_sections']['V4'][key];new=r['vent_sections']['V5'][key]
    txt(1070,y,name,27,b=True)
    for j,(v,color) in enumerate([(old,'#AEBEC7'),(new,blue)]):
        yy=y+42+j*32;d.rounded_rectangle((1070,yy,1070+v/1450*480,yy+22),radius=6,fill=color)
        txt(1575,yy-3,f'{v:,.0f} mm²',23,color)
txt(1070,956,'Cooler push-pin clearance',27,b=True)
txt(1070,1000,'0.41 to 1.51 mm',40,blue,True)
txt(55,1147,'CAD SECTION MEASUREMENTS • PROPOSED AIR PATHS • PHYSICAL FIT AND THERMAL TESTS OUTSTANDING',23,muted,True)
im.save(out/'V5_Airflow_Geometry_UNTESTED.png')
