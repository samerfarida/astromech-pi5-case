"""Original removable droid-inspired details for the V5.4 case.
Cosmetic add-ons, measured in millimetres. Prototype only.
"""
import build123d as bd
from cad import model
from astromech_v5_4 import assembled, box, cylinder, labeled, flat_on_bed, HEIGHT, DOME_HEIGHT, BACK_Y, access_envelopes

ANTENNA_HEIGHT=model.param('antenna_height',30.0,min=22,max=40,unit='mm')
ANTENNA_SWEEP=model.param('antenna_sweep',14.0,min=8,max=20,unit='deg')
CROWN_Z=HEIGHT+3+DOME_HEIGHT+2.8

def antenna_body(height):
    # Flat-topped 6 × 11 mounting shoe fits the solid perimeter of the existing crown.
    # Offset the stalk toward the same printing face to avoid floating geometry.
    base=box(6,11,3)
    stalk=box(2.0,2.4,height,0,-4.3,1.8)
    tip=box(3.0,2.4,4,0,-4.3,height-1.5)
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

@model
def knee_cap():
    # Color insert sized for the shallow 6.3 mm knee recess; adhesive fit, not a pin joint.
    s=cylinder(2.85,1.05)
    s=s+box(3.0,1.2,.45,0,0,1.05)
    return labeled(s,'Knee pivot color insert | UNTESTED','#F28B38')

@model
def base_pad():
    # Ribbed foot tread accent on top of the existing dock pod.
    s=box(12,20,2.0)
    for y in (-6,-2,2,6):s=s-box(8,1.6,1,0,y,1.2)
    s=s+box(1.1,16,0.8,-4.8,0,2)+box(1.1,16,0.8,4.8,0,2)
    return labeled(s,'Dock toe tread accent | UNTESTED','#F28B38')

def accents():
    # All accessories attach with thin removable adhesive after thermal/fit validation.
    # Crown radial shoe interval 27..33 mm versus slots ending around 24.5 mm.
    return [
        labeled(bd.Pos(30,0,CROWN_Z)*antenna_long().shape,'Long antenna on crown perimeter','#263F4C'),
        labeled(bd.Pos(-30,0,CROWN_Z)*bd.Rot(0,0,180)*antenna_short().shape,'Short antenna on crown perimeter','#263F4C'),
        labeled(bd.Pos(-49,0,76)*bd.Rot(0,-90,0)*utility_panel().shape,'Left dome utility accent','#F28B38'),
        labeled(bd.Pos(56,0,75)*bd.Rot(0,90,0)*utility_panel().shape,'Right dome utility accent','#F28B38'),
        labeled(bd.Pos(0,-BACK_Y,90)*bd.Rot(90,0,0)*front_detail().shape,'Upper front maintenance accent','#263F4C'),
        labeled(bd.Pos(-71.4,-42,14)*bd.Rot(0,-90,0)*knee_cap().shape,'Left knee color insert','#F28B38'),
        labeled(bd.Pos(71.4,-42,14)*bd.Rot(0,90,0)*knee_cap().shape,'Right knee color insert','#F28B38'),
        labeled(bd.Pos(-62,-12,-5)*base_pad().shape,'Left dock toe tread','#F28B38'),
        labeled(bd.Pos(62,-12,-5)*base_pad().shape,'Right dock toe tread','#F28B38'),
    ]

@model
def decorated():
    return bd.Compound(children=[*assembled().shape.children,*accents()],label='Astromech V5.4 with optional explorer accessories | UNTESTED')

@model
def accessory_fit_report():
    import json
    parts=list(assembled().shape.children)
    details=accents()
    def volume(s):return sum(x.volume for x in s.solids()) if s is not None else 0.
    checks={str(i):{str(j):round(volume(a & b),6) for j,b in enumerate(parts)} for i,a in enumerate(details)}
    from itertools import combinations
    detail_pairs={f'{i}/{j}':round(volume(a & b),6) for (i,a),(j,b) in combinations(enumerate(details),2)}
    access={str(i):{name:round(volume(a & b),6) for name,b in access_envelopes().items()} for i,a in enumerate(details)}
    print('ACCESSORY_CHECKS '+json.dumps({'case':checks,'accessory_pairs':detail_pairs,'port_access':access}))
    return bd.Compound(children=[*parts,*details],label='Accessory fit study | UNTESTED')

@model
def stability_study():
    """Static support and tipping geometry, using explicitly assumed masses."""
    import itertools,json,math
    parts=list(assembled().shape.children)
    details=accents()
    dock=parts[5]
    zfloor=dock.bounding_box().min.Z
    contact=[f for f in dock.faces() if abs(f.bounding_box().min.Z-zfloor)<1e-5 and abs(f.bounding_box().max.Z-zfloor)<1e-5]
    xmin=min(f.bounding_box().min.X for f in contact);xmax=max(f.bounding_box().max.X for f in contact)
    # Use the rectangular foot pod footprint, not its central boss extensions.
    ybounds=[v.center().Y for f in contact for v in f.vertices() if abs(abs(v.center().X)-72.5)<1e-5]
    ymin=min(ybounds);ymax=max(ybounds)
    # Both full-width pod contact rectangles reach the extrema, forming this convex support polygon.
    shapes=parts+details
    mass_centres=[(s.volume,s.center(bd.CenterOf.MASS)) for s in shapes]
    volume=sum(v for v,_ in mass_centres)
    printed=[sum(v*tuple(c)[i] for v,c in mass_centres)/volume for i in range(3)]
    sample=[]
    # Finished printed and electronic masses are assumptions, varied over a broad range.
    for pm,em,ex,ey,ez in itertools.product((150,230),(50,140),(-40,40),(-25,25),(15,42)):
        cg=[(pm*printed[i]+em*v)/(pm+em) for i,v in enumerate((ex,ey,ez))]
        margin=min(cg[0]-xmin,xmax-cg[0],cg[1]-ymin,ymax-cg[1])
        h=cg[2]-zfloor
        sample.append({'mass_g':pm+em,'COM_mm':cg,'margin_mm':margin,
            'tip_angle_deg':math.degrees(math.atan2(margin,h)),
            'ideal_tip_force_N_at_45mm_above_table':(pm+em)/1000*9.80665*margin/45})
    data={'support_polygon_mm':[[xmin,ymin],[xmax,ymin],[xmax,ymax],[xmin,ymax]],'ground_z_mm':zfloor,
          'contact_area_mm2':sum(f.area for f in contact),'printed_solid_volume_mm3':volume,
          'uniform_printed_COM_mm':printed,'assumptions':{'printed_mass_g':[150,230],'electronics_mass_g':[50,140],'electronics_COM_mm':{'x':[-40,40],'y':[-25,25],'z':[15,42]},'reaction':'level rigid desk with full contact and no slip; constant effective mass density across printed parts; no cable preload or actual measured mass; force applied horizontally 45 mm above desk'},
          'scenario_count':len(sample),'worst_COM_edge_margin_mm':min(x['margin_mm'] for x in sample),
          'worst_tipping_angle_deg':min(x['tip_angle_deg'] for x in sample),
          'worst_ideal_tip_force_N_at_45mm_above_table':min(x['ideal_tip_force_N_at_45mm_above_table'] for x in sample)}
    print('STABILITY_CHECKS '+json.dumps(data))
    return bd.Compound(children=[*parts,*details],label='Static support footprint and mass proxy study | UNTESTED')

if __name__=='__main__':
    decorated();accessory_fit_report();stability_study();antenna_long_print();antenna_short_print();utility_panel();front_detail();knee_cap();base_pad()
