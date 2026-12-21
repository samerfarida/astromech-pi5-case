"""Validate the closed front apertures and removable accessories with existing vendor CAD."""
import sys,json,math
from pathlib import Path
sys.path.insert(0,'/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as App,Part
V=App.Vector
root=Path(__file__).resolve().parent
base=Path(sys.argv[1]) if len(sys.argv)>1 else root.parent/'Astromech_Pi5_V5_1_UNTESTED'
old=Part.read(str(base/'Astromech_Assembly_V5_1_UNTESTED.step'))
new=Part.read(str(root/'Astromech_Assembly_V5_2_UNTESTED.step'))
decor=Part.read(str(root/'Optional_Explorer_Assembly_V5_2_UNTESTED.step'))
addition=new.Solids[0].cut(old.Solids[0])
print('Solid closure addition volume (mm3):',addition.Volume,flush=True)
names=['long_antenna','short_antenna','left_utility_panel','right_utility_panel','face_accent','left_leg_panel','right_leg_panel','left_base_tread','right_base_tread']
assert len(decor.Solids)==17, len(decor.Solids)
extras=list(zip(names,decor.Solids[8:]))
def gap(a,b):
    return math.sqrt(sum(max(0,lo-hi,lo2-hi2)**2 for lo,hi,lo2,hi2 in [(a.XMin,b.XMax,b.XMin,a.XMax),(a.YMin,b.YMax,b.YMin,a.YMax),(a.ZMin,b.ZMax,b.ZMin,a.ZMax)]))
def compare(a,b):
    candidates=sorted((gap(x.BoundBox,y.BoundBox),i,j,x,y) for i,x in enumerate(a.Solids) for j,y in enumerate(b.Solids))
    minimum=float('inf');intersection=0
    for lower,i,j,x,y in candidates:
        if lower>minimum:break
        # Bounding box is conservative for positive separation; exact solid check for possible overlap.
        if lower>0:
            minimum=min(lower,minimum);continue
        distance=x.distToShape(y)[0]
        minimum=min(distance,minimum)
        if distance<1e-7:intersection+=x.common(y).Volume
    return {'conservative_gap_mm':round(minimum,4),'overlap_mm3':round(intersection,6)}
def plane_area(part,o,u,v,w,h):
    pts=[o,o+w*u,o+w*u+h*v,o+h*v,o]
    face=Part.Face(Part.makePolygon(pts))
    return round(face.Area-face.common(part).Area,3)
def vent_sections(case):
    c,h,_,_,crown,_,*_=case.Solids
    circle=Part.Face(Part.Wire([Part.makeCircle(26,V(0,0,113),V(0,0,1))]))
    return {'floor_slots_mm2':plane_area(c,V(-13,-26,1.5),V(1,0,0),V(0,1,0),45,52),
            'left_vent_band_mm2':plane_area(c,V(-47.5,-28,35),V(0,1,0),V(0,0,1),56,16),
            'right_vent_band_mm2':plane_area(c,V(54.5,-22,29),V(0,1,0),V(0,0,1),44,22),
            'front_hatch_slots_mm2':plane_area(h,V(-22,-50.3,17),V(1,0,0),V(0,0,1),44,33),
            'crown_vent_region_mm2':round(circle.Area-circle.common(crown).Area,3),
            'four_front_wing_windows_mm2':round(sum(plane_area(c,V(x-3,-47.5,z),V(1,0,0),V(0,0,1),6,9) for x in (-32,32) for z in (29,41)),3)}
report={'added_chassis_volume_mm3':round(addition.Volume,4),'vent_sections':{'V5_1':vent_sections(old),'V5_2':vent_sections(new)},'actual_hardware_clearance':{},'accessory_mount_gaps':{},'notes':'Positive conservative gaps prove separated shape bounding boxes; exact B-rep evaluation only when bounding boxes touch. Vent section measurements are geometry only. No physical airflow, thermal or adhesive retention tests.'}
for suffix in ('','_LOCAL'):
    src=base/('Actual_Pi5_HAT_HardwareReview_V5_1'+suffix+'_UNTESTED.FCStd')
    if not src.exists():continue
    doc=App.openDocument(str(src))
    ch=new.Solids[0]
    doc.getObject('Cutaway_Chassis_view_only').Shape=ch.cut(Part.makeBox(130,15,70,V(-65,29,5))).cut(Part.makeBox(13,120,70,V(-55,-60,5)))
    if suffix:
        for o in doc.Objects:
            if not hasattr(o,'Shape') or o.Name in ('Cutaway_Chassis_view_only','Stand'):continue
            report['actual_hardware_clearance'][o.Name]={'front_closures':compare(addition,o.Shape),'accessories':{name:compare(s,o.Shape) for name,s in extras}}
            print(o.Name,report['actual_hardware_clearance'][o.Name]['front_closures'],flush=True)
    doc.recompute();doc.saveAs(str(root/('Actual_Pi5_HAT_HardwareReview_V5_2'+suffix+'_UNTESTED.FCStd')));App.closeDocument(doc.Name)
for i,(name,s) in enumerate(extras):
    host=4 if i<2 else 3 if i<5 else 5
    report['accessory_mount_gaps'][name]={'host_index':host,'gap_mm':round(s.distToShape(new.Solids[host])[0],4),'overlap_mm3':round(s.common(new.Solids[host]).Volume,6)}
(root/'v5_2_fit_report.json').write_text(json.dumps(report,indent=2)+'\n')
print('Vent sections:',report['vent_sections'],flush=True)
print('Accessory mount gaps:',report['accessory_mount_gaps'],flush=True)
