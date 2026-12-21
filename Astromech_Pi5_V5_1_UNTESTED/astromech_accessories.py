"""Original removable droid-inspired details for the V5.1 case.
Cosmetic add-ons, measured in millimetres. Prototype only.
"""
import build123d as bd
from cad import model
from astromech_v5_1 import assembled, box, labeled, flat_on_bed, HEIGHT, DOME_HEIGHT, BACK_Y

ANTENNA_HEIGHT=model.param('antenna_height',30.0,min=22,max=40,unit='mm')
ANTENNA_SWEEP=model.param('antenna_sweep',14.0,min=8,max=20,unit='deg')
CROWN_Z=HEIGHT+3+DOME_HEIGHT+2.8

def antenna_body(height):
    # Flat-topped 6 × 11 mounting shoe fits the solid perimeter of the existing crown.
    # Offset the stalk toward the same printing face to avoid floating geometry.
    base=box(6,11,3)
    stalk=box(3.8,5.5,height,0,-2.75,1.8)
    tip=box(5.2,5.5,5,0,-2.75,height-2)
    return base+(bd.Rot(0,ANTENNA_SWEEP,0)*(stalk+tip))

@model
def antenna_long():
    return labeled(antenna_body(ANTENNA_HEIGHT),'Long removable antenna | UNTESTED','#263F4C')

@model
def antenna_short():
    return labeled(antenna_body(ANTENNA_HEIGHT*.78),'Short removable antenna | UNTESTED','#263F4C')

@model
def antenna_long_print():
    return flat_on_bed(antenna_long().shape,90)

@model
def antenna_short_print():
    return flat_on_bed(antenna_short().shape,90)

@model
def utility_panel():
    # Independent cover panel with recessed original markings and raised edge rails.
    s=box(12,21,2.2)
    s=s-box(7,10,1,0,0,1.5)
    for y in (-7.5,7.5):s=s-box(7,1.4,1,0,y,1.5)
    for x in (-4.6,4.6):s=s+box(1.2,17,1,x,0,2)
    return labeled(s,'Removable utility-panel accent | UNTESTED','#F28B38')

@model
def front_detail():
    # Low horizontal maintenance stripe above the existing sensor accents.
    s=box(20,5,2.1)
    for x in (-6,0,6):s=s-box(2.6,2.5,1,x,0,1.4)
    return labeled(s,'Upper face maintenance accent | UNTESTED','#263F4C')

def accents():
    # All accessories attach with thin removable adhesive after thermal/fit validation.
    # Crown radial shoe interval 27..33 mm versus slots ending around 24.5 mm.
    return [
        labeled(bd.Pos(30,0,CROWN_Z)*antenna_long().shape,'Long antenna on crown perimeter','#263F4C'),
        labeled(bd.Pos(-30,0,CROWN_Z)*bd.Rot(0,0,180)*antenna_short().shape,'Short antenna on crown perimeter','#263F4C'),
        labeled(bd.Pos(-49,0,76)*bd.Rot(0,-90,0)*utility_panel().shape,'Left dome utility accent','#F28B38'),
        labeled(bd.Pos(56,0,75)*bd.Rot(0,90,0)*utility_panel().shape,'Right dome utility accent','#F28B38'),
        labeled(bd.Pos(0,-BACK_Y,90)*bd.Rot(90,0,0)*front_detail().shape,'Upper front maintenance accent','#263F4C'),
    ]

@model
def decorated():
    return bd.Compound(children=[*assembled().shape.children,*accents()],label='Astromech V5.1 with optional explorer accessories | UNTESTED')

@model
def accessory_fit_report():
    import json
    parts=list(assembled().shape.children)
    details=accents()
    def volume(s):return sum(x.volume for x in s.solids()) if s is not None else 0.
    checks={str(i):{str(j):round(volume(a & b),6) for j,b in enumerate(parts)} for i,a in enumerate(details)}
    print('ACCESSORY_CHECKS '+json.dumps(checks))
    return bd.Compound(children=[*parts,*details],label='Accessory fit study | UNTESTED')

if __name__=='__main__':
    decorated();accessory_fit_report();antenna_long_print();antenna_short_print();utility_panel();front_detail()
