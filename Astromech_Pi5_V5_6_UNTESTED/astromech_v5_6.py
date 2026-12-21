"""Original droid-inspired Pi 5 case study, generated in Text-to-CAD. All dimensions mm.
Vendor-measured Pi geometry; V5.6 rotates the IO chassis and stack 180 degrees in Z.
Final front is negative Y, rear positive Y; left negative X, right positive X.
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
FOOT_HEIGHT = 12.0
# Hardware from the photographed Fgruh socket-head and FFVRVSS insert kits.
INSERT_PILOT = model.param('m3_insert_pilot_diameter', 4.0, min=3.8, max=4.1, unit='mm')
# User coupon fit confirmed Ø3.3 mm M2.5 and Ø4.0 mm M3 production pilots.
PCB_INSERT_PILOT = model.param('m2_5_insert_pilot_diameter', 3.3, min=3.1, max=3.5, unit='mm')
PCB_INSERT_LENGTH = model.param('m2_5_insert_length', 4.0, min=3.5, max=5.0, unit='mm')
PCB_SCREW_RELIEF_DEPTH = model.param('m2_5_screw_relief_depth', 5.6, min=5.3, max=6.8, unit='mm')
DOCK_COUNTERBORE = 5.0
BOSS_RELIEF = model.param('boss_relief_depth', 1.1, min=0.8, max=1.3, unit='mm')
VENT_WIDTH = model.param('cooler_vent_width', 4.5, min=3.5, max=5, unit='mm')
PCB_X, PCB_Y, PCB_T = 85., 56., 1.6
HX, HY = 58., 49.
HAT_X, HAT_Y, HAT_T = 65., 56.5, 1.6
X0, Y0 = -PCB_X/2, -PCB_Y/2
HOLES = [(X0+3.5+i*HX,Y0+3.5+j*HY) for i in (0,1) for j in (0,1)]
HAT_Z = BOARD_Z + PCB_T + SPACER
SSD_Z = HAT_Z + HAT_T
MOUNT_X = 49.
LEFT_X = -56.
FRONT_Y, BACK_Y = -38.5, 49.
# seam mounting pillars ahead and behind the PCB, out of connector and ribbon corridors
DOME_SCREWS = [(-28.,43.),(28.,43.),(-40.,-34.),(40.,-34.)]
DOCK_SCREWS = DOME_SCREWS.copy()

def box(x,y,z,px=0,py=0,pz=0):
    return bd.Pos(px,py,pz)*bd.Box(x,y,z,align=(bd.Align.CENTER,bd.Align.CENTER,bd.Align.MIN))

def cylinder(radius,height,px=0,py=0,pz=0):
    return bd.Pos(px,py,pz)*bd.Cylinder(radius,height,align=(bd.Align.CENTER,bd.Align.CENTER,bd.Align.MIN))

def side_cylinder(radius,length,x,y,z):
    return bd.Pos(x,y,z)*bd.Rot(90,0,0)*bd.Cylinder(radius,length,align=(bd.Align.CENTER,bd.Align.CENTER,bd.Align.MIN))

def io_turn(shape):
    return bd.Rot(0,0,180)*shape

def labeled(shape,label,color):
    shape.label=label;shape.color=bd.Color(color);return shape

def drum(radius,height,z,offset=0):
    # Clipped circular profile, with direct port faces and a flat back for the service hatch.
    return cylinder(radius,height,pz=z) & box(MOUNT_X-LEFT_X-2*offset,BACK_Y-FRONT_Y-2*offset,height,(MOUNT_X+LEFT_X)/2,(FRONT_Y+BACK_Y)/2,z)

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
    # Bounding boxes measured from local Raspberry Pi Ltd STEP, transformed from
    # x=0..85, y=0..56, PCB underside z=.03 to chassis coordinates.
    measured={
        'RJ45 shield (solid 1601)': (66.45,2.285,-.664,88.05,18.215,14.636),
        'USB stack A (solid 1339)': (70.4585,21.7501,-.164,88.,36.2501,17.526),
        'USB stack B (solid 1340)': (70.33,39.7497,-.166,87.78,54.2497,17.361),
        'USB-C housing (solid 1940)': (6.73,-1.2,.336,15.67,6.12,4.596),
        'micro-HDMI 0 shell 1937': (22.2036,-1.6304,.2355,29.3964,6.8697,4.6819),
        'micro-HDMI 1 shell 1926': (35.6036,-1.6304,.2355,42.7964,6.8697,4.6819),
        'microSD socket (solid 2681)': (2.25,22.11,-1.42,13.65,34.06,0),
        'power switch (solid 1876)': (.35,16.3289,1.436,2.95,20.4711,4.636),
        'power button (solid 1875)': (-.45,17.3176,1.9536,.6,19.4824,4.1184),
        'GPIO body (solid 1341)': (7.1,49.96,1.336,57.9,55.04,3.876),
        'PCIe connector (solid 1911)': (1.855,23.5,1.436,4.155,36.5,5.286),
    }
    sockets={}
    for name,(x0,y0,z0,x1,y1,z1) in measured.items():
        sockets[name]=box(x1-x0,y1-y0,z1-z0,(x0+x1)/2+X0,(y0+y1)/2+Y0,z0+BOARD_Z-.03)
    sockets['GPIO stacking header allowance']=box(52,6,SPACER,X0+34,Y0+PCB_Y-4,BOARD_Z+PCB_T)
    refs={'Pi 5 PCB':board,'Active Cooler envelope':cooler,'M.2 HAT+ Standard envelope':hat,'2242 SSD allowance':ssd,'PCIe ribbon sweep':ribbon,**{f'Shared spacer {i+1}':p for i,p in enumerate(pillars)},**sockets}
    return {name:io_turn(shape) for name,shape in refs.items()}

# Independently measured socket centerlines; opening sizes allow trial plug overmolds.
# Windows are still larger than metal receptacles to admit the removable plug bodies.
RIGHT_PORTS = [('RJ45',10.25,17.6,BOARD_Z-1.5,19.2),('USB stack A',29.,16.5,BOARD_Z-1.2,20.7),('USB stack B',47.,16.5,BOARD_Z-1.2,20.7)]
FRONT_PORTS = [('USB-C',11.2,12.6,BOARD_Z-2,10.2),('micro-HDMI 0',25.8,11.8,BOARD_Z-2,10.2),('micro-HDMI 1',39.2,11.8,BOARD_Z-2,10.2)]

def access_envelopes():
    result={}
    for name,y,width,z,height in RIGHT_PORTS:
        result[name]=box(50,width-.4,height-.4,PCB_X/2+25,Y0+y,z+.2)
    for name,x,width,z,height in FRONT_PORTS:
        result[name]=box(width-.4,50,height-.4,X0+x,Y0-25,z+.2)
    result['SD removal']=box(36,17.6,6.1,X0-18,.085,BOARD_Z-6.2)
    result['Power switch access']=box(36,15.6,11.6,X0-18,-9.6,BOARD_Z+1.5)
    return {name:io_turn(shape) for name,shape in result.items()}

def port_openings():
    cuts=[box(50,w,h,PCB_X/2+25,Y0+y,z) for _,y,w,z,h in RIGHT_PORTS]
    cuts += [box(w,50,h,X0+x,Y0-25,z) for _,x,w,z,h in FRONT_PORTS]
    # Separate SD card slot and button access with a solid 1.2 mm web.
    cuts.append(box(36,18,6.5,X0-18,.085,BOARD_Z-6.4))
    cuts.append(box(36,16,12,X0-18,-9.6,BOARD_Z+1.3))
    return cuts

def pi_mount_post(shape, x, y):
    # Board seats at BOARD_Z. Insert is heat-set flush into the blind top pilot.
    # The narrower lower cavity allows the screw/stud tip to extend past the insert.
    shape=shape+cylinder(4.0,BOARD_Z-WALL+.1,x,y,WALL-.1)
    shape=shape-cylinder(PCB_INSERT_PILOT/2,PCB_INSERT_LENGTH+.2,x,y,BOARD_Z-PCB_INSERT_LENGTH)
    shape=shape-cylinder(1.4,PCB_SCREW_RELIEF_DEPTH+.1,x,y,BOARD_Z-PCB_SCREW_RELIEF_DEPTH)
    return shape

@model
def chassis():
    # Base with open bottom cooling slots, fused cylindrical mounting bosses and ring wall.
    base=drum(RADIUS,WALL,0)
    base=cut_many(base,[box(41,5,WALL+2,-9,y,-1) for y in (-21,-14,-7,0,7,14,21)])
    body=base+ring(WALL,HEIGHT-WALL)
    # Six closely shaped, independent port windows with continuous webs.
    apertures=port_openings()
    # Rear opening is concealed by the removable vent hatch; controlled side and front slots.
    apertures.append(box(44,30,33,0,50,16))
    apertures += [box(24,VENT_WIDTH,16,50,y,35) for y in (-25,-18,-11,-4,3,10,17,24)]
    apertures += [box(24,VENT_WIDTH,22,-53,y,29) for y in (-21,-14,-7,0,7,14,21)]
    apertures += [box(VENT_WIDTH,20,19,x,-38,31) for x in (-32,-25,-18,-11,-4)]
    # Front grille supplies this face; the four redundant wing apertures are omitted.
    body=cut_many(body,apertures)
    for x,y in HOLES:
        body=pi_mount_post(body,x,y)
    # Four free-standing seam/foot fastener posts. Bores are blind from each end.
    for x,y in DOME_SCREWS:
        body=body+(cylinder(4,HEIGHT-WALL+.1,x,y,WALL-.1) & drum(RADIUS,HEIGHT,0))
        body=body-cylinder(INSERT_PILOT/2,7,x,y,HEIGHT-7)-cylinder(INSERT_PILOT/2,6,x,y,-.1)
    # Rear hatch M3 insert pilots in flat side wall, accessed from outside.
    for x in (-27,27):
        for z in (19,46):
            # Fully supported insert socket tied into the existing seam post.
            body=body+side_cylinder(4.2,6.5,x,BACK_Y,z)
            body=body-side_cylinder(INSERT_PILOT/2,6.15,x,BACK_Y+.1,z)
    # Local reliefs remove small boss intrusions outside the PCB edge, preserving screw axes.
    body=cut_many(body,port_openings())
    # Trim only the cooler-facing sector of the two PCB bosses above z=10.
    # Preserve the central fastener bore, bottom seating and remaining boss wall.
    for x,y,direction in [(-39.,-24.5,1),(19.,24.5,-1)]:
        body=body-box(9,8,5,x,y+direction*(4-BOSS_RELIEF+4),10)

    return labeled(io_turn(body),'V5.6 chassis – rear power and HDMI | UNTESTED','#DCE1E0')

@model
def hatch():
    # Removable flat back hatch, bronze/teal vents with screws outside the portal.
    # Shell outer y=46, inner surface flush to that face; 2.4 mm thick.
    p=box(60,2.6,39,0,BACK_Y+1.3,13)
    p=cut_many(p,[box(43,5,4.3,0,BACK_Y+1.3,z) for z in (19,25.5,32,38.5,45)])
    p=cut_many(p,[side_cylinder(1.7,5,x,BACK_Y+3.5,z) for x in (-27,27) for z in (19,46)])
    return labeled(io_turn(p),'Front removable vent hatch | UNTESTED','#243B43')

@model
def collar():
    # Separate color seam ring, four clearance screw axes shared with dome/chassis.
    s=ring(HEIGHT,3)
    for x,y in DOME_SCREWS:
        s=s+((cylinder(4,3,x,y,HEIGHT)+box(8,12,3,x,y+(5 if y>0 else -5),HEIGHT)) & drum(RADIUS,3,HEIGHT))
        s=s-cylinder(1.7,5,x,y,HEIGHT-1)
    return labeled(io_turn(s),'Color collar | UNTESTED','#F28B38')

@model
def dome():
    # Truncated spherical shell, seated on a three-millimetre shoulder.
    z=HEIGHT+3
    outer=drum(RADIUS,3,z)
    outer_sphere=(bd.Pos(0,0,z+3)*bd.Sphere(RADIUS)) & box(MOUNT_X-LEFT_X,BACK_Y-FRONT_Y,DOME_HEIGHT-3,(MOUNT_X+LEFT_X)/2,(FRONT_Y+BACK_Y)/2,z+3)
    outer=outer+outer_sphere
    inner=drum(RADIUS-WALL,3.1,z-.1,WALL)
    inner_sphere=(bd.Pos(0,0,z+3)*bd.Sphere(RADIUS-WALL)) & box(MOUNT_X-LEFT_X-2*WALL,BACK_Y-FRONT_Y-2*WALL,DOME_HEIGHT,(MOUNT_X+LEFT_X)/2,(FRONT_Y+BACK_Y)/2,z+3)
    result=outer-inner-inner_sphere
    # Four reinforced screw seating shoulders tied to the guide sleeves and dome using radial webs.
    for x,y in DOME_SCREWS:
        result=result+((cylinder(5.5,3,x,y,z)+box(8,12,3,x,y+(5 if y>0 else -5),z)) & drum(RADIUS,3,z))
        # Continuous guide tubes on all four axes. The front guides now contain
        # the screw from the entry above the curved dome to the Ø3.4 mm seating shoulder.
        # All four mouths are at z=100 with a full 2 mm radial wall.
        result=result+cylinder(5.5,37.5,x,y,z+2.5)
        result=result-cylinder(1.7,5,x,y,z-1)
        result=result-cylinder(3.5,DOME_HEIGHT+2,x,y,z+3)
    # Ventilation on crown, and exposed top opening capped by perforated disc.
    return labeled(io_turn(result),'Rounded sensor dome | UNTESTED','#C9CFD2')

@model
def crown():
    z=HEIGHT+3+DOME_HEIGHT
    # Flat vent cap seats on rim, with a friction lip; no interference volumes nominally.
    outer_radius=(RADIUS**2-(DOME_HEIGHT-3)**2)**.5
    inner_radius=((RADIUS-WALL)**2-(DOME_HEIGHT-3)**2)**.5
    aperture=inner_radius-5
    s=cylinder(outer_radius,2.8,pz=z)
    s=s+(cylinder(inner_radius-.4,2.1,pz=z-2)-cylinder(aperture,4,pz=z-2.5))
    for i in range(10):
        s=s-(bd.Rot(0,0,36*i)*box(16,4.5,6,16.5,0,z-2.5))
    s=s-cylinder(2.5,5,pz=z-1)
    return labeled(s,'Vented crown / sensor hub | UNTESTED','#243B43')

@model
def stand():
    # Low three-point style dock with two side foot pods, rear risers and a wide crossbar.
    # Case underside seats against the bridge pads at z=0; footprint extends below it.
    z=-FOOT_HEIGHT
    bridge=box(104,91,5,0,2,z)
    # Open an actual intake route through the dock beneath the chassis floor slots.
    bridge=bridge-box(46,46,7,-9,0,z-1)
    left=bd.loft([bd.Pos(-60,2,z)*bd.Rectangle(25,91),bd.Pos(-60,2,z+7)*bd.Rectangle(21,85)])
    right=bd.loft([bd.Pos(60,2,z)*bd.Rectangle(25,91),bd.Pos(60,2,z+7)*bd.Rectangle(21,85)])
    result=bridge+left+right
    # four supports under mounting axes, creating bottom-air gap around the core.
    for x,y in DOCK_SCREWS:
        result=result+cylinder(5,FOOT_HEIGHT,x,y,z)
        result=result-cylinder(1.7,FOOT_HEIGHT+2,x,y,z-1)-cylinder(3.5,DOCK_COUNTERBORE,x,y,z-.1)
    # Two angular, original linkage-shaped outriggers.
    # The front-biased knee and swept shoulder stay out of the left USB/Ethernet paths.
    # The broad existing dock contact patch and the four mounting axes are preserved.
    for direction in (-1,1):
        def profile(x,y,z,w,d):
            return bd.Pos(direction*x,y,z)*bd.RectangleRounded(w,d,2)
        lower=bd.loft([
            profile(62,31,-6,14,13),
            profile(64,36,4,10,11),
            profile(66,42,14,12,12),
        ])
        upper=bd.loft([
            profile(66,42,14,12,12),
            profile(64,38,23,10,9),
            profile(61,34,34,12,10),
        ])
        result=result+lower+upper
        # Integral flat-sided hinge housings suggest an articulated static linkage.
        # Shallow decorative recesses leave the structural core solid.
        for x,y,z,r,width in [(66,42,14,6,13),(61,34,31,5.2,12)]:
            start=direction*(x-width/2)
            hub=bd.Pos(start,y,z)*bd.Rot(0,90*direction,0)*bd.Cylinder(r,width,align=(bd.Align.CENTER,bd.Align.CENTER,bd.Align.MIN))
            result=result+hub
            exterior=direction*(x+width/2)
            pocket=bd.Pos(exterior+direction*.1,y,z)*bd.Rot(0,-90*direction,0)*bd.Cylinder(3.15,1.25,align=(bd.Align.CENTER,bd.Align.CENTER,bd.Align.MIN))
            result=result-pocket
    return labeled(io_turn(result),'Angled linkage droid dock | UNTESTED','#243B43')

@model
def face_badge():
    # Clean front: status accent on the dome flat, separate from the front ventilation hatch.
    front=-BACK_Y
    s=box(22,2.4,12,17,front-1.25,HEIGHT+11)
    for x,r in [(10,2),(17,1.6),(24,2)]:s=s-side_cylinder(r,3,x,front-1.05,HEIGHT+17)
    return labeled(s,'Front sensor accent | UNTESTED','#F28B38')

@model
def sensor_eye():
    # Single circular bronze-colored sensor surround; mount on dome flat with adhesive.
    y=-BACK_Y-.1; z=HEIGHT+17
    disc=side_cylinder(11,4.5,-8,y,z)
    disc=disc-side_cylinder(7.5,2.8,-8,y-2,z)
    return labeled(disc,'Dome sensor eye | UNTESTED','#F28B38')

@model
def assembled():
    parts=[chassis().shape,hatch().shape,collar().shape,dome().shape,crown().shape,stand().shape,face_badge().shape,sensor_eye().shape]
    return bd.Compound(children=parts,label='Astromech V5.6 rear IO | UNTESTED')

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
    checks['dome_driver_path_vs_dome']={str(i):common(io_turn(cylinder(3.4,DOME_HEIGHT+5,x,y,HEIGHT+6)),models['dome']) for i,(x,y) in enumerate(DOME_SCREWS)}
    checks['pcb_top_driver_with_dome_removed']={str(i):common(io_turn(cylinder(2.4,HEIGHT-BOARD_Z+10,x,y,BOARD_Z)),models['chassis']) for i,(x,y) in enumerate(HOLES)}
    checks['hat_upper_driver_with_dome_removed']={str(i):common(io_turn(cylinder(3.2,HEIGHT+10-SSD_Z,x,y,SSD_Z)),models['chassis']) for i,(x,y) in enumerate(HOLES)}
    checks['mounting_pattern_mm']=[HX,HY]
    checks['left_port_openings_mm']=[(n,-(Y0+y),w,z,h) for n,y,w,z,h in RIGHT_PORTS]
    checks['rear_port_openings_mm']=[(n,-(X0+x),w,z,h) for n,x,w,z,h in FRONT_PORTS]
    checks['front_cable_access_count']=sum(1 for shape in access_envelopes().values() if shape.bounding_box().min.Y < -BACK_Y)
    checks['port_orientation']='rear USB-C and micro-HDMI, left Ethernet and USB, right SD and power'
    # Additional straight cable strain-relief extension outside each port plane (30 mm).
    reach={}
    for name,shape in access_envelopes().items():
        bounds=shape.bounding_box(); reach[name]=[round(bounds.min.X,2),round(bounds.min.Y,2),round(bounds.max.X,2),round(bounds.max.Y,2)]
    checks['access_corridor_XY_bounds_mm']=reach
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
        s=pi_mount_post(s,x,y)
    for x,y,direction in [(-39.,-24.5,1),(19.,24.5,-1)]:
        s=s-box(9,8,5,x,y+direction*(4-BOSS_RELIEF+4),10)
    # M3 (front) and M2.5 (rear) insert calibration rows. All holes are blind.
    for x,diameter in [(-22,3.8),(-10,3.9),(2,4.0)]:
        s=s+cylinder(4.2,9,x,24.5,0)
        s=s-cylinder(diameter/2,6,x,24.5,3)
    for x,diameter in [(-22,3.2),(-10,3.3),(2,3.4)]:
        s=s+cylinder(4,9,x,-24.5,0)
        s=s-cylinder(diameter/2,PCB_INSERT_LENGTH+.1,x,-24.5,9-PCB_INSERT_LENGTH)
        s=s-cylinder(1.4,PCB_SCREW_RELIEF_DEPTH+.1,x,-24.5,9-PCB_SCREW_RELIEF_DEPTH)
    s=io_turn(s)
    segment_geometry={
        'a':(0,2,3,1),'g':(0,0,3,1),'d':(0,-2,3,1),
        'f':(-1,1,1,2.2),'b':(1,1,1,2.2),'e':(-1,-1,1,2.2),'c':(1,-1,1,2.2),
    }
    digit_segments={'0':'abcdef','2':'abdeg','3':'abcdg','4':'bcfg','5':'acdfg','8':'abcdefg','9':'abcdfg'}
    def mark(shape, text, x, y, scale=1.0):
        widths=[1.6 if char=='.' else 4.1 for char in text]
        position=x-sum(widths)*scale/2
        for char,width in zip(text,widths):
            center=position+width*scale/2
            if char=='.':
                shape=shape+box(1.0*scale,1.0*scale,1.1,center,y-2*scale,WALL-.1)
            elif char=='M':
                for dx in (-1.4,1.4):
                    shape=shape+box(.95*scale,4.9*scale,1.1,center+dx*scale,y,WALL-.1)
                for dx,angle in [(-.65,-35),(.65,35)]:
                    stroke=bd.Rot(0,0,angle)*box(.95*scale,2.8*scale,1.1)
                    shape=shape+bd.Pos(center+dx*scale,y+1.1*scale,WALL-.1)*stroke
            else:
                for segment in digit_segments[char]:
                    dx,dy,w,h=segment_geometry[segment]
                    shape=shape+box(w*scale,h*scale,1.1,center+dx*scale,y+dy*scale,WALL-.1)
            position+=width*scale
        return shape
    for y,kind,labels in [(-33.25,'M3',[(22,'3.8'),(10,'3.9'),(-2,'4.0')]),(33.25,'M2.5',[(22,'3.2'),(10,'3.3'),(-2,'3.4')])]:
        s=s+box(56,7,WALL,0,y,0)
        s=mark(s,kind,-18,y,1.0)
        for x,text in labels:
            s=mark(s,text,x,y)
    return labeled(s,'V5.6 dual M2.5 / M3 insert calibration coupon | UNTESTED','#8C9696')

if __name__=='__main__':
    chassis();stand();assembled();fit_study();cable_study();clearance_report()
    hatch_print();badge_print();eye_print();crown_print();stand_print();mounting_coupon()
