"""Headless FreeCAD/OpenCASCADE study of actual vendor Pi STEP and assumed straight cable heads."""
import json, sys, math
from pathlib import Path
from itertools import combinations
sys.path.insert(0, '/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as App
import Part

root = Path(__file__).resolve().parent
bundled = root.parent / 'vendor' / 'rpi-5b_no_graphics.step'
local = root.parent.parent / 'RP-010083-CA-1-rpi-5 3D STEP - No Graphics small file' / 'rpi-5b_no_graphics.step'
default = bundled if bundled.exists() else local
vendor = Path(sys.argv[1]).resolve() if len(sys.argv)>1 else default
V = App.Vector
chassis = Part.read(str(root/'Chassis_V4_UNTESTED.step'))
stand = Part.read(str(root/'Stand_V4_UNTESTED.step'))
pi = Part.read(str(vendor))
pi.translate(V(-42.5,-28,13.97))
pi.rotate(V(0,0,0),V(0,0,1),180)

# Straight plug heads begin at the measured mating face, and leads leave perpendicularly.
# Real cable heads vary; these are explicitly selected slim, rectangular proxies.
def rear(x, mouth, z, width, height, head_length, lead_length, diameter):
    h = Part.makeBox(width,head_length,height,V(x-width/2,mouth,z-height/2))
    c = Part.makeCylinder(diameter/2,lead_length,V(x,mouth+head_length,z),V(0,1,0))
    return Part.makeCompound([h,c])
def left(y, mouth, z, width, height, head_length, lead_length, diameter):
    h = Part.makeBox(head_length,width,height,V(mouth-head_length,y-width/2,z-height/2))
    c = Part.makeCylinder(diameter/2,lead_length,V(mouth-head_length,y,z),V(-1,0,0))
    return Part.makeCompound([h,c])

plugs={
    'USB-C power': rear(31.3,29.2,16.45,11.5,8.0,18.,43.,5.0),
    'micro-HDMI 0': rear(16.7,29.6304,16.43,10.6,8.2,18.,43.,5.0),
    'micro-HDMI 1': rear(3.3,29.6304,16.43,10.6,8.2,18.,43.,5.0),
    'Ethernet': left(17.75,-45.55,20.95,16.,15.,22.,39.,5.0),
    'USB-A stack A lower': left(-1.,-45.5,18.,14.8,7.4,18.,39.,4.8),
    'USB-A stack A upper': left(-1.,-45.5,26.,14.8,7.4,18.,39.,4.8),
    'USB-A stack B lower': left(-19.,-45.28,18.,14.8,7.4,18.,39.,4.8),
    'USB-A stack B upper': left(-19.,-45.28,26.,14.8,7.4,18.,39.,4.8),
}

def common(a,b):
    return round(a.common(b).Volume,6)
def distance(a,b):
    return round(a.distToShape(b)[0],4)
def overlaps(a,b):
    return not (a.XMax<b.XMin or b.XMax<a.XMin or a.YMax<b.YMin or b.YMax<a.YMin or a.ZMax<b.ZMin or b.ZMax<a.ZMin)
def bounds(s):
    b=s.BoundBox; return [b.XMin,b.YMin,b.ZMin,b.XMax,b.YMax,b.ZMax]

# Conservative cavity check plus exact Boolean test of every potentially intersecting Pi solid.
bb=pi.BoundBox
inside=bb.XMin>=-46 and bb.XMax<=53 and bb.YMin>=-46 and bb.YMax<=35.5 and bb.ZMin>=3 and bb.ZMax<=57 and all(math.hypot(x,y)<=57 for x in (bb.XMin,bb.XMax) for y in (bb.YMin,bb.YMax))
assert inside
mounts=[(39,24.5),(39,-24.5),(-19,24.5),(-19,-24.5)]
posts=[(28,-43),(-28,-43),(-15,33.3),(-29,33.3)]
def near_post(b,x,y,z1):
    return b.XMin<=x+4 and b.XMax>=x-4 and b.YMin<=y+4 and b.YMax>=y-4 and b.ZMin<=z1+1e-6 and b.ZMax>=3
candidates=[(i,s) for i,s in enumerate(pi.Solids) if any(near_post(s.BoundBox,x,y,14) for x,y in mounts) or any(near_post(s.BoundBox,x,y,57) for x,y in posts)]
board_hits={str(i): common(s,chassis) for i,s in candidates}
results={}
for name,s in plugs.items():
    close=[(i,p) for i,p in enumerate(pi.Solids) if overlaps(s.BoundBox,p.BoundBox)]
    results[name]={'bounds_mm':bounds(s),'stand_overlap_mm3':common(s,stand),'stand_min_gap_mm':distance(s,stand),'chassis_overlap_mm3':common(s,chassis),'chassis_min_gap_mm':distance(s,chassis),'actual_pi_candidate_solids':len(close),'actual_pi_positive_volume_hits':{str(i):v for i,p in close if (v:=common(s,p))>1e-5}}
pairwise={f'{a} / {b}':{'overlap_mm3':common(s,t),'gap_mm':distance(s,t)} for (a,s),(b,t) in combinations(plugs.items(),2)}
report={'source':'Raspberry Pi Ltd rpi-5b_no_graphics.step (2026, MIT guidance model)','actual_pi_bounds_mm':bounds(pi),'actual_pi_closed_solids':len(pi.Solids),'actual_pi_inside_cavity':inside,'chassis_candidate_intersections_mm3':board_hits,'plug_proxies':results,'plug_pairs':pairwise,'limits':'Straight slender assumed heads; metal insertion, cable flex, latch/strain relief, shell-only surfaces and real cable variation require physical checking. HAT and cooler are still illustrative.'}
(root/'actual_pi_simultaneous_cable_check.json').write_text(json.dumps(report,indent=2))
print(json.dumps(report,indent=2),flush=True)

# Produce an isolated actual-vendor study, with an explicitly cutaway chassis to reveal hardware.
doc=App.newDocument('Actual_Pi5_V4_UNTESTED')
def add(name, shape, color):
    obj=doc.addObject('Part::Feature',name);obj.Shape=shape;obj.Label=name.replace('_',' ')
    if obj.ViewObject is not None:
        obj.ViewObject.ShapeColor=color
    return obj
cut=chassis.cut(Part.makeBox(130,45,70,V(-65,-76.5,5))).cut(Part.makeBox(45,120,70,V(-87.5,-60,5)))
add('Cutaway_Chassis_view_only',cut,(.86,.88,.88))
add('Stand',stand,(.15,.23,.27))
add('Actual_Raspberry_Pi_5_vendor_STEP',pi,(.48,.56,.53))
def proxy_box(name, width, depth, height, cx, cy, z, color):
    add(name,Part.makeBox(width,depth,height,V(cx-width/2,cy-depth/2,z)),color)
proxy_box('Active_Cooler_envelope',63.5,42.5,13.7,10.75,.75,15.6,(.56,.61,.65))
proxy_box('M2_HAT_Standard_envelope',65,56.5,1.6,10,0,31.6,(.2,.5,.35))
proxy_box('SSD_2242_envelope',42,22,8,10.5,0,33.2,(.2,.3,.25))
proxy_box('PCIe_ribbon_clearance',11,13,23.6,46,2,15.6,(.85,.6,.2))
for x,y in mounts:
    add('Shared_HAT_spacer',Part.makeCylinder(2.6,16,V(x,y,15.6)).cut(Part.makeCylinder(1.4,16,V(x,y,15.6))),(.8,.6,.2))
for i,(name,s) in enumerate(plugs.items()):
    add('Plug_'+str(i+1)+'_'+name.replace(' ','_').replace('-','_'),s,(.4,.3,.7) if 'HDMI' in name else (.8,.6,.15) if name=='Ethernet' else (.12,.45,.7) if 'USB-A' in name else (.15,.19,.22))
doc.recompute()
doc.saveAs(str(root/'Actual_Pi5_and_Cables_V4_UNTESTED.FCStd'))
App.closeDocument(doc.Name)
