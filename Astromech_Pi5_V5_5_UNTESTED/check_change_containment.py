"""Confirm revised chassis and dock changed only where fasteners are installed."""
import json
from pathlib import Path
import sys
sys.path.insert(0, '/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as App
import Part
root=Path(__file__).resolve().parent
baseline=Path(sys.argv[1]) if len(sys.argv)>1 else root.parent/'Astromech_Pi5_V5_4_UNTESTED'
old_chassis=Part.read(str(baseline/'Chassis_V5_4_UNTESTED.step'))
new_chassis=Part.read(str(root/'Chassis_V5_5_UNTESTED.step'))
old_stand=Part.read(str(baseline/'Stand_V5_4_UNTESTED.step'))
new_stand=Part.read(str(root/'Stand_V5_5_UNTESTED.step'))
# Added material should occur only in the twelve insert pilots and former oversized bottom screw recesses.
seam=[(28,-43),(-28,-43),(-40,34),(40,34)]
V=App.Vector
pilot_regions=[]
for x,y in seam:
    pilot_regions.extend([Part.makeCylinder(2.1,7,V(x,y,50)),Part.makeCylinder(2.1,6,V(x,y,-.1))])
for x in (-27,27):
    for z in (19,46):
        pilot_regions.append(Part.makeCylinder(2.1,6.15,V(x,-49.1,z),V(0,1,0)))
for x,y in [(39,24.5),(39,-24.5),(-19,24.5),(-19,-24.5)]:
    pilot_regions.append(Part.makeCylinder(3.4,2.2,V(x,y,-.1)))
def volume(shape):
    return 0.0 if shape.isNull() else shape.Volume
added=new_chassis.cut(old_chassis)
added_volume=volume(added)
pilot_added=sum(volume(added.common(region)) for region in pilot_regions) if added_volume>0.001 else 0.0
report={
    'chassis_added_volume_mm3':round(added_volume,6),
    'chassis_added_outside_existing_fastener_recesses_mm3':round(max(0,added_volume-pilot_added),6),
    'chassis_removed_volume_mm3':round(volume(old_chassis.cut(new_chassis)),6),
    'stand_added_volume_mm3':round(volume(new_stand.cut(old_stand)),6),
    'stand_removed_volume_mm3':round(volume(old_stand.cut(new_stand)),6),
    'note':'A subset stand cannot reduce the previously measured cable clearance. New chassis material should be restricted to the prior insert pilots and bottom screw recesses; compare the residual volume to zero. Check physical fit.'}
(root/'change_containment_report.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
