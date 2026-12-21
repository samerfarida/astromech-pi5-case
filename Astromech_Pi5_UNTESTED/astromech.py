"""Original droid-inspired Pi 5 case study, generated in Text-to-CAD. All dimensions mm.
Board and HAT dimensions are drawing references; port heads, stack and cable volumes are assumptions.
"""
import build123d as bd
from cad import model

WALL = model.param('shell_wall', 3.0, min=2.4, max=4.5, unit='mm')
RADIUS = model.param('drum_radius', 60.0, min=58, max=70, unit='mm')
HEIGHT = model.param('drum_height', 57.0, min=53, max=68, unit='mm')
BOARD_Z = model.param('pcb_underside', 14.0, min=12, max=18, unit='mm')
SPACER = model.param('estimated_spacer_height', 16.0, min=15, max=20, unit='mm')
SSD_HEIGHT = model.param('ssd_component_allowance', 8.0, min=5, max=12, unit='mm')
RIBBON_BEND = model.param('ribbon_lateral_allowance', 9.0, min=5, max=12, unit='mm')
DOME_HEIGHT = model.param('dome_height', 52.0, min=40, max=54, unit='mm')
FOOT_HEIGHT = 10.0
PCB_X, PCB_Y, PCB_T = 85., 56., 1.6
HX, HY = 58., 49.
HAT_X, HAT_Y, HAT_T = 65., 56.5, 1.6
X0, Y0 = -PCB_X/2, -PCB_Y/2
HOLES = [(X0+3.5+i*HX,Y0+3.5+j*HY) for i in (0,1) for j in (0,1)]
HAT_Z = BOARD_Z + PCB_T + SPACER
SSD_Z = HAT_Z + HAT_T
MOUNT_X = 55.
FRONT_Y, BACK_Y = -49., 49.
# seam mounting pillars ahead and behind the PCB, out of connector and ribbon corridors
DOME_SCREWS = [(-28.,43.),(28.,43.),(15.,-43.8),(29.,-43.8)]
DOCK_SCREWS = [(-28.,43.),(28.,43.),(15.,-43.8),(29.,-43.8)]

def box(x,y,z,px=0,py=0,pz=0):
    return bd.Pos(px,py,pz)*bd.Box(x,y,z,align=(bd.Align.CENTER,bd.Align.CENTER,bd.Align.MIN))

def cylinder(radius,height,px=0,py=0,pz=0):
    return bd.Pos(px,py,pz)*bd.Cylinder(radius,height,align=(bd.Align.CENTER,bd.Align.CENTER,bd.Align.MIN))

def side_cylinder(radius,length,x,y,z):
    return bd.Pos(x,y,z)*bd.Rot(90,0,0)*bd.Cylinder(radius,length,align=(bd.Align.CENTER,bd.Align.CENTER,bd.Align.MIN))

def labeled(shape,label,color):
    shape.label=label;shape.color=bd.Color(color);return shape

def drum(radius,height,z,offset=0):
    # Clipped circular profile, with direct port faces and a flat back for the service hatch.
    return cylinder(radius,height,pz=z) & box(2*(MOUNT_X-offset),BACK_Y-FRONT_Y-2*offset,height,0,(FRONT_Y+BACK_Y)/2,z)

def ring(z,height):
    return drum(RADIUS,height,z)-drum(RADIUS-WALL,height+2,z-1,WALL)

def cut_many(shape,cutters):
    for tool in cutters:shape=shape-tool
    return shape

def hardware_envelopes():
    board=cut_many(box(PCB_X,PCB_Y,PCB_T,0,0,BOARD_Z),[cylinder(1.4,4,x,y,BOARD_Z-1) for x,y in HOLES])
    hat=cut_many(box(HAT_X,HAT_Y,HAT_T,X0+HAT_X/2,0,HAT_Z),[cylinder(1.4,4,x,y,HAT_Z-1) for x,y in HOLES])
    cooler=box(63.5,42.5,13.7,X0+31.75,Y0+6+21.25,BOARD_Z+PCB_T)
    ssd=box(42,22,SSD_HEIGHT,X0+32,0,SSD_Z)
    ribbon=box(RIBBON_BEND+2,13,SSD_Z-(BOARD_Z+PCB_T)+6,X0-RIBBON_BEND/2+1,-2,BOARD_Z+PCB_T)
    pillars=[cylinder(2.6,SPACER,x,y,BOARD_Z+PCB_T)-cylinder(1.4,SPACER+2,x,y,BOARD_Z+PCB_T-1) for x,y in HOLES]
    # Conservative connector housing boxes are anchored to official centre references;
    # footprints, depths and installed projections are assumed, not supplier CAD.
    sockets={}
    for name,yy,width,height in [('RJ45 housing',Y0+10.2,17.,16.),('USB dual housing A',Y0+29.1,15.8,17.5),('USB dual housing B',Y0+47,15.8,17.5)]:
        sockets[name]=box(18,width,height,PCB_X/2-6,yy,BOARD_Z+PCB_T)
    for name,xx,width in [('USB-C housing',X0+11.2,10.),('micro-HDMI 0 housing',X0+25.8,8.),('micro-HDMI 1 housing',X0+39.2,8.)]:
        sockets[name]=box(width,8,5,xx,Y0+2,BOARD_Z+PCB_T)
    sockets['microSD socket allowance']=box(16,15,3,X0+7,0,BOARD_Z-3)
    sockets['GPIO stacking header allowance']=box(52,6,SPACER,X0+34,Y0+PCB_Y-4,BOARD_Z+PCB_T)
    return {'Pi 5 PCB':board,'Active Cooler envelope':cooler,'M.2 HAT+ Standard envelope':hat,'2242 SSD allowance':ssd,'PCIe ribbon sweep':ribbon,**{f'Shared spacer {i+1}':p for i,p in enumerate(pillars)},**sockets}

def access_envelopes():
    result={}
    # 3 mm nominal projection of USB/Ethernet; include plug nose at PCB edge and strain-relief reach.
    for name,y,width in [('RJ45',Y0+10.2,18.),('USB 2 pair',Y0+29.1,17.),('USB 3 pair',Y0+47,17.)]:
        result[name]=box(50,width,22,PCB_X/2+25,y,BOARD_Z+.2)
    for name,x,width in [('USB-C',X0+11.2,12.),('micro-HDMI 0',X0+25.8,13.),('micro-HDMI 1',X0+39.2,13.)]:
        result[name]=box(width,50,12,x,Y0-25,BOARD_Z-.2)
    result['SD pull and pinch']=box(36,22,8,X0-18,0,BOARD_Z-6)
    result['Power switch finger']=box(36,16,14,X0-18,Y0+10,BOARD_Z-3)
    return result

@model
def chassis():
    # Base with open bottom cooling slots, fused cylindrical mounting bosses and ring wall.
    base=drum(RADIUS,WALL,0)
    base=cut_many(base,[box(41,4,WALL+2,-9,y,-1) for y in (-14,-7,0,7,14)])
    body=base+ring(WALL,HEIGHT-WALL)
    # Large connector openings retain continuous structural top and bottom rails.
    apertures=[box(35,63,32,59,0,BOARD_Z-1),box(61,42,20,-20,-47,BOARD_Z-2),
               box(34,56,40,-58,-.5,BOARD_Z-7),box(48,30,33,0,50,16)]
    # Vent slots at rear corners, above the PCB top near HAT/SSD.
    apertures.extend(box(6,22,9,x,38,z) for x in (-32,32) for z in (29,41))
    body=cut_many(body,apertures)
    for x,y in HOLES:
        body=body+cylinder(4.0,BOARD_Z-WALL+.1,x,y,WALL-.1)
        body=body-cylinder(1.5,BOARD_Z+2,x,y,-1)-cylinder(3.4,2.2,x,y,-.1)
    # Four free-standing seam/foot fastener posts. Bores are blind from each end.
    for x,y in DOME_SCREWS:
        body=body+(cylinder(4,HEIGHT-WALL+.1,x,y,WALL-.1) & drum(RADIUS,HEIGHT,0))
        body=body-cylinder(2.1,7,x,y,HEIGHT-7)-cylinder(2.1,6,x,y,-.1)
    # Rear hatch M3 insert pilots in flat side wall, accessed from outside.
    for x in (-27,27):
        for z in (19,46):body=body-side_cylinder(2.1,5,x,BACK_Y+.1,z)
    # Local reliefs remove small boss intrusions outside the PCB edge, preserving screw axes.
    body=body-box(12.5,51,13,X0+11.2,Y0-25.2,BOARD_Z-.5)
    body=body-box(36.5,16.5,14.5,X0-18,Y0+10,BOARD_Z-3.2)
    return labeled(body,'Printable chassis | UNTESTED','#DCE1E0')

@model
def hatch():
    # Removable flat back hatch, bronze/teal vents with screws outside the portal.
    # Shell outer y=46, inner surface flush to that face; 2.4 mm thick.
    p=box(60,2.6,39,0,BACK_Y+1.3,13)
    p=cut_many(p,[box(41,5,3.4,0,BACK_Y+1.3,z) for z in (21,27,33,39,45)])
    p=cut_many(p,[side_cylinder(1.7,5,x,BACK_Y+3.5,z) for x in (-27,27) for z in (19,46)])
    return labeled(p,'Removable service hatch | UNTESTED','#243B43')

@model
def collar():
    # Separate color seam ring, four clearance screw axes shared with dome/chassis.
    s=ring(HEIGHT,3)
    for x,y in DOME_SCREWS:
        s=s+((cylinder(4,3,x,y,HEIGHT)+box(8,12,3,x,y+(5 if y>0 else -5),HEIGHT)) & drum(RADIUS,3,HEIGHT))
        s=s-cylinder(1.7,5,x,y,HEIGHT-1)
    return labeled(s,'Color collar | UNTESTED','#F28B38')

@model
def dome():
    # Truncated spherical shell, seated on a three-millimetre shoulder.
    z=HEIGHT+3
    outer=drum(RADIUS,3,z)
    outer_sphere=(bd.Pos(0,0,z+3)*bd.Sphere(RADIUS)) & box(2*MOUNT_X,BACK_Y-FRONT_Y,DOME_HEIGHT-3,0,(FRONT_Y+BACK_Y)/2,z+3)
    outer=outer+outer_sphere
    inner=drum(RADIUS-WALL,3.1,z-.1,WALL)
    inner_sphere=(bd.Pos(0,0,z+3)*bd.Sphere(RADIUS-WALL)) & box(2*(MOUNT_X-WALL),BACK_Y-FRONT_Y-2*WALL,DOME_HEIGHT,0,(FRONT_Y+BACK_Y)/2,z+3)
    result=outer-inner-inner_sphere
    # Four low mounting pads tied to shoulder using radial webs.
    for x,y in DOME_SCREWS:
        result=result+((cylinder(4,3,x,y,z)+box(8,12,3,x,y+(5 if y>0 else -5),z)) & drum(RADIUS,3,z))
        result=result-cylinder(1.7,5,x,y,z-1)
        result=result-cylinder(3.5,DOME_HEIGHT+2,x,y,z+3)
    # Ventilation on crown, and exposed top opening capped by perforated disc.
    return labeled(result,'Tapered sensor dome | UNTESTED','#C9CFD2')

@model
def crown():
    z=HEIGHT+3+DOME_HEIGHT
    # Flat vent cap seats on rim, with a friction lip; no interference volumes nominally.
    outer_radius=(RADIUS**2-(DOME_HEIGHT-3)**2)**.5
    inner_radius=((RADIUS-WALL)**2-(DOME_HEIGHT-3)**2)**.5
    aperture=inner_radius-5
    ring_top=cylinder(outer_radius,2.8,pz=z)-cylinder(aperture,5,pz=z-1)
    ring_top=ring_top+(cylinder(inner_radius-.4,2.1,pz=z-2)-cylinder(aperture,4,pz=z-2.5))
    # open central spokes and the sensor hub are one separately printable color part.
    center=cylinder(7,2.8,pz=z)
    s=ring_top+center+box(4,2*(aperture+2),2.8,0,0,z)+box(2*(aperture+2),4,2.8,0,0,z)
    return labeled(s,'Vented crown / sensor hub | UNTESTED','#243B43')

@model
def stand():
    # Low three-point style dock with two side foot pods, rear risers and a wide crossbar.
    # Case underside seats against the bridge pads at z=0; footprint extends below it.
    z=-FOOT_HEIGHT
    bridge=box(104,91,5,0,2,z)
    left=box(25,91,7,-60,2,z);right=box(25,91,7,60,2,z)
    result=bridge+left+right
    # four supports under mounting axes, creating bottom-air gap around the core.
    for x,y in DOCK_SCREWS:
        result=result+cylinder(5,FOOT_HEIGHT,x,y,z)
        result=result-cylinder(1.7,FOOT_HEIGHT+2,x,y,z-1)-cylinder(3.5,3,x,y,z-.1)
    # Raised foot shapes extend toward the rear only, clear of incoming cables.
    for x in (-52,52):
        result=result+box(16,17,43,(-64 if x<0 else 64),39,z)
    return labeled(result,'Wide droid foot dock | UNTESTED','#243B43')

@model
def face_badge():
    # Original separate front sensor panel, positioned above low power/HDMI access bay.
    # A small blank panel with three recesses can be adhesive-mounted on the front flat.
    s=box(31,2.0,14,21,FRONT_Y-1.05,39)
    for x,r in [(11,3),(21,2),(31,3)]:s=s-side_cylinder(r,3,x,FRONT_Y-.85,46)
    return labeled(s,'Front sensor accent | UNTESTED','#F28B38')

@model
def sensor_eye():
    # Single circular bronze-colored sensor surround; mount on dome flat with adhesive.
    y=FRONT_Y-.1; z=HEIGHT+17
    disc=side_cylinder(11,4.5,-8,y,z)
    disc=disc-side_cylinder(7.5,2.8,-8,y-2,z)
    return labeled(disc,'Dome sensor eye | UNTESTED','#F28B38')

@model
def assembled():
    parts=[chassis().shape,hatch().shape,collar().shape,dome().shape,crown().shape,stand().shape,face_badge().shape,sensor_eye().shape]
    return bd.Compound(children=parts,label='Original astromech Pi5 case | UNTESTED')

@model
def fit_study():
    parts=[chassis().shape,stand().shape]
    colors=['#357C51','#8A969D','#36735A','#29404A','#D5A64D']
    for i,(name,shape) in enumerate(hardware_envelopes().items()):parts.append(labeled(shape,name,colors[min(i,len(colors)-1)] if i<9 else '#879398'))
    return bd.Compound(children=parts,label='Hardware fit study, dome/hatch removed | UNTESTED')

@model
def cable_study():
    parts=[chassis().shape,stand().shape]
    parts += [labeled(shape,name,'#F7B94B') for name,shape in access_envelopes().items()]
    return bd.Compound(children=parts,label='Plug and access envelope study | UNTESTED')

@model
def clearance_report():
    import json
    from itertools import combinations
    models={'chassis':chassis().shape,'hatch':hatch().shape,'collar':collar().shape,'dome':dome().shape,'crown':crown().shape,'stand':stand().shape,'badge':face_badge().shape,'sensor_eye':sensor_eye().shape}
    def vol(s):return sum(o.volume for o in s.solids()) if s is not None else 0
    def common(a,b):return round(vol(a & b),4)
    checks={
        'printed':{n:{'valid':s.is_valid,'solids':len(s.solids()),'volume':round(s.volume,1)} for n,s in models.items()},
        'printed_pairs':{f'{a}/{b}':common(s,t) for (a,s),(b,t) in combinations(models.items(),2)},
        'hardware_to_printed':{n:{p:common(s,t) for p,t in models.items()} for n,s in hardware_envelopes().items()},
        'access_to_printed':{n:{p:common(s,t) for p,t in models.items()} for n,s in access_envelopes().items()},
        'access_adjacent':{f'{a}/{b}':common(s,t) for (a,s),(b,t) in combinations(access_envelopes().items(),2)},
        'board_to_hat_nominal':SPACER,
        'cooler_to_hat_nominal':round(SPACER-13.7,2),
        'ssd_top':SSD_Z+SSD_HEIGHT,
        'upper_seam_clearance':HEIGHT-(SSD_Z+SSD_HEIGHT),
    }
    checks['dome_driver_path_vs_dome']={str(i):common(cylinder(3.4,DOME_HEIGHT+5,x,y,HEIGHT+6),models['dome']) for i,(x,y) in enumerate(DOME_SCREWS)}
    checks['pcb_underside_driver_with_dock_removed']={str(i):common(cylinder(3.2,16,x,y,-14),models['chassis']) for i,(x,y) in enumerate(HOLES)}
    checks['hat_upper_driver_with_dome_removed']={str(i):common(cylinder(3.2,HEIGHT+10-SSD_Z,x,y,SSD_Z),models['chassis']) for i,(x,y) in enumerate(HOLES)}
    checks['mounting_pattern_mm']=[HX,HY]
    checks['stacked_USB_head_overlap_mm'] = 2.0  # assumed 10 mm head thickness and 8 mm pitch
    print('CHECKS '+json.dumps(checks,sort_keys=True))
    return bd.Compound(children=list(models.values()),label='Clearance report geometry | UNTESTED')

def flat_on_bed(shape, rotation=0):
    rotated=bd.Rot(rotation,0,0)*shape
    return bd.Pos(0,0,-rotated.bounding_box().min.Z)*rotated

@model
def hatch_print():
    return flat_on_bed(hatch().shape,90)

@model
def badge_print():
    return flat_on_bed(face_badge().shape,-90)

@model
def eye_print():
    return flat_on_bed(sensor_eye().shape,-90)

@model
def crown_print():
    return flat_on_bed(crown().shape,180)

@model
def stand_print():
    return flat_on_bed(stand().shape)

@model
def mounting_coupon():
    # Reproduce the board datums and screw path in an inexpensive skeletal frame.
    s=box(70,61,WALL,-9,0,0)-box(48,39,WALL+2,-9,0,-1)
    for x,y in HOLES:
        s=s+cylinder(4,BOARD_Z-WALL+.1,x,y,WALL-.1)
        s=s-cylinder(1.5,BOARD_Z+2,x,y,-1)-cylinder(3.4,2.2,x,y,-.1)
    return labeled(s,' Pi 5 mounting pattern test coupon | UNTESTED','#8C9696')

if __name__=='__main__':
    assembled();fit_study();cable_study();clearance_report()
    hatch_print();badge_print();eye_print();crown_print();stand_print();mounting_coupon()
