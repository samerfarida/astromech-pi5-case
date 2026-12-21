"""Actual Pi + actual Raspberry Pi HAT+ Standard STEP, with explicit cooler/SSD/FFC allowances."""
import json,sys,math
from pathlib import Path
from itertools import combinations
sys.path.insert(0,'/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as App, Part
root=Path(__file__).resolve().parent
V=App.Vector
D=App.openDocument(str(root/'Actual_Pi5_and_Cables_V4_UNTESTED.FCStd'))
HAT=Part.read(str(root/'vendor_hat/rpi_m2-m-key-hat.step'))
# Vendor STEP PCB underside z=0; x/y origin and hole centres align directly with Pi datum.
HAT.translate(V(-42.5,-28,31.6));HAT.rotate(V(0,0,0),V(0,0,1),180)
PI=D.getObject('Actual_Raspberry_Pi_5_vendor_STEP').Shape
CASE=Part.read(str(root/'Astromech_Assembly_V4_UNTESTED.step'))
parts=dict(zip(['chassis','hatch','collar','dome','crown','stand','badge','eye'],CASE.Solids))
COOL=D.getObject('Active_Cooler_envelope').Shape
spacers=[o.Shape for o in D.Objects if o.Name.startswith('Shared_HAT_spacer')]
def calc(a,b):return {'intersection_mm3':round(a.common(b).Volume,6),'minimum_gap_mm':round(a.distToShape(b)[0],4)}
def bb(s):
 b=s.BoundBox;return [round(v,4) for v in (b.XMin,b.YMin,b.ZMin,b.XMax,b.YMax,b.ZMax)]
def close(a,b):
 return not any((a.XMax<b.XMin,b.XMax<a.XMin,a.YMax<b.YMin,b.YMax<a.YMin,a.ZMax<b.ZMin,b.ZMax<a.ZMin))
def candidate_hits(a,b):
 A=[(i,s,s.BoundBox) for i,s in enumerate(a.Solids)]; B=[(j,t,t.BoundBox) for j,t in enumerate(b.Solids)]
 candidates=[(i,j,s,t) for i,s,ab in A for j,t,tb in B if close(ab,tb)]
 hits={}
 for i,j,s,t in candidates:
  v=s.common(t).Volume
  if v>1e-5:hits[f'{i}/{j}']=round(v,6)
 return {'candidates':len(candidates),'volume_hits':hits}
def vendor_box(x0,y0,z0,x1,y1,z1):
 b=Part.makeBox(x1-x0,y1-y0,z1-z0,V(x0,y0,z0));b.translate(V(-42.5,-28,31.6));b.rotate(V(0,0,0),V(0,0,1),180);return b
# SSD: drive slot and screw centres measured from vendor STEP; the exposed headroom begins beyond
# the connector mouth (x=23.1). 2230 and 2242 ends at x=49 and 61, respectively.
SSDS={}
for name,end in [('2230',49.),('2242',61.)]:
 SSDS[name]=vendor_box(23.1,17.5,2.95,end,39.5,9.4)
# Trial ribbon strip: emergence is assumed vertical at x=40.2 mm, Pi connector y=-2.
# Quarter bend R=3 mm, cable width 9 mm, thickness .3 mm. Actual contact depth, flex length and
# minimum bend radius of the supplied cable are unverified and require physical measurement.
x0=40.2;z0=19.4;radius=3.;zturn=30.9;y=-2.;width=9.;thickness=.3
# Construct a closed planar XZ profile from tangent segments and a sampled circular bend.
points=[]
for i in range(13):
 t=math.pi/2*i/12
 points.append((x0-radius+radius*math.cos(t),zturn+radius*math.sin(t)))
outer=[(x0+thickness/2,z0),(x0+thickness/2,zturn)]
inner=[(x0-thickness/2,z0),(x0-thickness/2,zturn)]
for i in range(1,13):
 t=math.pi/2*i/12
 outer.append((x0-radius+(radius+thickness/2)*math.cos(t),zturn+(radius+thickness/2)*math.sin(t)))
 inner.append((x0-radius+(radius-thickness/2)*math.cos(t),zturn+(radius-thickness/2)*math.sin(t)))
# HAT FFC mouth at x=36.225; stop 0.1mm outside, inserted portion not modeled.
outer.append((36.325,zturn+radius+thickness/2));inner.append((36.325,zturn+radius-thickness/2))
poly=[V(x,y-width/2,z) for x,z in outer+inner[::-1]];poly.append(poly[0])
ribbon=Part.Face(Part.makePolygon(poly)).extrude(V(0,width,0))
report={'source':'RP-010916-CA-1 Raspberry Pi M.2 HAT+ 3D STEP, published 4 Dec 2026',
        'source_url':'https://pip.raspberrypi.com/categories/1000-raspberry-pi-m-2-m-key-hat',
        'hat_solids':len(HAT.Solids),'hat_bounds':bb(HAT),'pi_hat':candidate_hits(PI,HAT),
        'hat_to_enclosure':{n:calc(HAT,s) for n,s in parts.items()},
        'hat_to_spacers':[calc(HAT,s) for s in spacers],
        'hat_to_conservative_cooler':calc(HAT,COOL),
        'hat_cooler_intersections_by_solid': {str(i):round(s.common(COOL).Volume,5) for i,s in enumerate(HAT.Solids) if close(s.BoundBox,COOL.BoundBox) and s.common(COOL).Volume>1e-5},
        'ssd':{},'ribbon':{'bounds':bb(ribbon),'assumed_bend_radius_mm':radius,'width_mm':width,'thickness_mm':thickness,
                           'to_enclosure':{n:calc(ribbon,s) for n,s in parts.items()},
                           'to_hat':calc(ribbon,HAT),'to_pi':candidate_hits(ribbon,PI),
                           'to_conservative_cooler':calc(ribbon,COOL)}}
for name,s in SSDS.items():
 report['ssd'][name]={'bounds':bb(s),'to_enclosure':{n:calc(s,t) for n,t in parts.items()},'to_hat':calc(s,HAT),'to_ribbon':calc(s,ribbon)}
(root/'actual_hat_ssd_ribbon_clearance.json').write_text(json.dumps(report,indent=2))
print(json.dumps(report,indent=2),flush=True)
# New isolated model for preview. Vendor HAT replaces the board envelope. Existing case and cable model unchanged.
D.removeObject('M2_HAT_Standard_envelope');D.removeObject('SSD_2242_envelope');D.removeObject('PCIe_ribbon_clearance')
def add(name,shape):
 o=D.addObject('Part::Feature',name);o.Shape=shape;return o
add('Actual_Raspberry_Pi_M2_HAT_Standard_vendor_STEP',HAT)
add('SSD_2242_exposed_allowance',SSDS['2242'])
add('Trial_PCIe_ribbon_route',ribbon)
D.recompute()
D.saveAs(str(root/'Actual_Pi5_HAT_and_Cables_V4_UNTESTED.FCStd'))
App.closeDocument(D.Name)
