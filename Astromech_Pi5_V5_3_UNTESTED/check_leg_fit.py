"""Exact stand-to-cable and mounting checks using installed FreeCAD, plus footprint comparison.
The Text-to-CAD static mass-scenario study is recorded separately in stability_report.json.
"""
import json,math,sys
from pathlib import Path
sys.path.insert(0,'/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as App,Part
V=App.Vector
root=Path(__file__).resolve().parent
base=Path(sys.argv[1]) if len(sys.argv)>1 else root.parent/'Astromech_Pi5_V5_2_UNTESTED'
old=Part.read(str(base/'Stand_V5_2_UNTESTED.step'))
new=Part.read(str(root/'Stand_V5_3_UNTESTED.step'))
decor=Part.read(str(root/'Optional_Explorer_Assembly_V5_3_UNTESTED.step'))
case=Part.read(str(root/'Astromech_Assembly_V5_3_UNTESTED.step'))
assert len(decor.Solids)==17 and len(case.Solids)==8
names=['long_antenna','short_antenna','left_utility_panel','right_utility_panel','face_accent','left_knee_cap','right_knee_cap','left_base_tread','right_base_tread']
extras=list(zip(names,decor.Solids[8:]))
def bbox_gap(a,b):
    return math.sqrt(sum(max(0,lo-hi,lo2-hi2)**2 for lo,hi,lo2,hi2 in [(a.XMin,b.XMax,b.XMin,a.XMax),(a.YMin,b.YMax,b.YMin,a.YMax),(a.ZMin,b.ZMax,b.ZMin,a.ZMax)]))
def exact(a,b):
    gap=a.distToShape(b)[0]
    return {'gap_mm':round(gap,4),'overlap_mm3':round(a.common(b).Volume,6) if gap<1e-7 else 0.0}
def conservative(a,b):
    gg=bbox_gap(a.BoundBox,b.BoundBox)
    if gg>1e-7:return {'minimum_gap_bound_mm':round(gg,4),'overlap_mm3':0.0}
    # Whole hardware compounds can have broad box overlaps while individual
    # vendor solids are spatially separate. Filter by their bounds first.
    best=float('inf');vol=0.
    for lower,i,x in sorted((bbox_gap(a.BoundBox,x.BoundBox),i,x) for i,x in enumerate(b.Solids)):
        if lower>best:break
        if lower>1e-7:best=min(best,lower)
        else:
            checked=exact(a,x);best=min(best,checked['gap_mm']);vol+=checked['overlap_mm3']
    return {'minimum_gap_bound_mm':round(best,4),'overlap_mm3':round(vol,6)}
def footprint(s):
    z=s.BoundBox.ZMin
    faces=[f for f in s.Faces if abs(f.BoundBox.ZMin-z)<1e-5 and abs(f.BoundBox.ZMax-z)<1e-5]
    return {'ground_z_mm':round(z,4),'contact_area_mm2':round(sum(f.Area for f in faces),3),
            'contact_bounds_mm':[round(min(f.BoundBox.XMin for f in faces),3),round(min(f.BoundBox.YMin for f in faces),3),round(max(f.BoundBox.XMax for f in faces),3),round(max(f.BoundBox.YMax for f in faces),3)]}
plane=Part.Face(Part.makePolygon([V(-14,-23,-9.5),V(32,-23,-9.5),V(32,23,-9.5),V(-14,23,-9.5),V(-14,-23,-9.5)]))
report={'foot_contact':{'V5_2':footprint(old),'V5_3':footprint(new)},
        'stand_solid_count':len(new.Solids),
        'stand_volume_mm3':round(new.Volume,3),
        'stand_to_chassis':exact(new,case.Solids[0]),
        'dock_intake_section_mm2':{'V5_2':round(plane.Area-plane.common(old).Area,3),'V5_3':round(plane.Area-plane.common(new).Area,3)},
        'cable_heads':{},'raised_leg_hardware':{},'accessory_mount_gaps':{},
        'notes':'The eight plug heads are dimensional proxies. Positive CAD clearance is not a physical tolerance or latching test. Raised leg envelopes check against actual vendor CAD, exact where bounds overlap.'}
# The lower dock footprint, mounting cylinders and intake are unchanged. Inspect both raised legs
# in their actual shapes, split by side so the broad whole-dock bounding box does not obscure gaps.
raised=[new.common(Part.makeBox(40,35,47,V(-81,-60,0))),new.common(Part.makeBox(40,35,47,V(41,-60,0)))]
for suffix in ('','_LOCAL'):
    src=base/('Actual_Pi5_HAT_HardwareReview_V5_2'+suffix+'_UNTESTED.FCStd')
    if not src.exists():continue
    doc=App.openDocument(str(src))
    doc.getObject('Stand').Shape=new
    if suffix:
        for o in doc.Objects:
            if not hasattr(o,'Shape') or o.Name in ('Cutaway_Chassis_view_only','Stand'):continue
            if o.Name.startswith('Plug_'):
                report['cable_heads'][o.Name]={'V5_2_stand':exact(old,o.Shape),'V5_3_stand':exact(new,o.Shape),
                    'knee_caps_and_treads':{n:conservative(s,o.Shape) for n,s in extras[5:]}}
            else:
                report['raised_leg_hardware'][o.Name]=[conservative(s,o.Shape) for s in raised]
            print(o.Name,report['cable_heads'].get(o.Name,report['raised_leg_hardware'].get(o.Name)),flush=True)
    doc.recompute()
    doc.saveAs(str(root/('Actual_Pi5_HAT_HardwareReview_V5_3'+suffix+'_UNTESTED.FCStd')))
    App.closeDocument(doc.Name)
for n,s in extras[5:]:
    report['accessory_mount_gaps'][n]=exact(s,new)
report['minimum_cable_to_dock_mm']=min(v['V5_3_stand']['gap_mm'] for v in report['cable_heads'].values())
report['minimum_cable_to_cosmetic_mm']=min(a['minimum_gap_bound_mm'] for v in report['cable_heads'].values() for a in v['knee_caps_and_treads'].values())
(root/'leg_fit_report.json').write_text(json.dumps(report,indent=2)+'\n')
print('Footprint:',report['foot_contact'],flush=True)
print('Dock intake:',report['dock_intake_section_mm2'],flush=True)
print('Minimum cable to dock:',report['minimum_cable_to_dock_mm'],flush=True)
print('Minimum cable to cosmetic:',report['minimum_cable_to_cosmetic_mm'],flush=True)
