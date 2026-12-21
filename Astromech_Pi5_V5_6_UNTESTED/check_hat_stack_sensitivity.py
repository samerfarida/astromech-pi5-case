"""Local exact HAT / ribbon sensitivity study for replacement 16 mm standoff.
The 0.5 mm spacer shim is only an optional clearance study; actual GPIO engagement is unverified.
"""
import sys,math,json
from pathlib import Path
sys.path.insert(0,'/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as App,Part
V=App.Vector
root=Path(__file__).resolve().parent;project=root.parent
hat=Part.read(str(root/'vendor_hat/rpi_m2-m-key-hat.step'));hat.translate(V(-42.5,-28,31.6));hat.rotate(V(0,0,0),V(0,0,1),180)
cool=Part.read(str(project/'Hardware_References_LOCAL/Adafruit_Cooler_aligned_LOCAL_REFERENCE.step'))
ch=Part.read(str(root/'Chassis_V5_6_UNTESTED.step'))
def box_gap(a,b):
 return math.sqrt(sum(max(0,lo1-hi2,lo2-hi1)**2 for lo1,hi1,lo2,hi2 in [(a.XMin,a.XMax,b.XMin,b.XMax),(a.YMin,a.YMax,b.YMin,b.YMax),(a.ZMin,a.ZMax,b.ZMin,b.ZMax)]))
def compare(a,b):
 # Exact per-solid checks prune pairs whose bounding boxes cannot improve the current distance.
 candidates=sorted((box_gap(sa.BoundBox,sb.BoundBox),i,j,sa,sb) for i,sa in enumerate(a.Solids) for j,sb in enumerate(b.Solids))
 distance=float('inf');overlap=0
 for lower,i,j,sa,sb in candidates:
  if lower>distance and lower>1e-7:break
  gap=sa.distToShape(sb)[0];distance=min(distance,gap)
  if gap<1e-7:overlap+=sa.common(sb).Volume
 return {'gap_mm':round(distance,6),'overlap_mm3':round(overlap,6)}
def route(delta):
 x=40.2;z0=19.4;r=3.5;zend=33.9+delta;zt=zend-r;mouth=36.325;t=.3;y=-2
 outer=[(x+t/2,z0),(x+t/2,zt)];inner=[(x-t/2,z0),(x-t/2,zt)]
 for i in range(1,25):
  angle=math.pi/2*i/24
  outer.append((x-r+(r+t/2)*math.cos(angle),zt+(r+t/2)*math.sin(angle)))
  inner.append((x-r+(r-t/2)*math.cos(angle),zt+(r-t/2)*math.sin(angle)))
 outer.append((mouth,zend+t/2));inner.append((mouth,zend-t/2))
 poly=[V(x,y-4.5,z) for x,z in outer+inner[::-1]];poly.append(poly[0])
 return Part.Face(Part.makePolygon(poly)).extrude(V(0,9,0))
results={}
for name,z in [('vendor_board_plus_16',31.276),('nominal_1_6_board_plus_16',31.6),('vendor_board_plus_16_and_0_5_shim',31.776)]:
 delta=z-31.6;h=hat.copy();h.translate(V(0,0,delta));rib=route(delta);ssd=Part.makeBox(38,22,8,V(-18.5,-11.5,34.55+delta))
 # Each cooler solid compared against HAT, where the nearest may be point/edge contact.
 c=[compare(h,cool)]
 results[name]={'hat_board_bottom_mm':z,'hat_cooler_minimum_gap_mm':min(i['gap_mm'] for i in c),'hat_cooler_overlap_mm3':sum(i['overlap_mm3'] for i in c),
  'ribbon_to_hat':compare(rib,h),'ribbon_to_cooler':compare(rib,cool),'ribbon_to_chassis':compare(rib,ch),'ssd_allowance_to_chassis':compare(ssd,ch),'ribbon_to_ssd_allowance':compare(rib,ssd)}
 print(name,results[name],flush=True)
(root/'hat_stack_sensitivity_report.json').write_text(json.dumps({'assumptions':'9×0.3 mm ribbon, radius 3.5 mm, connectors excluded; shift HAT ribbon end by PCB datum; SSD exposed allowance; 0.5 mm shim trial requires measuring actual mating depth of GPIO stacking header before considering use.','results':results},indent=2)+'\n')
