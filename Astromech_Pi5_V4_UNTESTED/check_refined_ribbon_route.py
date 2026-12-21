"""Evaluate a slightly gentler trial bend using real Pi/HAT CAD and the aligned third-party cooler."""
import json,sys,math
from pathlib import Path
sys.path.insert(0,'/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as App,Part
root=Path(__file__).resolve().parent
V=App.Vector
doc=App.openDocument(str(root/'Actual_Pi5_HAT_and_Cables_V4_UNTESTED.FCStd'))
cool=Part.read(str(root/'cooler_reference/Adafruit_Cooler_aligned_LOCAL_REFERENCE.step'))
hat=doc.getObject('Actual_Raspberry_Pi_M2_HAT_Standard_vendor_STEP').Shape
pi=doc.getObject('Actual_Raspberry_Pi_5_vendor_STEP').Shape
ssd=doc.getObject('SSD_2242_exposed_allowance').Shape
case=Part.read(str(root/'Astromech_Assembly_V4_UNTESTED.step'))
# Preserve the two nominal connector exit points while increasing the swept bend radius.
x0=40.2; z0=19.4; radius=3.5; zend=33.9; zturn=zend-radius; mouth=36.325
width=9.;thickness=.3;y=-2.
outer=[(x0+thickness/2,z0),(x0+thickness/2,zturn)]
inner=[(x0-thickness/2,z0),(x0-thickness/2,zturn)]
for i in range(1,25):
 t=math.pi/2*i/24
 outer.append((x0-radius+(radius+thickness/2)*math.cos(t),zturn+(radius+thickness/2)*math.sin(t)))
 inner.append((x0-radius+(radius-thickness/2)*math.cos(t),zturn+(radius-thickness/2)*math.sin(t)))
outer.append((mouth,zend+thickness/2));inner.append((mouth,zend-thickness/2))
poly=[V(x,y-width/2,z) for x,z in outer+inner[::-1]];poly.append(poly[0])
ribbon=Part.Face(Part.makePolygon(poly)).extrude(V(0,width,0))
def boxgap(a,b):
 return math.sqrt(sum(max(0,l1-h2,l2-h1)**2 for l1,h1,l2,h2 in [(a.XMin,a.XMax,b.XMin,b.XMax),(a.YMin,a.YMax,b.YMin,b.YMax),(a.ZMin,a.ZMax,b.ZMin,b.ZMax)]))
def compare(shape):
 b=ribbon.BoundBox;candidates=sorted((boxgap(b,s.BoundBox),i,s) for i,s in enumerate(shape.Solids))
 distance=float('inf');overlap=0.
 for low,i,s in candidates:
  if low>distance and low>0:break
  if low<1e-7:overlap+=ribbon.common(s).Volume
  if low<=distance:distance=min(distance,ribbon.distToShape(s)[0])
 return {'overlap_mm3':round(overlap,6),'gap_mm':round(distance,4)}
report={'route':{'width_mm':width,'thickness_mm':thickness,'assumed_bend_radius_mm':radius,'centerline_exposed_length_mm':round(zturn-z0+math.pi*radius/2+(x0-radius-mouth),3),'contact_insertion_excluded':True},
        'cooler_third_party':compare(cool),'actual_hat':compare(hat),'actual_pi':compare(pi),'SSD_2242_exposed_allowance':compare(ssd),
        'case':{n:compare(s) for n,s in zip(['chassis','hatch','collar','dome','crown','stand','badge','eye'],case.Solids)}}
(root/'cooler_reference'/'refined_ribbon_clearance.json').write_text(json.dumps(report,indent=2))
print(json.dumps(report,indent=2),flush=True)
assert all(report[n]['overlap_mm3']<1e-5 for n in ('cooler_third_party','actual_hat','actual_pi','SSD_2242_exposed_allowance'))
assert all(v['overlap_mm3']<1e-5 for v in report['case'].values())
obj=doc.getObject('Trial_PCIe_ribbon_route');obj.Shape=ribbon;obj.Label='Refined trial PCIe ribbon 3.5 mm radius'
doc.recompute();doc.saveAs(str(root/'Actual_Pi5_HAT_RibbonReview_V4_UNTESTED.FCStd'))
# Detailed reference assembly remains local because source redistribution license is unconfirmed.
doc.removeObject('Active_Cooler_envelope')
obj=doc.addObject('Part::Feature','Third_party_Cooler_aligned_reference');obj.Shape=cool
doc.recompute();doc.saveAs(str(root/'Actual_Pi5_HAT_CoolerReference_RibbonReview_V4_LOCAL_UNTESTED.FCStd'))
App.closeDocument(doc.Name)
