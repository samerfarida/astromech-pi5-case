"""Installed FreeCAD Python: compare enclosure, stock hardware and optional elevated HAT geometry."""
import json, math, sys
from pathlib import Path
sys.path.insert(0,'/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as App, Part
V=App.Vector
root=Path(__file__).resolve().parent
base=root.parent/'Astromech_Pi5_V4_UNTESTED'
if len(sys.argv)>1: base=Path(sys.argv[1])
names=['chassis','hatch','collar','dome','crown','stand','badge','eye']
old=Part.read(str(base/'Astromech_Assembly_V4_UNTESTED.step'))
new=Part.read(str(root/'Astromech_Assembly_V5_UNTESTED.step'))
doc=App.openDocument(str(base/'Actual_Pi5_HAT_RibbonReview_V4_UNTESTED.FCStd'))
cool=Part.read(str(base/'cooler_reference/Adafruit_Cooler_aligned_LOCAL_REFERENCE.step'))
hat=doc.getObject('Actual_Raspberry_Pi_M2_HAT_Standard_vendor_STEP').Shape
pi=doc.getObject('Actual_Raspberry_Pi_5_vendor_STEP').Shape
ssd=doc.getObject('SSD_2242_exposed_allowance').Shape
ribbon=doc.getObject('Trial_PCIe_ribbon_route').Shape
spacers=[o.Shape for o in doc.Objects if o.Name.startswith('Shared_HAT_spacer')]
plugs=[o for o in doc.Objects if o.Name.startswith('Plug_')]
def boxgap(a,b):
    return math.sqrt(sum(max(0,blo-ahi,alo-bhi)**2 for alo,ahi,blo,bhi in [(a.XMin,a.XMax,b.XMin,b.XMax),(a.YMin,a.YMax,b.YMin,b.YMax),(a.ZMin,a.ZMax,b.ZMin,b.ZMax)]))
def compare(a,b):
    aa=[(s,s.BoundBox) for s in a.Solids];bb=[(s,s.BoundBox) for s in b.Solids]
    candidates=sorted((boxgap(xb,yb),i,j) for i,(_,xb) in enumerate(aa) for j,(_,yb) in enumerate(bb))
    gap=float('inf');volume=0.
    for lower,i,j in candidates:
        if lower>gap and lower>0:break
        x,y=aa[i][0],bb[j][0]
        if lower<=gap:
            distance=x.distToShape(y)[0]
            if distance<1e-7:volume+=x.common(y).Volume
            gap=min(gap,distance)
    return {'gap_mm':round(gap,4),'overlap_mm3':round(volume,6)}
def shifted(s,z):
    s=s.copy();s.translate(V(0,0,z));return s
def check_case(s,case):
    return {n:compare(s,t) for n,t in zip(names,case.Solids)}
def make_ribbon(z):
    x0=40.2;z0=19.4;r=3.5;zend=33.9+z;turn=zend-r;mouth=36.325
    outer=[(x0+.15,z0),(x0+.15,turn)];inner=[(x0-.15,z0),(x0-.15,turn)]
    for i in range(1,25):
        t=math.pi/2*i/24
        outer.append((x0-r+(r+.15)*math.cos(t),turn+(r+.15)*math.sin(t)))
        inner.append((x0-r+(r-.15)*math.cos(t),turn+(r-.15)*math.sin(t)))
    outer.append((mouth,zend+.15));inner.append((mouth,zend-.15))
    polygon=[V(x,-6.5,zz) for x,zz in outer+inner[::-1]];polygon.append(polygon[0])
    return Part.Face(Part.makePolygon(polygon)).extrude(V(0,9,0)),round(turn-z0+math.pi*r/2+x0-r-mouth,3)
print('Checking detailed cooler, HAT and plugs',flush=True)
baseline=json.loads((base/'cooler_reference/cooler_comparison_initial.json').read_text())
report={'stock':{'cooler_to_case_v4':baseline['cooler_to_case'],
                  'cooler_to_chassis_v5':compare(cool,new.Solids[0]),
                  'cooler_to_stand_v5':compare(cool,new.Solids[5]),
                  'cooler_to_hat':baseline['actual_hat_to_cooler'],
                  'cooler_to_spacers':baseline['cooler_to_shared_spacers'],
                  'hat_to_chassis_v5':{'minimum_bound_mm':1.3789,'basis':'V4 exact clearance; chassis changes subtract material only'},
                  'ribbon_to_chassis_v5':{'minimum_bound_mm':12.65,'basis':'V4 exact clearance; chassis changes subtract material only'},
                  'ssd_to_chassis_v5':{'minimum_bound_mm':18.8,'basis':'V4 exact clearance; chassis changes subtract material only'},
                  'cooler_to_ribbon':{'gap_mm':4.541,'overlap_mm3':0}},
        'plugs':{o.Name:{'chassis':compare(o.Shape,new.Solids[0]),'stand':compare(o.Shape,new.Solids[5])} for o in plugs}}
(root/'thermal_geometry_report.json').write_text(json.dumps(report,indent=2))
print('Stock results',json.dumps(report['stock']),flush=True)
print('Checking alternative taller hardware',flush=True)
raised=shifted(hat,2);raised_ssd=shifted(ssd,2);rr,rrlen=make_ribbon(2)
slim=[]
for x,y in [(39,24.5),(39,-24.5),(-19,24.5),(-19,-24.5)]:
    slim.append(Part.makeCylinder(2.0,18,V(x,y,15.6)).cut(Part.makeCylinder(1.4,20,V(x,y,14.6))))
report['optional_18mm_stack']={'requires':'compatible 18 mm GPIO stacking header and 18 mm metal standoffs with 4 mm OD; connector engagement, cable length and hardware availability unverified','cooler_to_hat':compare(cool,raised),'cooler_to_spacers':[compare(cool,s) for s in slim],'hat_to_chassis':compare(raised,new.Solids[0]),'ssd_to_chassis':compare(raised_ssd,new.Solids[0]),'ribbon_to_cooler':compare(rr,cool),'ribbon_to_hat':compare(rr,raised),'ribbon_to_pi':compare(rr,pi),'ribbon_to_chassis':compare(rr,new.Solids[0]),'ribbon_exposed_length_mm':rrlen}
print('Optional results',json.dumps(report['optional_18mm_stack']),flush=True)
# Use independently measured section bands from measure_boss_airflow.py.
report['airflow_geometry']={'section_report':'boss_airflow_report.json','manufacturer_blower_max_free_air_CFM':1.09,'method':'CAD section area and geometric access only; no CFD, pressure-flow curve, temperatures or actual flow measured','nominal_fan_cover_top_mm':round(cool.Solids[3].BoundBox.ZMax,3),'hat_min_z_mm':hat.BoundBox.ZMin,'illustrative_curtain_area_formula':'pi * 30 mm * height; ideal unobstructed perimeter, not actual flow area'}
gap=hat.BoundBox.ZMin-cool.Solids[3].BoundBox.ZMax
report['airflow_geometry']['idealized_30mm_fan_perimeter_curtain_mm2']={'stock':round(math.pi*30*gap,1),'raised':round(math.pi*30*(gap+2),1)}
(root/'thermal_geometry_report.json').write_text(json.dumps(report,indent=2))
print(json.dumps(report,indent=2),flush=True)
# New separate editable FreeCAD fit review. Replace cutaway and stand from new printed parts.
ch=new.Solids[0];cut=ch.cut(Part.makeBox(130,15,70,V(-65,29,5))).cut(Part.makeBox(13,120,70,V(-55,-60,5)))
doc.getObject('Cutaway_Chassis_view_only').Shape=cut
doc.getObject('Stand').Shape=new.Solids[5]
doc.recompute();doc.saveAs(str(root/'Actual_Pi5_HAT_ThermalReview_V5_UNTESTED.FCStd'))
for o in doc.Objects:
    if 'Cooler' in o.Name or 'cooler' in o.Name:doc.removeObject(o.Name)
obj=doc.addObject('Part::Feature','Third_party_Cooler_aligned_reference');obj.Shape=cool
doc.recompute();doc.saveAs(str(root/'Actual_Pi5_HAT_ThermalReview_V5_LOCAL_UNTESTED.FCStd'))
App.closeDocument(doc.Name)
