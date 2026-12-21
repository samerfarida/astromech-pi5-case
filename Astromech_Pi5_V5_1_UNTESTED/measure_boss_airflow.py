"""Exact local boss clearance and CAD opening section audit using installed FreeCAD."""
import sys,json,math
from pathlib import Path
sys.path.insert(0,'/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as A,Part
V=A.Vector
p=Path(__file__).resolve().parent
base=Path(sys.argv[1]) if len(sys.argv)>1 else p.parent/'Astromech_Pi5_V4_UNTESTED'
old=Part.read(str(base/'Astromech_Assembly_V4_UNTESTED.step'))
new=Part.read(str(p/'Astromech_Assembly_V5_1_UNTESTED.step'))
c=Part.read(str(base/'cooler_reference/Adafruit_Cooler_aligned_LOCAL_REFERENCE.step'))
def gap(a,b):
    return round(a.distToShape(b)[0],4)
def local(case,i,x,y):
    # Isolate the mounting pillar at z=10..14. Entire pin tip is above z=11.9.
    # Nearby wall, base and other pillars are outside this local region.
    s=case.Solids[0].common(Part.makeBox(12,12,6,V(x-6,y-6,9)))
    pin=c.Solids[i]
    return {'distance_mm':gap(pin,s),'overlap_mm3':round(pin.common(s).Volume,6)}
result={'boss_pin_local':{}}
for i,x,y in [(4,39,24.5),(5,-19,-24.5)]:
    result['boss_pin_local'][f'{x},{y}']={'v4':local(old,i,x,y),'v5':local(new,i,x,y)}
print('boss gap',result,flush=True)
def area(case,index,o,u,v,w,h):
    pts=[o,o+w*u,o+w*u+h*v,o+h*v,o]
    f=Part.Face(Part.makePolygon(pts));return round(f.Area-f.common(case.Solids[index]).Area,3)
def section(case,version):
    crown=Part.Face(Part.Wire([Part.makeCircle(26,V(0,0,113),V(0,0,1))]))
    return {'floor_slots_mm2':area(case,0,V(-13,-26,1.5),V(1,0,0),V(0,1,0),45,52),
            'left_vent_band_mm2':area(case,0,V(-47.5,-28,35),V(0,1,0),V(0,0,1),56,16),
            'right_vent_band_mm2':area(case,0,V(54.5,-22,29),V(0,1,0),V(0,0,1),44,22),
            'front_hatch_slots_mm2':area(case,1,V(-22,-50.3,17),V(1,0,0),V(0,0,1),44,33),
            'crown_vent_region_mm2':round(crown.Area-crown.common(case.Solids[4]).Area,3),
            'free_height_below_chassis_mm':5 if version==4 else 7}
result['vent_sections']={'V4':section(old,4),'V5_1':section(new,5),'method':'B-rep planar section free area; limited to the chosen common sampling bands. Geometric openings, no CFD or measured airflow.'}
print('vent sections',result['vent_sections'],flush=True)
# The outer surface of a 4 mm OD metal spacer may move 0.6 mm inward compared to 5.2 mm proxy.
# Check actual third-party solid against hypothetical hardware, same centres.
result['optional_slim_spacers']=[]
for x,y in [(39,24.5),(39,-24.5),(-19,24.5),(-19,-24.5)]:
    sp=Part.makeCylinder(2,18,V(x,y,15.6)).cut(Part.makeCylinder(1.4,20,V(x,y,14.6)))
    result['optional_slim_spacers'].append({'center':[x,y],'gap_mm':gap(c,sp)})
result['fan_inlet_proxy']={'fan_cover_max_z_mm':round(c.Solids[3].BoundBox.ZMax,3),'HAT_min_z_stock_mm':30.1,'stock_geometric_gap_mm':round(30.1-c.Solids[3].BoundBox.ZMax,3),'raised_2mm_geometric_gap_mm':round(32.1-c.Solids[3].BoundBox.ZMax,3),'manufacturer_free_air_max_cfm':1.09,'illustrative_only':True}
(p/'boss_airflow_report.json').write_text(json.dumps(result,indent=2))
print(json.dumps(result,indent=2),flush=True)
