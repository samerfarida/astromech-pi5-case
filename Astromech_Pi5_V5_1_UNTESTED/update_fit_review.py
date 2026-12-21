"""Create independent V5.1 hardware fit models and conservative reinforcement-zone checks."""
import json,math,sys
from pathlib import Path
sys.path.insert(0,'/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as App,Part
V=App.Vector
root=Path(__file__).resolve().parent
base=Path(sys.argv[1]) if len(sys.argv)>1 else root.parent/'Astromech_Pi5_V5_UNTESTED'
ch=Part.read(str(root/'Chassis_V5_1_UNTESTED.step'))
cut=ch.cut(Part.makeBox(130,15,70,V(-65,29,5))).cut(Part.makeBox(13,120,70,V(-55,-60,5)))
zones=[Part.makeBox(8.4,6.5,8.4,V(x-4.2,-49,z-4.2)) for x in (-27,27) for z in (19,46)]
def gap(a,b):
    return math.sqrt(sum(max(0,lo-hi,lo2-hi2)**2 for lo,hi,lo2,hi2 in [(a.XMin,b.XMax,b.XMin,a.XMax),(a.YMin,b.YMax,b.YMin,a.YMax),(a.ZMin,b.ZMax,b.ZMin,a.ZMax)]))
posts=[ch.common(Part.makeCylinder(4,54.1,V(x,34,2.9))) for x in (-40,40)]
def solid_clearance(shape,zone):
    solids=shape.Solids
    candidates=sorted((gap(s.BoundBox,zone.BoundBox),i,s) for i,s in enumerate(solids))
    minimum=float('inf');intersection=0.
    for lower,_,s in candidates:
        if lower>minimum:break
        distance=s.distToShape(zone)[0]
        minimum=min(minimum,distance)
        if distance<1e-7:intersection+=s.common(zone).Volume
    return {'gap_mm':round(minimum,4),'overlap_mm3':round(intersection,6)}
report={};post_report={}
for suffix in ('','_LOCAL'):
    src=base/('Actual_Pi5_HAT_ThermalReview_V5'+suffix+'_UNTESTED.FCStd')
    if not src.exists():continue
    d=App.openDocument(str(src))
    d.getObject('Cutaway_Chassis_view_only').Shape=cut
    if suffix:
        for o in d.Objects:
            if not hasattr(o,'Shape') or o.Name in ('Cutaway_Chassis_view_only','Stand'):continue
            report[o.Name]=round(min(gap(z.BoundBox,o.Shape.BoundBox) for z in zones),4)
            post_report[o.Name]=[solid_clearance(o.Shape,post) for post in posts]
            print(o.Name,report[o.Name],post_report[o.Name],flush=True)
    d.recompute();d.saveAs(str(root/('Actual_Pi5_HAT_HardwareReview_V5_1'+suffix+'_UNTESTED.FCStd')));App.closeDocument(d.Name)
(root/'reinforcement_clearance_bounds.json').write_text(json.dumps({'method':'Minimum bounding-box separation from conservative reinforcement envelopes to existing actual CAD objects; positive separation excludes collision. V5 retained clearance outside the new anchor zones.','mm':report,'rear_post_exact_clipped_geometry_clearances':post_report},indent=2)+'\n')
print(report,flush=True)
